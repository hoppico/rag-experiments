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

## Metadata-filter experiment

| Platform | Filter | Result |
| --- | --- | --- |
| Azure AI Search | Scanner `parent_id` | 5/5 scanner chunks; top score preserved at 0.672 |
| Azure AI Search | Non-existent `parent_id` | 0 hits |
| AWS Bedrock Managed KB | `category = calibration` | Scanner guide returned |
| AWS Bedrock Managed KB | `category = calibration AND access_group = operators` | Scanner guide returned |
| AWS Bedrock Managed KB | `category = calibration AND access_group = support` | 0 hits |

Interpretation: both platforms can restrict retrieval before ranking/generation. Azure demonstrates source-document filtering through the index schema, while AWS demonstrates custom category and access-group attributes supplied through metadata sidecars. The safety invariant is the same: when no authorised evidence remains, refuse or escalate instead of falling back to unfiltered retrieval.

Caveat: this is a small synthetic corpus. The experiment verifies filter behaviour and the empty-result path; it does not estimate production recall, latency, or permission-model completeness. AWS managed-reranker scores also changed between unfiltered and filtered candidate sets, so those absolute scores should not be compared as if they were calibrated on the same pool.
