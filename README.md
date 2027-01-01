# Applied RAG Experiments

Synthetic-data RAG proofs by Hooshiar Zolfagharnasab. No confidential/company data.

## Experiments
- `azure-search-ai/` Azure Blob + AI Search hybrid retrieval, Foundry embeddings, Groq generation. Recall@1 5/5.
- `aws-bedrock-managed-kb/` Ireland Managed Knowledge Base, S3 synthetic docs, reranker/chunks/agentic experiments, score table.
- `tools-agentic/` typed tools, approval gate, audit log, LangGraph wrapper (in progress).
- `evaluation/` labelled questions, Recall/MRR/NDCG, faithfulness/citations.

## Principles
Synthetic docs only; secrets in local `.env` never committed; retrieval and generation evaluated separately; managed vs self-managed trade-offs documented.
