"""Create the rag-v3 smaller-chunk Azure AI Search variant.

The script clones the working rag-v2 index, skillset, and indexer through
the Azure AI Search REST API. It changes only resource names, the target
index, and the Text Split chunk parameters:

- rag-v2 baseline: 2000 characters, 500 overlap
- rag-v3 variant:   800 characters, 100 overlap

The rag-v2 baseline is never modified. Existing rag-v3 resources are never
overwritten: if any already exists, the script stops before creating
anything. Secrets are read from the local .env file and are never printed.
"""

import copy
import os
import time
from pathlib import Path

import requests
from dotenv import load_dotenv


API_VERSION = "2024-07-01"
BASE_INDEX = "rag-v2"
BASE_SKILLSET = "rag-v2-skillset"
BASE_INDEXER = "rag-v2-indexer"
BASE_DATASOURCE = "rag-v2-datasource"

NEW_INDEX = "rag-v3"
NEW_SKILLSET = "rag-v3-skillset"
NEW_INDEXER = "rag-v3-indexer"

MAXIMUM_PAGE_LENGTH = 800
PAGE_OVERLAP_LENGTH = 100

# Fields whose values must be copied byte-for-byte, never renamed.
SECRET_FIELDS = {"apiKey", "connectionString"}


def load_settings() -> tuple[str, dict[str, str]]:
    """Load the Search endpoint and admin key from the local .env file."""
    load_dotenv(Path(__file__).with_name(".env"))

    endpoint = os.environ["AZURE_SEARCH_ENDPOINT"].rstrip("/")
    headers = {
        "api-key": os.environ["AZURE_SEARCH_ADMIN_KEY"],
        "Content-Type": "application/json",
    }
    return endpoint, headers


def request(
    method: str,
    endpoint: str,
    headers: dict[str, str],
    path: str,
    *,
    json_body: dict | None = None,
    allow_not_found: bool = False,
) -> requests.Response:
    """Call Azure AI Search REST and raise a readable error on failure."""
    response = requests.request(
        method,
        f"{endpoint}{path}?api-version={API_VERSION}",
        headers=headers,
        json=json_body,
        timeout=60,
    )

    if allow_not_found and response.status_code == 404:
        return response

    if not response.ok:
        raise RuntimeError(
            f"{method} {path} failed with HTTP {response.status_code}: "
            f"{response.text[:1000]}"
        )

    return response


def get_definition(
    endpoint: str, headers: dict[str, str], path: str
) -> dict:
    """Fetch one existing Azure AI Search definition as JSON."""
    return request("GET", endpoint, headers, path).json()


def exists(endpoint: str, headers: dict[str, str], path: str) -> bool:
    """Return True when a resource already exists."""
    response = request(
        "GET", endpoint, headers, path, allow_not_found=True
    )
    return response.status_code != 404



def rename_v2_to_v3(value, field_name: str | None = None):
    """Rename rag-v2 identifiers to rag-v3, preserving secret values."""
    if field_name in SECRET_FIELDS:
        return value

    if isinstance(value, dict):
        return {
            key: rename_v2_to_v3(item, key)
            for key, item in value.items()
            if key not in {"@odata.etag", "@odata.context"}
        }

    if isinstance(value, list):
        return [rename_v2_to_v3(item) for item in value]

    if isinstance(value, str):
        return value.replace("rag-v2", "rag-v3")

    return value



def restore_redacted_api_keys(value, api_key: str):
    """Replace Azure's redacted API-key placeholders with the local key."""
    if isinstance(value, dict):
        return {
            key: (
                api_key
                if key == "apiKey" and item == "<redacted>"
                else restore_redacted_api_keys(item, api_key)
            )
            for key, item in value.items()
        }

    if isinstance(value, list):
        return [
            restore_redacted_api_keys(item, api_key) for item in value
        ]

    return value


def build_new_index(base_index: dict, embedding_api_key: str) -> dict:
    """Clone the rag-v2 schema and vector configuration as rag-v3."""
    new_index = rename_v2_to_v3(copy.deepcopy(base_index))
    new_index["name"] = NEW_INDEX
    return restore_redacted_api_keys(new_index, embedding_api_key)


