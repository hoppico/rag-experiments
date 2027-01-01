# Azure AI Search RAG

Hybrid retrieval over synthetic technical documents with citations, deterministic citation validation and optional LLM groundedness judging.

![Azure Streamlit app](docs/images/azure-streamlit.png)

## Architecture
Git-versioned Markdown documents are synchronised to Azure Blob Storage with commit and SHA-256 metadata, indexed by Azure AI Search (`rag-v2`, native deletion tracking), retrieved with scores, and answered only from retrieved context. Candidate answers are withheld until citation and groundedness checks pass.

## Run the Streamlit app
```powershell
pip install -r requirements.txt
streamlit run app.py
```
Configuration is read from a local `.env`; secrets are never committed.

## Evaluation
Expanded-document text evaluation: Recall@1 15/15, Recall@5 15/15, MRR 1.0. Generation uses Groq because Azure chat quota was unavailable on the free account; production would use an Azure Foundry chat deployment.
