import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import editorial_gate as g
class EditorialGateTests(unittest.TestCase):
 def setUp(self):
  self.payload={'job_id':'job01','taxonomy':{'T01':{'subtopics':['one']},'T02':{'subtopics':['two']}},'documents':[{'document_id':'d','text':'পূর্ণ নাম একটি প্রতিষ্ঠান।','original_metadata':{'source_url':'public'},'inherited_split':'test'}]}
  self.records=[{'document_id':'d','optional_question':'পূর্ণ নাম কী?','optional_answer':'একটি প্রতিষ্ঠান','evidence_text':'পূর্ণ নাম একটি প্রতিষ্ঠান।'}]
  self.review=[dict(document_id='d',source_status='ACCEPT',qa_status='ACCEPT',proposed_topic_id='T02',proposed_subtopic='two',rationale='Independent remap',qa_rationale='Direct answer',reviewer='codex_editorial',reviewer_type='automated',factual_verification='pending',license_status='needs_review',excluded_from_training=True)]
 def run_gate(self):return g.validate_review(self.payload,self.records,self.review)
 def test_remap_keeps_split_and_no_promotion(self):
  a,q,h=self.run_gate();self.assertEqual(q[0]['topic_id'],'T02');self.assertEqual(q[0]['inherited_split'],'test');self.assertTrue(q[0]['excluded_from_training']);self.assertFalse(q[0]['training_ready'])
 def test_unknown_id(self):
  self.review[0]['document_id']='invented'
  with self.assertRaises(ValueError):self.run_gate()
 def test_duplicate_id(self):
  self.review.append(copy.deepcopy(self.review[0]))
  with self.assertRaises(ValueError):self.run_gate()
 def test_invalid_mapping(self):
  self.review[0]['proposed_subtopic']='invented'
  with self.assertRaises(ValueError):self.run_gate()
 def test_qa_on_rejected_source(self):
  self.review[0].update(source_status='REJECT',proposed_topic_id=None,proposed_subtopic=None)
  with self.assertRaises(ValueError):self.run_gate()
 def test_absent_qa_cannot_reject_or_accept(self):
  for verdict in ['ACCEPT','REJECT']:
   self.review[0]['qa_status']=verdict;self.records[0]['optional_question']=None
   with self.assertRaises(ValueError):self.run_gate()
 def test_prefix_only_answer_rejected(self):
  self.records[0]['optional_answer']='একটি প্রতিষ্ঠান কিন্তু মিথ্যা বাক্য'
  with self.assertRaises(ValueError):self.run_gate()
 def test_false_license_resolution_rejected(self):
  self.review[0]['license_status']='resolved'
  with self.assertRaises(ValueError):self.run_gate()
 def test_nonnull_uncertain_mapping_rejected(self):
  self.review[0]['source_status']='UNCERTAIN'
  with self.assertRaises(ValueError):self.run_gate()
if __name__=='__main__':unittest.main()
