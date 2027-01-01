# Managed KB evaluation plan
Dataset: expand 5 to 20-30 labelled synthetic questions: exact code, table, procedure, multi-hop, negative/refusal, paraphrase. Fields question, expected doc, expected chunk/section, ground-truth answer, required facts.
Retrieval deterministic: Recall@1/3/5 doc+chunk, Precision@5, MRR, NDCG@5, exact-answer rank, latency, returned chunks/tokens/cost.
Generation: correctness, completeness, faithfulness/groundedness, citation precision/coverage, refusal on absent info, harmful instruction.
Methods: manual labels + boto3 script; Bedrock RAG evaluation retrieve-only context relevance/coverage and retrieve-generate correctness/faithfulness/citations (LLM judge, check Managed KB compatibility/cost); human spot-check judge.
Compare configs same dataset: Standard chunks3/5/10, reranker on/off, agentic, metadata, chunking150/10.
Current 5Q: Standard chunks5 Managed best balance doc Recall@1 5/5 exact present 5/5 Q1-Q4 top.
