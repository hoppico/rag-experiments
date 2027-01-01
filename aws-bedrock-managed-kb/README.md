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
