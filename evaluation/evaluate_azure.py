"""Evaluate Azure AI Search retrieval against the labelled question set.

Metrics: Recall@1, Recall@5 and Mean Reciprocal Rank (MRR).
Image and refusal questions are excluded because this Azure index contains
the three expanded Markdown documents only.
"""

import json
import os
import time
from pathlib import Path

import requests
from dotenv import load_dotenv


ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / "azure-search-ai" / ".env")

ENDPOINT = os.environ["AZURE_SEARCH_ENDPOINT"].rstrip("/")
INDEX = os.getenv("AZURE_SEARCH_INDEX", "rag-v2")
ADMIN_KEY = os.environ["AZURE_SEARCH_ADMIN_KEY"]
QUESTIONS = json.loads((Path(__file__).parent / "questions.json").read_text())


def search(question: str, top: int = 5) -> list[dict]:
    """Return the top Azure Search documents for one question."""
    response = requests.post(
        f"{ENDPOINT}/indexes/{INDEX}/docs/search",
        params={"api-version": "2024-07-01"},
        headers={"api-key": ADMIN_KEY, "Content-Type": "application/json"},
        json={"search": question, "top": top},
        timeout=30,
    )
    response.raise_for_status()
    return response.json().get("value", [])


def source_name(document: dict) -> str:
    """Extract a readable source name from an indexed document."""
    return str(
        document.get("metadata_storage_name")
        or document.get("title")
        or document.get("id", "")
    )


def main() -> None:
    recall_at_1 = recall_at_5 = reciprocal_rank_sum = evaluated = 0

    for item in QUESTIONS:
        expected = item["expected_source"]
        if expected == "REFUSE" or expected.startswith("images/"):
            continue

        evaluated += 1
        started = time.time()
        sources = [source_name(doc) for doc in search(item["question"])]
        rank = next(
            (position + 1 for position, source in enumerate(sources)
             if expected in source),
            0,
        )

        recall_at_1 += rank == 1
        recall_at_5 += rank > 0
        reciprocal_rank_sum += 1 / rank if rank else 0

        latency_ms = round((time.time() - started) * 1000)
        print(f"{rank}  {sources[:2]}  {latency_ms} ms  {item['question']}")

    print({
        "n": evaluated,
        "Recall@1": recall_at_1 / evaluated,
        "Recall@5": recall_at_5 / evaluated,
        "MRR": reciprocal_rank_sum / evaluated,
    })


if __name__ == "__main__":
    main()
