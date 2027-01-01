# AWS Bedrock Managed Knowledge Base - Managed Retrieval Study

Synthetic industrial documentation only, Ireland (eu-west-1). No confidential or company data.

## Objective

Determine whether a fully managed knowledge base can match self-managed hybrid retrieval quality on the same synthetic corpus, and which of its few exposed controls (source chunk count, reranking, retrieval mode) actually move exact-answer rank.

## Architecture

S3 synthetic Markdown documents -> Bedrock Managed KB (managed parsing, chunking, embeddings, vector store) -> hybrid retrieval + managed reranker -> Standard retrieval, Agentic retrieval, or Agentic retrieval with answer generation (managed model). Notebook: aws_bedrock_kb.ipynb. Full measurements: managed-kb-score-table.md.

## Results (5 labelled questions)

- Standard retrieval, 5 source chunks, managed reranker: document Recall@1 5/5, exact-answer chunk present 5/5 and rank 1 for 4/5. This is the recommended configuration.
- No reranking: raw scores rose but ranking worsened - the E-217 exact chunk disappeared entirely and calibration validity dropped to rank 3.
- 3 chunks: cleaner results but cut the exact identifiers table (rank 4). 10 chunks: exact chunks retained, plus low-score tail noise (0.23-0.38).
- Agentic retrieval only: identical ranking to Standard, with planning latency and no visible scores. Agentic + generation: 5/5 answers correct with citations, using up to 15 source chunks.

## Justification

- Managed KB was chosen after the self-managed path failed on quotas, not quality: Stockholm had no on-demand Titan Text Embeddings V2 quota row and Frankfurt applied quota was 0, while Ireland/London/Paris were full (6000 RPM / 300000 TPM). Region selection must start from Service Quotas.
- The reranker is load-bearing, not cosmetic: it is the difference between the exact chunk ranking first and not being retrieved.
- Chunk count is a recall/noise dial with an optimum near the number of relevant chunks per question; more context is not free.

## Trade-offs and limitations

- Parsing and chunking are read-only after creation; changing them means a new data source or KB. Search type is opaque and agentic modes hide scores, limiting diagnosability versus Azure.
- Five questions show mechanism, not production readiness. Next: boto3 retrieve evaluation over 20-30 labelled questions, metadata filters, and chunking experiments via a second data source.

## Configuration

Copy .env.example to .env locally. Credentials stay in the local .env, are never committed, and are not printed.
