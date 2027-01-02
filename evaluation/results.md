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

## Azure chunking A/B

Controlled comparison on the same synthetic documents, data source, embedding model, index schema, and 15 labelled text questions.

| Index | Chunk size | Overlap | Indexed chunks |
| --- | ---: | ---: | ---: |
| `rag-v2` | 2000 characters | 500 | 20 |
| `rag-v3` | 800 characters | 100 | 44 |

| Index | Mode | Source@1 | Source@5 | Text@5 | MRR | Mean latency |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `rag-v2` | Keyword | 1.000 | 1.000 | 0.933 | 1.000 | 343.7 ms |
| `rag-v2` | Vector | 0.867 | 1.000 | 0.867 | 0.906 | 595.3 ms |
| `rag-v2` | Hybrid | 1.000 | 1.000 | 0.867 | 1.000 | 548.6 ms |
| `rag-v3` | Keyword | 1.000 | 1.000 | 0.933 | 1.000 | 344.1 ms |
| `rag-v3` | Vector | 0.867 | 1.000 | 0.733 | 0.933 | 553.3 ms |
| `rag-v3` | Hybrid | 1.000 | 1.000 | 0.867 | 1.000 | 559.3 ms |

Interpretation: smaller chunks did not produce a clear overall improvement. Keyword and hybrid quality were unchanged. Pure vector MRR improved from 0.906 to 0.933, but exact-text coverage in the top five fell from 0.867 to 0.733, consistent with smaller chunks returning less total evidence. `rag-v2` remains the application baseline; `rag-v3` remains a controlled experiment.

Caveats: the corpus and question set are small, latency is a single run per configuration, and the baseline is already near ceiling. A production chunking decision would need more labelled questions, repeated runs, and structure-aware or parent-child chunking.
