# Azure Search AI RAG

Synthetic industrial documentation only.

Pipeline: Azure Blob Storage -> Azure AI Search indexer -> text-embedding-3-small -> hybrid keyword+vector retrieval -> Groq openai/gpt-oss-120b generation with citations.

Result: Recall@1 5/5 on five labelled questions. Generation correctly answered E-217 do-not-restart and wall-thickness 0.5mm/Fast preview tests.

Honesty: Azure chat quota was zero on free tier, so generation used Groq; production design would swap in Azure Foundry chat deployment. Secrets stay in local `.env`, never committed. Copy `.env.example` to `.env` locally.
