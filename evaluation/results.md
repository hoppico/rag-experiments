# Azure vs AWS Evaluation Results

Evaluation date: 2027-01-01

| System | Scope | n | Recall@1 | Recall@5 | MRR | Latency |
|---|---|---:|---:|---:|---:|---:|
| Azure | Text | 15 | 1 | 1 | 1 | ~390 ms |
| AWS | Incl. images | 18 | 0.944 | 1 | 0.963 | ~550 ms |

## Interpretation
Azure was perfect and faster on text. AWS is multimodal. Its support-code result ranked 3rd, suggesting image interference.

## Caveat
Azure and AWS used different n and corpora, so this is not like-for-like.
