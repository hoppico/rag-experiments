# Applied RAG Experiments - Implementation Study

Synthetic-data retrieval-augmented generation (RAG) study by Hooshiar Zolfagharnasab. No confidential or company data is used anywhere in this repository; every document, identifier, and measurement is fabricated for evaluation.

## Objective

Compare retrieval quality, answer grounding, operational effort, and cost across three implementation styles - self-managed hybrid search (Azure), a fully managed knowledge base (AWS Bedrock), and typed tool use with an approval gate - using one shared synthetic corpus and one labelled question set, so differences reflect architecture rather than data.

## Architecture

- azure-search-ai/ - Azure Blob Storage + Azure AI Search hybrid retrieval (keyword + vector), Microsoft Foundry embeddings, Groq generation. Indexing, chunking, and ranking are explicit and inspectable.
- aws-bedrock-managed-kb/ - Amazon Bedrock Managed Knowledge Base in Ireland (eu-west-1) over an S3 data source. Parsing, chunking, embeddings, vector storage, and reranking are service-managed.
- tools-agentic/ - Typed tools with an approval gate and audit log, plus a LangGraph wrapper, studying when retrieval should be a tool call rather than a fixed pipeline step.
- synthetic-rag-documents-expanded/ - Shared synthetic corpus (scanner calibration, mesh export, support escalation) with planted facts, tables, and distractors.

## Results

- Azure hybrid retrieval: Recall@1 5/5 on the labelled set.
- Bedrock Managed KB (Standard retrieval, 5 source chunks, managed reranker): exact-answer chunk at rank 1 for 4/5 questions and present for 5/5. Removing the reranker lost one exact chunk entirely; 3 chunks cut a needed table; 10 chunks added low-score tail noise. Agentic retrieval reproduced the same ranking; agentic generation answered 5/5 correctly with citations. See aws-bedrock-managed-kb/managed-kb-score-table.md.

## Justification and trade-offs

- Managed KB minimises pipeline code and operational surface, but chunking/parsing are fixed after creation, search type is opaque, and scores disappear in agentic modes, so debugging relies on the console score table.
- Self-managed hybrid search exposes every stage (chunk size, fields, ranking, filters), which made failures diagnosable, at the cost of owning indexing jobs, quotas, and index schema changes.
- Retrieval and generation are evaluated separately: a correct answer from a wrong chunk is a retrieval failure, and a wrong answer from the right chunk is a generation failure.
- Region choice is a quota decision, not just latency: Titan Text Embeddings V2 on-demand quota was 0 in Frankfurt and full in Ireland, which determined where the Managed KB could be built.

## Principles

Synthetic documents only. Secrets live in local .env files, are never committed, and are documented only via .env.example placeholders. Every claim here traces to a measured run in the notebooks or score tables.
