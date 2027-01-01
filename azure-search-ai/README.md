# Azure AI Search RAG - Self-Managed Hybrid Retrieval Study

Synthetic industrial documentation only; no confidential or company data.

## Objective

Measure whether explicit, self-managed hybrid retrieval (keyword + vector) with inspectable chunking and ranking can place the exact-answer chunk first on a labelled question set, and what operational control that buys compared with a managed knowledge base.

## Architecture

Azure Blob Storage (synthetic corpus) -> Azure AI Search indexer -> text-embedding-3-small embeddings (Microsoft Foundry) -> hybrid keyword+vector retrieval -> Groq openai/gpt-oss-120b generation with citations. Notebook: azure_rag.ipynb.

## Results

- Recall@1 5/5 on five labelled questions.
- Generation correctly answered the E-217 do-not-restart procedure and the wall-thickness 0.5 mm / Fast preview distinction, both grounded in the retrieved chunk rather than parametric memory.

## Justification

- Hybrid retrieval is justified for this corpus because exact identifiers (error codes, format names, numeric limits) reward keyword matching, while paraphrased questions reward vector similarity; either alone is brittle.
- Owning the index schema and chunking makes every failure attributable: a miss can be traced to chunk boundaries, fields, or ranking instead of an opaque service.
- Retrieval is scored before generation (Recall@1), so generation quality cannot mask retrieval defects.

## Trade-offs and limitations

- Azure chat quota was zero on the free tier, so generation used Groq; a production design would swap in an Azure Foundry chat deployment behind the same retrieval layer.
- Self-management costs effort: indexer runs, schema changes, quota checks, and credential handling are the operator's responsibility.
- Five labelled questions demonstrate the mechanism, not production readiness; a larger labelled set with MRR/NDCG and faithfulness scoring is the next step.

## Configuration

Copy .env.example to .env locally and fill in endpoints and keys. Secrets stay in the local .env, are never committed, and are not printed in notebooks.
