# AWS Bedrock Managed Knowledge Base RAG

Synthetic industrial documentation only, Ireland eu-west-1.

Pipeline: S3 synthetic Markdown -> Bedrock Managed KB managed parsing/embeddings/vector store -> hybrid retrieval + Managed reranker -> Standard retrieval or Agentic retrieval with answer generation.

Results: Standard chunks=5 Managed reranker best retrieval balance, document Recall@1 5/5, exact chunks present 5/5. No reranking improved raw scores but worsened scanner questions. Chunks=3 cut Q5 exact table. Agentic retrieval only matched Standard. Agentic+generation answered 5/5 correctly with citations, larger context.

Comparison: Stockholm self-managed Titan Text Embeddings V2 + S3 Vectors failed ingestion; Service Quotas showed no on-demand Titan row Stockholm and 0 Frankfurt, full quota Ireland/London/Paris. Managed KB chosen for hybrid search, reranking, service embeddings, cents cost, fast KB search. Self-managed gives embedding/chunking/vector control.

Next: boto3 retrieve, 20-30 labelled evaluation, metadata/chunking experiments.
