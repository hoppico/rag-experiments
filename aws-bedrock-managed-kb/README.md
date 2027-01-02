# AWS Bedrock Managed Knowledge Base RAG

Managed multimodal retrieval over synthetic technical documents with citations and Bedrock contextual grounding/relevance guardrails.

![AWS Streamlit app](docs/images/aws-streamlit.png)

## Architecture
Git-versioned Markdown and images are synchronised to S3 with commit and SHA-256 metadata and ingested into a Bedrock Managed Knowledge Base in eu-west-1. Standard retrieval with five source chunks and the managed reranker was selected from measured experiments. Candidate answers are withheld until citation validation and Bedrock Guardrails pass; unsupported answers are replaced by a safe escalation message.

## Run the Streamlit app
```powershell
pip install -r requirements.txt
streamlit run app.py
```
Configuration and AWS credentials are read from a local `.env`; secrets are never committed.

## Evaluation
Expanded documents plus images: Recall@1 17/18, Recall@5 18/18, MRR 0.963. Guardrail test: grounded answer grounding 0.75/relevance 0.99 passed; fabricated answer grounding 0.01 blocked. Generation currently uses Groq while Bedrock model access verification completes; retrieval and guardrails are native Bedrock.

## Metadata filtering and citations

Custom `.metadata.json` sidecars attach `category`, `access_group`, and `version` to each synthetic document and diagram during Bedrock ingestion. For the E-217 question, `category = calibration` and `category = calibration AND access_group = operators` returned the scanner calibration guide, while `category = calibration AND access_group = support` returned no hits. This keeps unauthorised evidence out of the LLM context; an empty permitted result should refuse or escalate, never fall back to unfiltered retrieval.

The Streamlit app labels every retrieved chunk with its exact source filename and gives the LLM the allowed citation list before generation. A deterministic check then verifies that the candidate answer contains an allowed filename before the Bedrock Guardrail result is shown. In the verified run, citation passed, grounding was 0.97 against a 0.70 threshold, relevance was 1.00 against 0.70, and the Bedrock Guardrail passed.
