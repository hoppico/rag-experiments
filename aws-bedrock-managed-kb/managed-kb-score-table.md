# AWS Managed KB Ireland score table

KB `rag-proof-managed-ie`, eu-west-1, 3 expanded synthetic docs.

Questions: Q1 E-217, Q2 calibration validity/temperature, Q3 colour format, Q4 wall-thickness edge, Q5 identifiers in logs.

| Step | Configuration | Q1 | Q2 | Q3 | Q4 | Q5 | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| 0 | Standard, chunks 5, Managed reranker | 0.75 | 0.69 | 0.78 | 0.86 | 0.71 | Correct docs, weak chunk precision |
| 1 | Standard, chunks 5, no reranker | 0.91 | 0.89 | 0.90 | 0.92 | 0.91 | Raw scores higher, scanner worse |
| 2 | Standard, chunks 10, Managed | 0.75 | 0.69 | 0.78 | 0.86 | 0.81 | Exact Q1-Q4 top, extra tail |
| 3 | Standard, chunks 3, Managed | 0.75 | 0.69 | 0.78 | 0.86 | 0.81 | Clean, Q5 exact table cut |
| 3b | Standard, chunks 5, Managed rerun | 0.75 | 0.69 | 0.78 | 0.86 | 0.81 | Best retrieval balance |
| 4 | Agentic retrieval only | - | - | - | - | - | Same chunks/order, no scores |
| 5 | Agentic retrieval + generation | - | - | - | - | - | 5/5 correct and cited |

Exact-answer ranks: chunks 5 Managed Q1 1, Q2 1-2, Q3 1, Q4 1, Q5 2-4. Document Recall@1 5/5.

Agentic generation citation chunks: Q1 3, Q2 7, Q3 4, Q4 2, Q5 15.

boto3 retrieve reproduced web scores: 0.75, 0.695, 0.777, 0.858, 0.809; latency 422-618 ms.

Planned: metadata filter, chunking 150/10 replacement KB, 20-30 question evaluation.
