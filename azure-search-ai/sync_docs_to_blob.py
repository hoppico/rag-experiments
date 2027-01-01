"""Sync versioned synthetic documents from this repository to Azure Blob Storage.

Git is the source of truth. Each upload carries git commit and SHA256 metadata,
so indexed chunks can be traced to an exact document version. After upload,
run the Azure AI Search indexer explicitly; ingestion is not silent.
"""
import hashlib, os, subprocess
from pathlib import Path
from azure.storage.blob import BlobServiceClient, ContentSettings
from azure.search.documents.indexes import SearchIndexerClient
from azure.core.credentials import AzureKeyCredential

from dotenv import load_dotenv
load_dotenv(Path(__file__).with_name('.env'))

ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'synthetic-rag-documents-expanded'
commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
blob=BlobServiceClient.from_connection_string(os.environ['AZURE_STORAGE_CONNECTION_STRING'])
container=blob.get_container_client(os.getenv('AZURE_BLOB_CONTAINER','rag-proof-docs'))
for path in sorted(DOCS.glob('*-expanded.md')):
    data=path.read_bytes(); digest=hashlib.sha256(data).hexdigest()
    client=container.get_blob_client(path.name)
    client.upload_blob(data,overwrite=True,content_settings=ContentSettings(content_type='text/markdown'),metadata={'git_commit':commit,'sha256':digest,'source':'github-rag-experiments'})
    print(path.name,digest[:12],commit[:12])
indexer=SearchIndexerClient(os.environ['AZURE_SEARCH_ENDPOINT'],AzureKeyCredential(os.environ['AZURE_SEARCH_ADMIN_KEY']))
indexer.run_indexer(os.getenv('AZURE_SEARCH_INDEXER','rag-proof-indexer'))
print('indexer started')
