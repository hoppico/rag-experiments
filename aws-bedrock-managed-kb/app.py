"""Streamlit UI for the AWS Bedrock managed knowledge base demo."""

import os

import boto3
import requests
import streamlit as st
from dotenv import load_dotenv

# Load local configuration (credentials and resource IDs).
load_dotenv()
REGION = os.getenv("AWS_REGION", "eu-west-1")

# Page setup, compact styling, heading and model disclosure.
st.set_page_config(
    page_title="AWS Bedrock RAG Guardrails",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown(
    "<style>.block-container{padding-top:1rem;padding-bottom:1rem}"
    "h1{font-size:2rem;margin-bottom:0}</style>",
    unsafe_allow_html=True,
)

# Retrieval and validation controls.
with st.sidebar:
    st.header("Controls")
    top_k = st.slider("Retrieved chunks", 1, 10, 5)
    citation_check = st.toggle("Citation check", True)
    guardrail_check = st.toggle("Bedrock Guardrail", True)

st.title("AWS Bedrock Managed Knowledge Base RAG")
st.caption(
    "Managed retrieval, citations and contextual grounding/relevance "
    "validation over synthetic technical documents. "
    "LLM: openai/gpt-oss-120b, served by Groq via API."
)

# Question input and submit button.
question_column, button_column = st.columns(
    [5, 1], vertical_alignment="bottom"
)
question = question_column.text_input(
    "Question",
    "What should the operator do first when error E-217 appears?",
)
ask = button_column.button(
    "Ask", type="primary", use_container_width=True
)

# AWS clients: one for retrieval, one for guardrail checks.
agent = boto3.client("bedrock-agent-runtime", region_name=REGION)
runtime = boto3.client("bedrock-runtime", region_name=REGION)


def retrieve(query):
    """Return the top managed-search results for a question."""
    response = agent.retrieve(
        knowledgeBaseId=os.environ["BEDROCK_KB_ID"],
        retrievalQuery={"text": query},
        retrievalConfiguration={
            "managedSearchConfiguration": {
                "numberOfResults": top_k,
                "rerankingModelType": "MANAGED",
            }
        },
    )
    return response.get("retrievalResults", [])


def source_name(hit):
    """Extract the source file name from a retrieval result."""
    return hit["location"]["s3Location"]["uri"].split("/")[-1]


if ask:
    # Retrieve supporting passages; label each chunk with its source
    # filename so the model can cite an exact allowed filename.
    hits = retrieve(question)
    allowed_sources = sorted({source_name(hit) for hit in hits})
    context = "\n\n".join(
        f"[Source: {source_name(hit)}]\n{hit['content']['text']}"
        for hit in hits
    )

    # Generate a grounded answer with the Groq-hosted LLM.
    completion = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}"},
        json={
            "model": os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
            "temperature": 0,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "Answer only from the context. End with exactly "
                        "one citation copied exactly from this allowed "
                        f"citation list: {allowed_sources}. Do not "
                        "invent, shorten, or change filenames. If the "
                        "context does not support the answer, refuse "
                        "and escalate, and still end with exactly one "
                        "allowed citation."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Context:\n{context}\n\n"
                        f"Question: {question}"
                    ),
                },
            ],
        },
        timeout=60,
    ).json()
    candidate = completion["choices"][0]["message"]["content"].strip()

    # The citation must name one of the retrieved source files.
    citation_ok = any(source in candidate for source in allowed_sources)

    scores = {}
    guardrail_ok = True
    final = candidate

    # Guardrail flow: Bedrock checks the candidate against the retrieved
    # context (grounding source) and the question (query), scoring
    # grounding and relevance; a blocked answer is replaced by the
    # guardrail's configured output text.
    if guardrail_check:
        guardrail_response = runtime.apply_guardrail(
            guardrailIdentifier=os.environ["BEDROCK_GUARDRAIL_ID"],
            guardrailVersion=os.getenv(
                "BEDROCK_GUARDRAIL_VERSION", "DRAFT"
            ),
            source="OUTPUT",
            outputScope="FULL",
            content=[
                {
                    "text": {
                        "text": context,
                        "qualifiers": ["grounding_source"],
                    }
                },
                {"text": {"text": question, "qualifiers": ["query"]}},
                {
                    "text": {
                        "text": candidate,
                        "qualifiers": ["guard_content"],
                    }
                },
            ],
        )
        for assessment in guardrail_response.get("assessments", []):
            policy = assessment.get("contextualGroundingPolicy", {})
            for item in policy.get("filters", []):
                scores[item["type"]] = item
        guardrail_ok = guardrail_response["action"] == "NONE"
        if not guardrail_ok:
            final = guardrail_response["outputs"][0]["text"]

    # Passing requires an accepted citation (when enabled) and no
    # guardrail block; otherwise show the refusal message.
    passed = (citation_ok or not citation_check) and guardrail_ok
    if not passed and guardrail_ok:
        final = (
            "I cannot verify that answer from the available documents. "
            "Escalate to support."
        )

    # Display the final answer.
    with st.container(border=True):
        st.markdown("### Final answer")
        st.markdown(final)

    # Show retrieved sources beside the validation results.
    left, right = st.columns(2)
    with left:
        with st.container(border=True):
            st.markdown("### Retrieved sources")
            for hit in hits:
                st.markdown(
                    f"- `{source_name(hit)}` · score "
                    f"{hit.get('score', 0):.3f}"
                )
    with right:
        with st.container(border=True):
            st.markdown("### Guardrails")
            st.write("Citation:", "PASSED" if citation_ok else "FAILED")
            if scores:
                st.write(
                    f"Grounding: {scores['GROUNDING']['score']:.2f} / "
                    f"{scores['GROUNDING']['threshold']:.2f}"
                )
                st.write(
                    f"Relevance: {scores['RELEVANCE']['score']:.2f} / "
                    f"{scores['RELEVANCE']['threshold']:.2f}"
                )
            st.write(
                "Bedrock Guardrail:",
                "PASSED" if guardrail_ok else "BLOCKED",
            )
