import json,os,time,boto3
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).parents[1]/'aws-bedrock-managed-kb/.env')
qs=json.loads((Path(__file__).parent/'questions.json').read_text())
c=boto3.client('bedrock-agent-runtime',region_name=os.getenv('AWS_REGION','eu-west-1'))
r1=r5=mrr=0;n=0
for item in qs:
 if item['expected_source']=='REFUSE':continue
 n+=1;t=time.time();r=c.retrieve(knowledgeBaseId=os.environ['BEDROCK_KB_ID'],retrievalQuery={'text':item['question']},retrievalConfiguration={'managedSearchConfiguration':{'numberOfResults':5}})
 sources=[x['location']['s3Location']['uri'].split('.amazonaws.com/')[-1] for x in r['retrievalResults']]
 rank=sources.index(item['expected_source'])+1 if item['expected_source'] in sources else 0
 r1+=rank==1;r5+=rank>0;mrr+=1/rank if rank else 0
 print(rank,sources[:2],round((time.time()-t)*1000),'ms',item['question'])
print({'n':n,'Recall@1':r1/n,'Recall@5':r5/n,'MRR':mrr/n})
