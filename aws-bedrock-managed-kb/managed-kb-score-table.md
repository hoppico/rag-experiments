# AWS Managed KB Ireland score table

KB rag-proof-managed-ie (BFHU5U820S), eu-west-1, S3 hoppico-rag-proof-docs-ie-2026, 3 expanded synthetic docs.
Questions: Q1 E-217 first action (scanner); Q2 calibration validity/temperature (scanner); Q3 colour format (mesh); Q4 wall-thickness max edge (mesh); Q5 identifiers remove logs (support).
Score = top source-chunk score in Details. Exact rank = rank of chunk containing exact answer. Raw no-rerank scores not comparable with reranked scores.

| Step | Change from previous | Mode | Chunks | Reranker | Filter | Q1 score/rank | Q2 | Q3 | Q4 | Q5 | Doc Recall@1 | Exact top1 | Mean top score | Verdict |
|---|---|---|---:|---|---|---|---|---|---|---|---|---:|---|
| 0 Baseline | initial | Standard | 5 | Managed | none | 0.75/partial | 0.69/2 | 0.78/partial | 0.86/partial | 0.71/4 | 5/5 | 0-1/5 | 0.758 | correct docs, weak chunk precision |
| 1 | reranker off | Standard | 5 | None | none | 0.91/absent | 0.89/3 | 0.90/1 | 0.92/1 | 0.91/1 | 5/5 | 3/5 | 0.906 raw | mesh/support better, scanner worse |
| 2 | reranker Managed + chunks 10 | Standard | 10 | Managed | none | 0.75/1 | 0.69/1-2 | 0.78/1 | 0.86/1 | 0.81/2-4 | 5/5 | 4/5 | 0.778 | exact Q1-Q4 top, extra low-score tail |
| 3 | chunks 3 | Standard | 3 | Managed | none | 0.75/1 | 0.69/1-2 | 0.78/1 | 0.86/1 | 0.81/2, exact table absent | 5/5 | 4/5 | 0.778 | clean/no tail, Q5 exact cut |
| 4 | agentic retrieval only | Agentic | 5 | Managed | none | pending | pending | pending | pending | pending | pending | pending | pending | planned |
| 5 | agentic + generation | Agentic+gen | 5 | Managed | none | pending | pending | pending | pending | pending | pending | pending | pending | planned, answer quality/citations |
| 6 | metadata filter | Standard/Agentic | 5 | Managed | doc title | pending | pending | pending | pending | pending | pending | pending | pending | planned |
| 7 | chunking 150/10 new KB | Standard | 5 | Managed | none | pending | pending | pending | pending | pending | pending | pending | pending | planned |

Notes:
- Baseline Q1 top chunk calibration procedure not E-217 section; Q2 exact facts chunk2; Q3/Q4 title/table; Q5 exact list chunk4.
- No rerank Q1 CAL table absent E-217; Q2 exact rank3; Q3 PLY exact; Q4 tail 0.5mm; Q5 intro exact.
- Judge exact-answer rank/MRR and answerability, not score alone.

Step 3b fair rerun chunks5 Managed: Q1 .75/1, Q2 .69/1-2, Q3 .78/1, Q4 .86/1, Q5 .81/2-4; exact all present. Best balance so far chunks5+Managed reranker; chunks10 same top/exact with more tail; chunks3 cuts Q5 exact table.
Step4 Agentic retrieval only chunks5 Managed max iterations5: identical chunks/order/exact ranks Standard chunks5, scores not displayed, Thought 1s Q1-Q4/2s Q5, trace speculative retrieval single iteration original query no decomposition. No benefit simple factoids, extra latency/cost.
Step5 Agentic+generation chunks5 Managed max5: all 5 answers correct/complete/cited, no scores. Citation chunks Q1 3 Q2 7 Q3 4 Q4 2 Q5 15. Q5 solved exact identifiers despite Standard rank4. Cost/latency/context larger; evaluate faithfulness/citation precision.
