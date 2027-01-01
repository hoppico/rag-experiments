import os, requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(page_title="Azure RAG Guardrails", layout="wide", initial_sidebar_state="expanded")
st.markdown(
    """<style>
    .block-container {padding-top: 1rem; padding-bottom: 1rem;}
    h1 {font-size: 2rem; margin-bottom: 0;}
    [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {gap: 0.5rem;}
    </style>""",
    unsafe_allow_html=True,
)
st.title("Azure AI Search RAG")
st.caption("Hybrid retrieval, citations and optional groundedness validation over synthetic technical documents. LLM: openai/gpt-oss-120b, served by Groq via API.")

with st.sidebar:
    st.subheader("Controls")
    top_k = st.slider("Retrieved chunks", 1, 10, 5)
    citation_check = st.toggle("Citation check", True)
    groundedness_check = st.toggle("Groundedness judge", True)

question_col, ask_col = st.columns([5, 1], vertical_alignment="bottom")
with question_col:
    question = st.text_input("Question", "What should the operator do first when error E-217 appears?")
with ask_col:
    ask = st.button("Ask", type="primary", use_container_width=True)

def search(q):
    endpoint = os.environ["AZURE_SEARCH_ENDPOINT"].rstrip("/")
    index = os.getenv("AZURE_SEARCH_INDEX", "rag-v2")
    r = requests.post(
        f"{endpoint}/indexes/{index}/docs/search?api-version=2024-07-01",
        headers={"api-key": os.environ["AZURE_SEARCH_ADMIN_KEY"], "Content-Type": "application/json"},
        json={"search": q, "top": top_k}, timeout=30)
    r.raise_for_status()
    return r.json().get("value", [])

def title(hit):
    return hit.get("title") or hit.get("metadata_storage_name") or hit.get("id", "document")

def text(hit):
    return hit.get("content") or hit.get("chunk") or hit.get("text") or ""

def groq(messages):
    r = requests.post("https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}"},
        json={"model": os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
              "temperature": 0, "messages": messages}, timeout=60)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"].strip()

if ask:
    hits = search(question)
    context = "\n\n".join(f"[{title(h)}] {text(h)}" for h in hits)
    candidate = groq([
        {"role": "system", "content": "Answer only from context. End with exactly one verbatim citation. If unsupported, refuse and cite [support-escalation-expanded.md]."},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}])
    allowed = {title(h) for h in hits}
    citation_ok = any(t in candidate for t in allowed)
    grounded = None
    verdict = None
    if groundedness_check:
        verdict = groq([
            {"role": "system", "content": "Return only JSON {\"grounded\": true/false, \"unsupported_claims\": []}."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer: {candidate}"}])
        grounded = '"grounded": true' in verdict.lower() or '"grounded":true' in verdict.lower()
    passed = (citation_ok or not citation_check) and (grounded is not False)
    with st.container(border=True):
        st.markdown("### Final answer")
        st.markdown(candidate if passed else "I cannot verify that answer from the available documents. Escalate to support.")
    sources_col, guardrails_col = st.columns(2)
    with sources_col:
        with st.container(border=True):
            st.subheader("Retrieved sources")
            for hit in hits:
                st.markdown(f"- `{title(hit)}` · score {hit.get('@search.score', 0):.3f}")
    with guardrails_col:
        with st.container(border=True):
            st.subheader("Guardrails")
            st.write("Citation:", "PASSED" if citation_ok else "FAILED")
            if grounded is not None:
                st.write("Groundedness:", "PASSED" if grounded else "FAILED")
            if verdict:
                st.code(verdict, language="json")
