# Azure AI Search RAG

Hybrid retrieval over synthetic technical documents with citations, deterministic citation validation and optional LLM groundedness judging.

![Azure Streamlit app](docs/images/azure-streamlit.png)

## Architecture
Git-versioned Markdown documents are synchronised to Azure Blob Storage with commit and SHA-256 metadata, indexed by Azure AI Search (`rag-v2`, native deletion tracking), retrieved with scores, and answered only from retrieved context. Candidate answers are withheld until citation and groundedness checks pass.

## Run the Streamlit app
```powershell
pip install -r requirements.txt
streamlit run app.py
```
Configuration is read from a local `.env`; secrets are never committed.

## Evaluation
Expanded-document text evaluation: Recall@1 15/15, Recall@5 15/15, MRR 1.0. Generation uses Groq because Azure chat quota was unavailable on the free account; production would use an Azure Foundry chat deployment.

## Metadata filtering

The `rag-v2` index uses `parent_id` as its filterable source-document identifier. For the E-217 question, unfiltered vector retrieval mixed scanner and support chunks in the top five. Filtering to the scanner document returned five scanner chunks and preserved the top score (0.672), while a non-existent parent returned no hits.

This demonstrates retrieval-time domain restriction before ranking. In a production design, the same pattern would use tenant, user-group, document-type, version, and permission fields; an empty authorised result should refuse or escalate rather than fall back to unfiltered retrieval.

## Chunking A/B experiment

I compared two Text Split configurations on the same synthetic documents, data source, embedding model, index schema, and 15 labelled text questions:

| Index | Chunk size | Overlap | Indexed chunks |
| --- | ---: | ---: | ---: |
| `rag-v2` | 2000 characters | 500 | 20 |
| `rag-v3` | 800 characters | 100 | 44 |

`create_rag_v3.py` clones the working `rag-v2` index, skillset, and indexer through the Azure AI Search REST API, changes only the names, target index, and split parameters, and refuses to overwrite existing `rag-v3` resources. The baseline remains untouched.

| Index | Mode | Source@1 | Source@5 | Text@5 | MRR | Mean latency |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `rag-v2` | Keyword | 1.000 | 1.000 | 0.933 | 1.000 | 343.7 ms |
| `rag-v2` | Vector | 0.867 | 1.000 | 0.867 | 0.906 | 595.3 ms |
| `rag-v2` | Hybrid | 1.000 | 1.000 | 0.867 | 1.000 | 548.6 ms |
| `rag-v3` | Keyword | 1.000 | 1.000 | 0.933 | 1.000 | 344.1 ms |
| `rag-v3` | Vector | 0.867 | 1.000 | 0.733 | 0.933 | 553.3 ms |
| `rag-v3` | Hybrid | 1.000 | 1.000 | 0.867 | 1.000 | 559.3 ms |

Smaller chunks did not produce a clear overall improvement. Keyword and hybrid quality were unchanged; pure vector MRR improved, but exact-text coverage in the top five fell, consistent with smaller chunks returning less total evidence. I therefore keep `rag-v2` as the application baseline and retain `rag-v3` as a controlled experiment. A production decision would need a larger labelled set, repeated latency runs, and preferably structure-aware or parent-child chunking.
