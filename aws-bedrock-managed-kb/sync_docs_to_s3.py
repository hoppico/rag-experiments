"""Sync Git-versioned docs and metadata sidecars to S3, then start Bedrock ingestion.

Git is the source of truth; each S3 object carries git-commit + SHA256 metadata.
Bedrock reads each *.metadata.json sidecar beside its document or image.
"""

import hashlib
import os
import subprocess
from pathlib import Path

import boto3
from dotenv import load_dotenv

# Load AWS/Bedrock settings from the .env beside this script (never commit it).
load_dotenv(Path(__file__).with_name(".env"))

ROOT = Path(__file__).resolve().parents[1]  # workspace root
DOCS = ROOT / "synthetic-rag-documents-expanded"
BUCKET = os.getenv("AWS_S3_BUCKET", "hoppico-rag-proof-docs-ie-2026")
REGION = os.getenv("AWS_REGION", "eu-west-1")
KB_ID = os.environ["BEDROCK_KB_ID"]  # required: fail fast if unset
SOURCE_ID = os.environ["BEDROCK_DATA_SOURCE_ID"]

# Content type by suffix; sidecars (.metadata.json) must upload as JSON.
CONTENT_TYPES = {".md": "text/markdown", ".png": "image/png", ".json": "application/json"}


def collect_files():
    """Return documents, images, and their metadata sidecars, sorted."""
    return (
        sorted(DOCS.glob("*-expanded.md"))
        + sorted(DOCS.glob("*.metadata.json"))
        + sorted((DOCS / "images").glob("*.png"))
        + sorted((DOCS / "images").glob("*.metadata.json"))
    )


def main():
    # Stamp every uploaded object with the commit it was synced from.
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    s3 = boto3.client("s3", region_name=REGION)

    for path in collect_files():
        body = path.read_bytes()
        digest = hashlib.sha256(body).hexdigest()
        key = path.relative_to(DOCS).as_posix()  # keep images/ prefix, forward slashes
        s3.put_object(
            Bucket=BUCKET,
            Key=key,
            Body=body,
            ContentType=CONTENT_TYPES[path.suffix],
            Metadata={"git-commit": commit, "sha256": digest, "source": "github-rag-experiments"},
        )
        print(key, digest[:12], commit[:12])

    # Re-ingest so Bedrock picks up new/changed docs and metadata.
    bedrock = boto3.client("bedrock-agent", region_name=REGION)
    job = bedrock.start_ingestion_job(knowledgeBaseId=KB_ID, dataSourceId=SOURCE_ID)["ingestionJob"]
    print("ingestion started:", job["ingestionJobId"], job["status"])


if __name__ == "__main__":
    main()