def build_new_skillset(
    base_skillset: dict, embedding_api_key: str
) -> dict:
    """Clone the skillset and change only the Text Split parameters."""
    new_skillset = rename_v2_to_v3(copy.deepcopy(base_skillset))
    new_skillset["name"] = NEW_SKILLSET
    new_skillset["description"] = (
        "Skillset to chunk documents at 800 characters with 100 overlap "
        "and generate embeddings"
    )

    split_skills = [
    skill
    for skill in new_skillset.get("skills", [])
    if str(skill.get("@odata.type", "")).endswith("SplitSkill")
    ]
    if len(split_skills) != 1:
        skill_types = [
            skill.get("@odata.type")
            for skill in new_skillset.get("skills", [])
        ]
        raise RuntimeError(
            "Expected exactly one Text Split skill, "
            f"found {len(split_skills)}. Skill types: {skill_types}"
        )

    split_skill = split_skills[0]
    split_skill["textSplitMode"] = "pages"
    split_skill["maximumPageLength"] = MAXIMUM_PAGE_LENGTH
    split_skill["pageOverlapLength"] = PAGE_OVERLAP_LENGTH
    split_skill["maximumPagesToTake"] = 0

    projections = new_skillset.get("indexProjections") or {}
    for selector in projections.get("selectors", []):
        selector["targetIndexName"] = NEW_INDEX

    return restore_redacted_api_keys(new_skillset, embedding_api_key)


def build_new_indexer(base_indexer: dict) -> dict:
    """Clone the indexer, reusing the same data source."""
    new_indexer = rename_v2_to_v3(copy.deepcopy(base_indexer))
    new_indexer["name"] = NEW_INDEXER
    new_indexer["dataSourceName"] = BASE_DATASOURCE
    new_indexer["skillsetName"] = NEW_SKILLSET
    new_indexer["targetIndexName"] = NEW_INDEX
    new_indexer["schedule"] = None
    new_indexer["disabled"] = False
    return new_indexer



def wait_for_indexer(endpoint: str, headers: dict[str, str]) -> dict:
    """Poll the rag-v3 indexer until it succeeds, fails, or times out."""
    deadline = time.time() + 10 * 60

    while time.time() < deadline:
        status = get_definition(
            endpoint, headers, f"/indexers/{NEW_INDEXER}/status"
        )
        last_result = status.get("lastResult") or {}
        state = last_result.get("status")

        print(f"Indexer status: {state or 'starting'}")

        if state == "success":
            return last_result
        if state in {"transientFailure", "persistentFailure"}:
            raise RuntimeError(f"Indexer failed: {last_result}")

        time.sleep(5)

    raise TimeoutError("Timed out waiting for the rag-v3 indexer.")


def main() -> None:
    """Create rag-v3 beside rag-v2 and run its indexer once."""
    endpoint, headers = load_settings()

    resources = [
        (f"/indexes/{NEW_INDEX}", f"index {NEW_INDEX}"),
        (f"/skillsets/{NEW_SKILLSET}", f"skillset {NEW_SKILLSET}"),
        (f"/indexers/{NEW_INDEXER}", f"indexer {NEW_INDEXER}"),
    ]
    existing = [
        label for path, label in resources if exists(endpoint, headers, path)
    ]
    if existing:
        raise RuntimeError(
            "Refusing to overwrite existing resource(s): "
            + ", ".join(existing)
        )

    print("Reading rag-v2 baseline definitions...")
    base_index = get_definition(endpoint, headers, f"/indexes/{BASE_INDEX}")
    base_skillset = get_definition(
        endpoint, headers, f"/skillsets/{BASE_SKILLSET}"
    )
    base_indexer = get_definition(
        endpoint, headers, f"/indexers/{BASE_INDEXER}"
    )

    embedding_api_key = os.environ["AZURE_OPENAI_API_KEY"]
    new_index = build_new_index(base_index, embedding_api_key)
    new_skillset = build_new_skillset(
        base_skillset, embedding_api_key
    )
    new_indexer = build_new_indexer(base_indexer)

    print(f"Creating index {NEW_INDEX}...")
    request(
        "PUT",
        endpoint,
        headers,
        f"/indexes/{NEW_INDEX}",
        json_body=new_index,
    )

    print(f"Creating skillset {NEW_SKILLSET}...")
    request(
        "PUT",
        endpoint,
        headers,
        f"/skillsets/{NEW_SKILLSET}",
        json_body=new_skillset,
    )

    print(f"Creating indexer {NEW_INDEXER}...")
    request(
        "PUT",
        endpoint,
        headers,
        f"/indexers/{NEW_INDEXER}",
        json_body=new_indexer,
    )

    print(f"Running indexer {NEW_INDEXER}...")
    request("POST", endpoint, headers, f"/indexers/{NEW_INDEXER}/run")

    result = wait_for_indexer(endpoint, headers)

    count_response = request(
        "GET", endpoint, headers, f"/indexes/{NEW_INDEX}/docs/$count"
    )
    chunk_count = count_response.text.strip()

    print()
    print("rag-v3 chunking variant ready")
    print(f"- Chunk size: {MAXIMUM_PAGE_LENGTH} characters")
    print(f"- Overlap: {PAGE_OVERLAP_LENGTH} characters")
    print(f"- Items processed: {result.get('itemsProcessed')}")
    print(f"- Items failed: {result.get('itemsFailed')}")
    print(f"- Indexed chunks: {chunk_count}")
    print("- Baseline rag-v2 was not modified.")


if __name__ == "__main__":
    main()