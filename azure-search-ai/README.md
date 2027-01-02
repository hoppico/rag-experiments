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

## Metadata filtering

The `rag-v2` index uses `parent_id` as its filterable source-document identifier. For the E-217 question, unfiltered vector retrieval mixed scanner and support chunks in the top five. Filtering to the scanner document returned five scanner chunks and preserved the top score (0.672), while a non-existent parent returned no hits.

This demonstrates retrieval-time domain restriction before ranking. In a production design, the same pattern would use tenant, user-group, document-type, version, and permission fields; an empty authorised result should refuse or escalate rather than fall back to unfiltered retrieval.
