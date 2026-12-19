#!/usr/bin/env python3
"""Integrate AI editorial decisions into staging; never approve training rights/truth."""
import argparse
import json
from collections import Counter
from datetime import datetime, timezone
import coordinator as c

FIELDS={'document_id','source_status','qa_status','proposed_topic_id','proposed_subtopic','rationale','qa_rationale','reviewer','reviewer_type','factual_verification','license_status','excluded_from_training'}

def validate_review(payload, normalized, reviews):
 docs={d['document_id']:d for d in payload['documents']}
 results={r['document_id']:r for r in normalized}
 if len(normalized)!=len(docs) or set(results)!=set(docs):raise ValueError('Normalized document coverage differs')
 if not isinstance(reviews,list) or len(reviews)!=len(docs):raise ValueError('Incomplete editorial coverage')
 seen=set();sources=[];qas=[];held=[]
 for review in reviews:
  if not isinstance(review,dict) or set(review)!=FIELDS:raise ValueError('Invalid editorial schema')
  did=review['document_id']
  if not isinstance(did,str) or did not in docs or did in seen:raise ValueError('Unknown/duplicate editorial ID')
  seen.add(did);doc=docs[did];r=results[did]
  state,qa=review['source_status'],review['qa_status']
  if state not in {'ACCEPT','REJECT','UNCERTAIN'} or qa not in {'ACCEPT','REJECT','NOT_PROPOSED'}:raise ValueError('Invalid editorial enum')
  if review['reviewer']!='codex_editorial' or review['reviewer_type']!='automated' or review['factual_verification']!='pending' or review['license_status']!='needs_review' or review['excluded_from_training'] is not True:raise ValueError('Editorial review must retain pending verification/license and training exclusion')
  for key in ('rationale','qa_rationale'):
   if not isinstance(review[key],str) or not review[key].strip():raise ValueError('Missing editorial rationale')
  tid,sub=review['proposed_topic_id'],review['proposed_subtopic']
  if state=='ACCEPT':
   if not isinstance(tid,str) or tid not in payload['taxonomy'] or sub not in payload['taxonomy'][tid]['subtopics']:raise ValueError('Accepted source needs valid explicit mapping')
  elif tid is not None or sub is not None:raise ValueError('Rejected/uncertain source mapping must be null')
  has_qa=r.get('optional_question') is not None and r.get('optional_answer') is not None
  if qa in {'ACCEPT','REJECT'} and not has_qa:raise ValueError('QA verdict refers to absent QA')
  if qa=='NOT_PROPOSED' and has_qa:raise ValueError('Existing QA needs an explicit decision')
  if qa=='ACCEPT' and state!='ACCEPT':raise ValueError('QA cannot be accepted from an unaccepted source')
  common=dict(job_id=payload['job_id'],document_id=did,source_metadata=doc['original_metadata'],input_excerpt=doc['text'],inherited_split=doc['inherited_split'],topic_id=tid,subtopic=sub,editorial_review=review,editorial_status='accepted_for_next_phase' if state=='ACCEPT' else state.lower(),reviewer_type='automated',factual_verification='pending',verification_status='pending',license_status='needs_review',excluded_from_training=True,training_ready=False)
  if state=='ACCEPT':sources.append(common)
  if state!='ACCEPT' or qa=='REJECT':held.append(common)
  if qa=='ACCEPT':
   q,a,e=r['optional_question'],r['optional_answer'],r['evidence_text']
   if not all(isinstance(t,str) and t.strip() for t in (q,a,e)) or e not in doc['text'] or a not in e:raise ValueError('Accepted QA lacks full exact evidence/answer')
   alpha=[ch for ch in q if ch.isalpha()]
   if not alpha or any(not ('\u0980'<=ch<='\u09ff' or ch.isascii()) for ch in alpha) or sum('\u0980'<=ch<='\u09ff' for ch in alpha)/len(alpha)<=.5:raise ValueError('Accepted question language format invalid')
   qas.append(dict(common,messages=[dict(role='user',content=q),dict(role='assistant',content=a)],evidence_text=e))
 return sources,qas,held

def integrate(require_complete=False):
 manifest=c.load(c.BASE/'manifest.json');c.ensure_integrity(manifest)
 accepted=[];qas=[];held=[];done=[];missing=[];fingerprints={};seen=set();decisions=Counter()
 for job in manifest['jobs']:
  jid=job['job_id'];p=c.jobpath(jid)
  if not (p/'response.json').exists() or not (p/'editorial_review.jsonl').exists():missing.append(jid);continue
  c.validate(jid)
  payload=c.load(p/'input.json');reviews=c.lines(p/'editorial_review.jsonl')
  a,q,h=validate_review(payload,c.lines(p/'results.jsonl'),reviews)
  for d in payload['documents']:
   if d['document_id'] in seen:raise ValueError('Duplicate source across jobs')
   seen.add(d['document_id'])
  accepted+=a;qas+=q;held+=h;done.append(jid)
  decisions.update(r['source_status'] for r in reviews)
  fingerprints[jid]={name:c.sha(p/name) for name in ['input.json','response.json','results.jsonl','editorial_review.jsonl']}
 expected=sum(j['documents'] for j in manifest['jobs'])
 complete=not missing and len(done)==len(manifest['jobs'])==10 and len(seen)==expected==96
 summary=dict(generated_at=datetime.now(timezone.utc).isoformat(),scope='bounded 96-document pilot, not full corpus review',complete=complete,status='complete_editorial_pilot' if complete else 'incomplete_editorial_pilot',completed_jobs=done,missing_jobs=missing,reviewed_documents=len(seen),expected_documents=expected,source_decisions=dict(decisions),accepted_sources=len(accepted),accepted_qa=len(qas),rejected_or_uncertain_records=len(held),training_eligible_records=0,license_status='needs_review',factual_verification='pending',release_status='not_training_ready',protected_release_files=len(manifest['release_fingerprints']),input_fingerprints=fingerprints,manifest_sha256=c.sha(c.BASE/'manifest.json'))
 c.ensure_integrity(manifest)
 for name,rows in [('editorial_accepted_sources.jsonl',accepted),('editorial_accepted_qa.jsonl',qas),('editorial_rejected_or_uncertain.jsonl',held)]:c.atomic(c.BASE/name,rows,True)
 summary['output_fingerprints']={name:c.sha(c.BASE/name) for name in ['editorial_accepted_sources.jsonl','editorial_accepted_qa.jsonl','editorial_rejected_or_uncertain.jsonl']}
 c.atomic(c.BASE/'editorial_summary.json',summary)
 print(json.dumps({k:v for k,v in summary.items() if k not in {'input_fingerprints','output_fingerprints'}},indent=2))
 if require_complete and not complete:raise ValueError('Editorial pilot incomplete; missing '+', '.join(missing))
 return summary

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--complete',action='store_true');args=p.parse_args()
 try:integrate(args.complete)
 except (ValueError,KeyError,TypeError,FileNotFoundError) as e:p.exit(1,str(e)+'\n')
if __name__=='__main__':main()
