import copy
import importlib.util
import unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('coordinator',P/'coordinator.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
class ValidationTests(unittest.TestCase):
 def setUp(self):
  self.payload=c.load(P/'jobs/job01/input.json')
  self.corpus=c.lines(c.ROOT/'corpus/validated.jsonl')
  self.ev=c.lines(c.ROOT/'evaluation/heldout.jsonl')
  self.response=dict(job_id='job01',reviewer_agent='opencode',records=[dict(document_id=d['document_id'],relevance_status='UNCERTAIN',proposed_topic_id=None,proposed_subtopic=None,mapping_rationale='Insufficient basis for a precise branch; retain as uncertain.',evidence_text=d['text'][:60],issues=['mapping_uncertain'],optional_question=None,optional_answer=None) for d in self.payload['documents']],missing_topics=[],summary='Explicit uncertainty, no QA.')
 def check(self):return c.validate_payload(self.payload,self.response,self.corpus,self.ev)
 def test_valid_uncertain_preserves_provenance(self):
  out=self.check();self.assertEqual(len(out),len(self.payload['documents']))
  self.assertTrue(all(r['excluded_from_training'] and r['license_status']=='needs_review' for r in out))
  self.assertEqual(out[0]['inherited_split'],self.payload['documents'][0]['inherited_split'])
  self.assertTrue(all(r['editorial_status']=='pending_coordinator_review' for r in out))
 def test_duplicate_document_rejected(self):
  self.response['records'][1]['document_id']=self.response['records'][0]['document_id']
  with self.assertRaises(ValueError):self.check()
 def test_missing_document_rejected(self):
  self.response['records'].pop()
  with self.assertRaises(ValueError):self.check()
 def test_invalid_enum_rejected(self):
  self.response['records'][0]['relevance_status']='APPROVED'
  with self.assertRaises(ValueError):self.check()
 def test_extra_provenance_fields_rejected(self):
  self.response['records'][0]['license_status']='resolved'
  with self.assertRaises(ValueError):self.check()
 def test_invalid_mapping_rejected(self):
  self.response['records'][0].update(relevance_status='PASS',proposed_topic_id='T01',proposed_subtopic='Invented branch')
  with self.assertRaises(ValueError):self.check()
 def test_prefix_only_answer_rejected(self):
  r=self.response['records'][0];r.update(relevance_status='PASS',proposed_topic_id='T01',proposed_subtopic=self.payload['taxonomy']['T01']['subtopics'][0],optional_question='পূর্ণ নাম কী?',optional_answer=r['evidence_text']+' invented suffix')
  with self.assertRaises(ValueError):self.check()
 def test_prefix_only_evidence_rejected(self):
  self.response['records'][0]['evidence_text']+=' invented suffix'
  with self.assertRaises(ValueError):self.check()
 def test_eval_hash_leakage_rejected(self):
  source=next(r for r in self.corpus if r['id']==self.payload['documents'][0]['document_id'])
  self.ev=[dict(content_hash=source['content_hash'])]
  with self.assertRaises(ValueError):self.check()
 def test_english_question_rejected(self):
  r=self.response['records'][0]
  r.update(relevance_status='PASS',proposed_topic_id='T01',proposed_subtopic=self.payload['taxonomy']['T01']['subtopics'][0],optional_question='What does this describe?',optional_answer=r['evidence_text'])
  with self.assertRaisesRegex(ValueError,'predominantly Bengali'):self.check()
 def test_foreign_script_question_rejected(self):
  for q in ['বাংলাদেশের কতನೇ বৃহত্তম বিমানবন্দর?', 'বাংলাদেশের بنك কী?']:
   with self.subTest(question=q):
    r=self.response['records'][0]
    r.update(relevance_status='PASS',proposed_topic_id='T01',proposed_subtopic=self.payload['taxonomy']['T01']['subtopics'][0],optional_question=q,optional_answer=r['evidence_text'])
    with self.assertRaisesRegex(ValueError,'outside Bengali/ASCII Latin'):self.check()
 def test_bengali_question_ascii_acronym_allowed(self):
  r=self.response['records'][0]
  r.update(relevance_status='PASS',proposed_topic_id='T01',proposed_subtopic=self.payload['taxonomy']['T01']['subtopics'][0],optional_question='বাংলাদেশের ক্ষেত্রে BS-এর পূর্ণরূপ কী?',optional_answer=r['evidence_text'])
  self.assertEqual(self.check()[0]['editorial_status'],'pending_coordinator_review')
 def test_wrong_identity_rejected(self):
  self.response['reviewer_agent']='codex'
  with self.assertRaises(ValueError):self.check()
 def test_fail_mapping_rejected(self):
  self.response['records'][0].update(relevance_status='FAIL',proposed_topic_id='T01',proposed_subtopic=self.payload['taxonomy']['T01']['subtopics'][0])
  with self.assertRaises(ValueError):self.check()

class BoardTests(unittest.TestCase):
 def test_response_validation_overrides_running_and_detects_result_change(self):
  import contextlib,io,tempfile
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as folder:
   base=Path(folder);job=base/'jobs/job01';job.mkdir(parents=True)
   for name in ('input.json','response.json'):(job/name).write_text('{}')
   (job/'results.jsonl').write_text('{}\n')
   c.atomic(job/'run.json',dict(status='running'))
   item=dict(job_id='job01',assigned_agent='opencode',topic_ids=['T01'],documents=1,wave=1,input_sha256=c.sha(job/'input.json'))
   c.atomic(base/'manifest.json',dict(jobs=[item]))
   c.atomic(job/'validation.json',dict(valid=True,validator_version=c.VALIDATOR_VERSION,response_sha256=c.sha(job/'response.json'),results_sha256=c.sha(job/'results.jsonl')))
   with patch.object(c,'BASE',base),contextlib.redirect_stdout(io.StringIO()):
    self.assertEqual(c.status()[0]['status'],'validated')
    (job/'results.jsonl').write_text('changed\n')
    self.assertEqual(c.status()[0]['status'],'invalid_or_changed')
 def test_reports_run_error_without_response(self):
  import contextlib,io,tempfile
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as folder:
   base=Path(folder);job=base/'jobs/job01';job.mkdir(parents=True)
   c.atomic(base/'manifest.json',dict(jobs=[dict(job_id='job01',assigned_agent='opencode',topic_ids=['T01'],documents=1,wave=1,input_sha256='unused')]))
   c.atomic(job/'run.json',dict(status='needs_attention',error='Provider authentication missing'))
   with patch.object(c,'BASE',base),contextlib.redirect_stdout(io.StringIO()):
    row=c.status()[0]
    self.assertEqual(row['status'],'needs_attention')
    self.assertEqual(row['detail'],'Provider authentication missing')

if __name__=='__main__':unittest.main()
