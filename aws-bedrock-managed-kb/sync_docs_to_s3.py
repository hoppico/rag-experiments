"""Sync Git-versioned synthetic documents to S3 and start KB ingestion.
Git is source of truth; S3 objects carry git commit + SHA256 metadata.
"""
import hashlib, os, subprocess
from pathlib import Path
import boto3
from dotenv import load_dotenv
load_dotenv(Path(__file__).with_name('.env'))
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'synthetic-rag-documents-expanded'
BUCKET=os.getenv('AWS_S3_BUCKET','hoppico-rag-proof-docs-ie-2026')
REGION=os.getenv('AWS_REGION','eu-west-1')
KB=os.environ['BEDROCK_KB_ID']; SOURCE=os.environ['BEDROCK_DATA_SOURCE_ID']
commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
s3=boto3.client('s3',region_name=REGION)
files=sorted(DOCS.glob('*-expanded.md'))+sorted((DOCS/'images').glob('*.png'))
for p in files:
    data=p.read_bytes(); digest=hashlib.sha256(data).hexdigest()
    key=str(p.relative_to(DOCS)).replace('\\','/')
    s3.put_object(Bucket=BUCKET,Key=key,Body=data,ContentType='text/markdown' if p.suffix=='.md' else 'image/png',Metadata={'git-commit':commit,'sha256':digest,'source':'github-rag-experiments'})
    print(key,digest[:12],commit[:12])
bedrock=boto3.client('bedrock-agent',region_name=REGION)
job=bedrock.start_ingestion_job(knowledgeBaseId=KB,dataSourceId=SOURCE)
print('ingestion started',job['ingestionJob']['ingestionJobId'],job['ingestionJob']['status'])
