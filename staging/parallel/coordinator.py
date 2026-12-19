#!/usr/bin/env python3
"""Offline, bounded multi-agent review coordinator. Outputs never enter training."""
import argparse
import hashlib
import json
import os
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'staging/parallel'
AGENTS=('opencode','cline','kilo','codex')
ENUM={'PASS','FAIL','UNCERTAIN'}
VALIDATOR_VERSION=3
FIELDS={'document_id','relevance_status','proposed_topic_id','proposed_subtopic','mapping_rationale','evidence_text','issues','optional_question','optional_answer'}

def load(p):
 return json.loads(p.read_text())
def lines(p):
 return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
def sha(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()
def atomic(p,obj,jsonl=False):
 p.parent.mkdir(parents=True,exist_ok=True)
 text=(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in obj) if jsonl else json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 tmp=p.with_name(p.name+f'.{os.getpid()}.tmp');tmp.write_text(text);os.replace(tmp,p)
def url(r):return r.get('source_url')
def group(r):return r.get('split_group')
def overlaps(r,ev):
 return any((r.get('content_hash') and r.get('content_hash')==e.get('content_hash')) or (url(r) and url(r)==url(e)) or (group(r) and group(r)==group(e)) for e in ev)
def jobpath(job):
 if job not in [f'job{i:02}' for i in range(1,11)]:raise ValueError('Unknown job ID')
 return BASE/'jobs'/job

def init():
 if (BASE/'manifest.json').exists():
  print('Already initialized; preserving jobs and outputs.');return
 taxonomy=load(ROOT/'taxonomy.json')['topics'];corpus=lines(ROOT/'corpus/validated.jsonl');ev=lines(ROOT/'evaluation/heldout.jsonl')
 memberships=defaultdict(set)
 for f in sorted((ROOT/'instructions').glob('*.jsonl')):
  for r in lines(f):
   for key in [('url',url(r)),('group',group(r))]:
    if key[1]:memberships[key].add(r.get('split',f.stem))
 jobs=[]
 for num in range(1,11):
  jid=f'job{num:02}';topics=[f'T{i:02}' for i in range((num-1)*5+1,num*5+1)];agent=AGENTS[(num-1)%4];docs=[]
  for tid in topics:
   eligible=[r for r in corpus if r['topic_id']==tid and not overlaps(r,ev)]
   for r in eligible[:2]:
    ss=memberships[('url',url(r))]|memberships[('group',group(r))]
    split=next(iter(ss)) if len(ss)==1 else 'unassigned' if not ss else 'conflict'
    meta={k:v for k,v in r.items() if k!='text'}
    docs.append(dict(document_id=r['id'],original_topic_id=tid,text=r['text'][:1800],original_metadata=meta,inherited_split=split))
  payload=dict(job_id=jid,assigned_agent=agent,topic_ids=topics,taxonomy=taxonomy,documents=docs)
  path=jobpath(jid);atomic(path/'input.json',payload)
  (path/'PROMPT.md').write_text(f'''# Bounded review: {jid} / {agent}
Read input.json and audit EVERY document ID exactly once. Work only in this job folder.
Read-only inputs; do not alter corpus, instructions, release files, other jobs or configuration.
No scraping, network, package installation, model training or full rebuild. No subagents.
Evaluate document relevance to the Bangladesh-focused assistant and taxonomy from the
actual text. Generic language/science explanations may be relevant; foreign biographies
and unrelated keyword search hits usually are not. Remap using the FULL taxonomy if
supported; never default to the first subtopic. If ambiguous, mark UNCERTAIN and use
null mapping. FAIL must have null mapping. Retain full entity names, never clipped prefixes.
You may write at most ONE QA per document, only for PASS with supported mapping.
The entire evidence_text must be a verbatim substring of input text, and the entire
optional_answer must be a verbatim substring of evidence_text. No partial-prefix match.
Question must directly ask what the answer establishes. Otherwise use null QA.
Provide rationale for every decision. PASS is AI editorial judgment, not factual or
human verification. Licenses remain needs_review; all outputs excluded from training.
Do not resolve licenses or invent facts. Do not change or invent splits.
Save response.json containing ONLY this JSON object (no fences):
{{"job_id":"{jid}","reviewer_agent":"{agent}","records":[{{"document_id":"actual input ID","relevance_status":"PASS|FAIL|UNCERTAIN","proposed_topic_id":null,"proposed_subtopic":null,"mapping_rationale":"specific reason","evidence_text":"verbatim excerpt or empty when no usable evidence","issues":[],"optional_question":null,"optional_answer":null}}],"missing_topics":[],"summary":"short honest summary"}}
missing_topics must list exactly the topic IDs with no documents in input.json.
Complete 100% of provided IDs, once each. Do not call this a full dataset rebuild.
''')
  jobs.append(dict(job_id=jid,assigned_agent=agent,topic_ids=topics,documents=len(docs),wave=1 if num<=4 else 2,input_sha256=sha(path/'input.json')))
 protected=[]
 for directory in ('corpus','evaluation','instructions','rag','archives'):
  protected.extend(p for p in (ROOT/directory).rglob('*') if p.is_file())
 protected.extend(ROOT/f for f in ('taxonomy.json','source_registry.jsonl','checksums.sha256','STATUS.md','validation_report.json') if (ROOT/f).exists())
 manifest=dict(version=1,scope='bounded source relevance/taxonomy review, no training',jobs=jobs,release_fingerprints={str(p.relative_to(ROOT)):sha(p) for p in protected})
 atomic(BASE/'manifest.json',manifest)
 status();print('Initialized 10 jobs; first wave job01–job04.')

def ensure_integrity(manifest):
 for name,digest in manifest['release_fingerprints'].items():
  p=ROOT/name
  if not p.is_file() or sha(p)!=digest:raise ValueError('Protected input changed: '+name)

def validate_payload(payload,response,corpus,ev):
 if not isinstance(response,dict) or set(response)!={'job_id','reviewer_agent','records','missing_topics','summary'}:raise ValueError('Invalid top-level schema')
 if response['job_id']!=payload['job_id'] or response['reviewer_agent']!=payload['assigned_agent']:raise ValueError('Job or reviewer identity mismatch')
 if not isinstance(response['summary'],str) or not response['summary'].strip():raise ValueError('Missing summary')
 docs={d['document_id']:d for d in payload['documents']};records=response['records']
 if not isinstance(records,list) or len(records)!=len(docs):raise ValueError('Incomplete document coverage')
 missing=[t for t in payload['topic_ids'] if not any(d['original_topic_id']==t for d in docs.values())]
 if response['missing_topics']!=missing:raise ValueError('Incorrect missing_topics')
 sources={r['id']:r for r in corpus};seen=set();normalized=[]
 for r in records:
  if not isinstance(r,dict) or set(r)!=FIELDS:raise ValueError('Invalid record schema')
  did=r['document_id']
  if not isinstance(did,str) or did not in docs or did in seen:raise ValueError('Unknown/duplicate document ID')
  seen.add(did);doc=docs[did];source=sources[did];state=r['relevance_status']
  if state not in ENUM:raise ValueError('Invalid relevance enum')
  if overlaps(source,ev):raise ValueError('Evaluation source leakage')
  if not isinstance(r['mapping_rationale'],str) or not r['mapping_rationale'].strip():raise ValueError('Missing mapping rationale')
  if not isinstance(r['issues'],list) or any(not isinstance(x,str) for x in r['issues']):raise ValueError('Invalid issues')
  tid,sub=r['proposed_topic_id'],r['proposed_subtopic']
  if (tid is None)!=(sub is None):raise ValueError('Partial mapping')
  if tid is not None and (tid not in payload['taxonomy'] or sub not in payload['taxonomy'][tid]['subtopics']):raise ValueError('Invalid taxonomy mapping')
  if state in {'FAIL','UNCERTAIN'} and tid is not None:raise ValueError('Rejected/uncertain records require null mapping')
  if state=='PASS' and tid is None:raise ValueError('PASS requires an explicit mapping')
  evidence=r['evidence_text'];q,a=r['optional_question'],r['optional_answer']
  if not isinstance(evidence,str) or (evidence and (evidence not in doc['text'] or evidence not in source['text'])):raise ValueError('Evidence is not a full input/corpus substring')
  if state=='PASS' and not evidence.strip():raise ValueError('PASS requires evidence')
  if (q is None)!=(a is None):raise ValueError('Partial QA')
  if q is not None:
   if state!='PASS' or not isinstance(q,str) or not q.strip() or not isinstance(a,str) or not a.strip() or a not in evidence:raise ValueError('Unsupported QA: entire answer must match evidence')
   alpha=[ch for ch in q if ch.isalpha()]
   if any(not ('\u0980'<=ch<='\u09ff' or 'A'<=ch<='Z' or 'a'<=ch<='z') for ch in alpha):raise ValueError('Question contains alphabetic characters outside Bengali/ASCII Latin')
   if not alpha or sum('\u0980'<=ch<='\u09ff' for ch in alpha)/len(alpha)<=0.5:raise ValueError('Question must be predominantly Bengali (format check only)')
  trusted=dict(r)
  trusted.update(job_id=payload['job_id'],reviewer_agent=payload['assigned_agent'],original_topic_id=doc['original_topic_id'],source_metadata=doc['original_metadata'],inherited_split=doc['inherited_split'],reviewer_type='automated',review_method='AI editorial judgment; schema checks do not verify semantics',license_status='needs_review',verification_status='pending',excluded_from_training=True,editorial_status='pending_coordinator_review')
  normalized.append(trusted)
 if seen!=set(docs):raise ValueError('Incomplete document IDs')
 return normalized

def validate(job):
 path=jobpath(job);manifest=load(BASE/'manifest.json');ensure_integrity(manifest)
 item=next(j for j in manifest['jobs'] if j['job_id']==job)
 if sha(path/'input.json')!=item['input_sha256']:raise ValueError('Job input changed')
 key=sha(path/'response.json')
 edits_path=path/'coordinator_edits.json'
 edits_hash=sha(edits_path) if edits_path.exists() else None
 if (path/'validation.json').exists() and (path/'results.jsonl').exists():
  cached=load(path/'validation.json')
  if cached.get('validator_version')==VALIDATOR_VERSION and cached.get('valid') and cached.get('response_sha256')==key and cached.get('results_sha256')==sha(path/'results.jsonl') and cached.get('coordinator_edits_sha256')==edits_hash:
   print(job+': valid (cached)');return
 try:
  records=validate_payload(load(path/'input.json'),load(path/'response.json'),lines(ROOT/'corpus/validated.jsonl'),lines(ROOT/'evaluation/heldout.jsonl'))
 except (ValueError,KeyError,TypeError) as e:
  atomic(path/'validation.json',dict(valid=False,error=str(e),response_sha256=key));raise
 if edits_path.exists():
  edits=load(edits_path)
  for record in records:
   changes=[c for c in edits['changes'] if c['document_id']==record['document_id']]
   if changes:
    record['coordinator_edits']=dict(editor=edits['editor'],reviewer_type='automated',changes=changes,
                                   original_response=edits['original_response'],edit_log_sha256=edits_hash)
 atomic(path/'results.jsonl',records,True)
 atomic(path/'validation.json',dict(valid=True,validator_version=VALIDATOR_VERSION,response_sha256=key,results_sha256=sha(path/'results.jsonl'),coordinator_edits_sha256=edits_hash,records=len(records),semantic_verification=False))
 print(job+f': valid schema/provenance, {len(records)} records; semantics not independently verified')

def status():
 manifest=load(BASE/'manifest.json');rows=[]
 for j in manifest['jobs']:
  p=jobpath(j['job_id']);state='waiting';detail='Not launched'
  run=load(p/'run.json') if (p/'run.json').exists() else {}
  if run:
   reported=run.get('status','unknown')
   state='running' if reported=='running' else 'needs_attention'
   detail=run.get('error') or ('Worker reports running; inspect run.json before retrying' if state=='running' else 'Worker state: '+str(reported))
  # A completed response must be validated even when a worker still reports running.
  if (p/'response.json').exists():
   state='needs_attention';detail='Response received; validation pending'
   if (p/'validation.json').exists():
    v=load(p/'validation.json')
    current=(v.get('valid') is True and
             v.get('validator_version')==VALIDATOR_VERSION and
             v.get('response_sha256')==sha(p/'response.json') and
             (p/'results.jsonl').exists() and
             v.get('results_sha256')==sha(p/'results.jsonl') and
             (p/'input.json').exists() and
             j.get('input_sha256')==sha(p/'input.json'))
    state='validated' if current else 'invalid_or_changed'
    detail='Schema/provenance checks passed; semantics not independently verified' if current else str(v.get('error') or 'Response, input or normalized result changed; revalidate')
  elif (p/'validation.json').exists():
   state='invalid_or_changed';detail='Validation exists but response is missing'
  rows.append(dict(**j,status=state,detail=detail))
 text='# Parallel review board\n\nPersisted worker and validation states; inspect run.json and logs before retrying.\nSchema/provenance validation is not semantic verification.\n\n| Job | Agent | Topics | Docs | Wave | State | Detail |\n|---|---|---|---:|---:|---|---|\n'
 for r in rows:
  detail=str(r['detail']).replace('\n',' ').replace('|','/')[:280]
  text+=f"| {r['job_id']} | {r['assigned_agent']} | {', '.join(r['topic_ids'])} | {r['documents']} | {r['wave']} | {('schema_validated' if r['status']=='validated' else r['status'])} | {detail} |\n"
 temp=BASE/'board.md.tmp';temp.write_text(text);os.replace(temp,BASE/'board.md')
 print('\n'.join(r['job_id']+' '+r['assigned_agent']+' '+r['status']+' '+str(r['detail']) for r in rows))
 return rows

def merge():
 manifest=load(BASE/'manifest.json');ensure_integrity(manifest);rows=[]
 for j in manifest['jobs']:
  p=jobpath(j['job_id'])
  if not (p/'response.json').exists():continue
  validate(j['job_id']);rows.extend(lines(p/'results.jsonl'))
 if len({r['document_id'] for r in rows})!=len(rows):raise ValueError('Cross-job duplicate document')
 atomic(BASE/'merged_review.jsonl',rows,True)
 atomic(BASE/'release_summary.json',dict(validator_version=VALIDATOR_VERSION,schema_validated_records=len(rows),schema_validated_jobs=len({r['job_id'] for r in rows}),editorial_pending_records=sum(r.get('editorial_status')=='pending_coordinator_review' for r in rows),training_eligible_records=0,excluded_from_training_records=sum(r.get('excluded_from_training') is True for r in rows),release_status='held_for_coordinator_editorial_review',semantic_truth_verified=False,full_dataset_rebuild=False))
 status();print(f'Merged {len(rows)} schema-validated records; editorial hold remains; training untouched.')

def main():
 p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
 for name in ('init','status','merge'):sub.add_parser(name)
 v=sub.add_parser('validate');v.add_argument('job')
 args=p.parse_args()
 try:
  if args.command=='validate':validate(args.job)
  else:globals()[args.command]()
 except (ValueError,KeyError,TypeError,FileNotFoundError) as e:p.exit(1,str(e)+'\n')
if __name__=='__main__':main()
