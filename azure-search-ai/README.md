# Azure AI Search Hybrid RAG

## Objective
Evaluate hybrid keyword+vector retrieval for industrial documentation containing exact error codes, thresholds and procedures.

## Architecture
Azure Blob Storage -> Azure AI Search indexer -> text-embedding-3-small (1536 dimensions) -> hybrid retrieval -> grounded generation with citations and refusal on weak evidence.

## Results
Document Recall@1 5/5 on labelled questions. E-217 and wall-thickness answers were exact and cited.

## Justification
Keyword search protects identifiers such as E-217; vector search handles paraphrase. Managed indexer reduces ingestion code. Generation is separated from retrieval so each layer can be evaluated and replaced independently. Azure chat quota was unavailable on the free tier, so generation used an external model API; production design swaps in an Azure Foundry chat deployment without changing retrieval.

## Document versioning
GitHub `synthetic-rag-documents-expanded/` is source of truth. `sync_docs_to_blob.py` uploads Markdown to Blob with git commit + SHA256 metadata, then explicitly runs Search indexer. This replaces manual portal uploads and makes every indexed version reproducible.
