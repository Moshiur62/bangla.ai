#!/usr/bin/env python3
"""Bounded AI editorial QA review; never a full rebuild or human verification."""
import copy, hashlib, json, re
from collections import Counter
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'staging/qa_rebuild'
def load(p): return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
def dump(n,v): (OUT/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def jsonl(n,rs): (OUT/n).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rs))
# Explicit per-record edits: index, taxonomy topic and branch, question, rationale.
REPAIRS=[
(2,'T02',0,'ভাষা আন্দোলন দিবস আর কোন কোন নামে পরিচিত?','Evidence explicitly names মাতৃভাষা দিবস and জাতীয় শহীদ দিবস.'),
(3,'T02',0,'ভাষাশহীদ আবদুল জব্বার কে ছিলেন?','Full personal name and context; evidence describes his role in the language movement.'),
(8,'T05',3,'বারবাজার ইউনিয়ন কোন উপজেলার অন্তর্গত?','Evidence names কালীগঞ্জ উপজেলা; local-body taxonomy branch.'),
(12,'T07',3,'জাতীয় আইনগত সহায়তা প্রদান সংস্থার দায়িত্ব কী?','Evidence states responsibility for legal aid for poor Bangladeshis; no legal advice.'),
(18,'T10',2,'আল-আরাফাহ্ ইসলামী ব্যাংক কী ধরনের ব্যাংক?','Full bank name; evidence describes a private Islamic commercial bank.'),
(19,'T10',1,'ঋণমান নির্ধারণ বা ক্রেডিট রেটিং বলতে কী বোঝায়?','Evidence defines evaluation of borrower repayment risk; loans branch, not deposits.'),
(20,'T11',1,'ডিজিটাল ব্যাংকিংয়ে কোন মাধ্যমে ব্যাংকিং পরিষেবা দেওয়া হয়?','Evidence explicitly says internet; internet-banking branch.'),
(22,'T12',0,'আয়কর গোয়েন্দা ও তদন্ত ইউনিট কোন বোর্ডের অধীন?','Full agency name; evidence explicitly names জাতীয় রাজস্ব বোর্ড.'),
(26,'T14',0,'ফ্রিল্যান্সার.কম কী ধরনের ওয়েবসাইট?','Evidence describes an online marketplace for freelancers.'),
(27,'T14',1,'বিশ্ব ভোক্তা অধিকার দিবস কেন পালিত হয়?','Evidence gives consumer rights and protection as the purpose; international scope retained.'),
(34,'T18',3,'খাদ্য সুরক্ষা বলতে কী বোঝায়?','Evidence defines food safety methods; no medical treatment claims.'),
(39,'T20',0,'জরুরি চিকিৎসাসেবা বা EMS সাধারণত কোথায় দেওয়া হয়?','Evidence describes out-of-hospital ambulance care; no invented advice or phone numbers.'),
(45,'T23',0,'প্রাথমিক বিদ্যালয়ে শিশুরা কোন স্তরের আনুষ্ঠানিক শিক্ষা পায়?','Evidence explicitly states primary education; full institution type retained.'),
(58,'T30',0,'বাংলা স্বরবর্ণ কীভাবে উচ্চারিত হতে পারে?','Evidence states pronunciation without consonants; full grammatical concept retained.'),
(64,'T33',0,'পহেলা ফাল্গুন বাংলা পঞ্জিকার কোন মাসের প্রথম দিন?','Evidence explicitly identifies the first day of ফাল্গুন; calendar observance fits festivals.'),
(70,'T36',2,'প্রতিবন্ধী অধিকার আন্দোলনের লক্ষ্য কী?','Evidence explicitly states equal rights and opportunities for disabled people.'),
(74,'T38',3,'ওসমানী আন্তর্জাতিক বিমানবন্দর বাংলাদেশের কততম বৃহত্তম আন্তর্জাতিক বিমানবন্দর হিসেবে উল্লেখিত?','Evidence says third largest; wording attributes the ranking to retained evidence, not current verification.'),
(77,'T39',4,'ভূমি জরিপের ক্ষেত্রে বি এস বা BS-এর পূর্ণরূপ কী?','Evidence explicitly expands BS as বাংলাদেশ সার্ভে; land-survey branch.'),
(82,'T42',1,'বায়ুদূষণ বলতে কী বোঝায়?','Evidence defines harmful substances in air; pollution branch replaces forests default.'),
(90,'T46',1,'উৎপাদনী কৃত্রিম বুদ্ধিমত্তা কী কী ধরনের বিষয়বস্তু তৈরি করতে পারে?','Evidence lists text, images and other media; complete AI concept retained.')]
# All 100 originals were read against their retained answers. These are editorial
# decisions, not a runtime keyword classifier. Missing mapping proof stays uncertain.
ISSUES={
0:'Place introduction does not establish ancient Bengal history.',1:'Movement concerns Gujarat, not Bengal history.',
4:'Time standard has no matching listed geography branch.',5:'Cuisine belongs to food/culture, not geography.',6:'US constitutional proposal is not Bangladesh Constitution 1972.',7:'Cabinet introduction concerns executive government, not assigned Constitution branch.',
10:'Website registration is not a citizen-service record.',11:'Writer biography is unrelated to citizen services.',13:'Pakistani charity introduction does not establish legal aid.',14:'Sikkim election is outside Bangladesh election scope.',15:'Municipal body introduction supplies no election information.',
16:'Indian-city GDP list is outside Bangladesh scope.',17:'Deictic list introduction has no self-contained GDP explanation.',21:'Geography is unrelated to digital payments.',23:'Indian-state introduction is unrelated to tax/customs.',24:'University introduction is unrelated to entrepreneurship.',25:'College introduction is unrelated to entrepreneurship.',
28:'Research-institute introduction does not establish a specific agriculture subtopic.',29:'Award introduction does not establish crop cultivation or another listed agriculture branch.',30:'River location is not fisheries information.',31:'River location is not fisheries information.',32:'Quran chapter is unrelated to livestock.',33:'Temple is unrelated to livestock.',35:'Food-science definition does not establish traditional-food branch.',
36:'Undated market estimates require dated evidence and pharmaceutical-industry mapping.',37:'Health-science definition does not establish a listed general-health branch.',38:'Hospital-network introduction is not emergency-services information.',40:'Exoplanet is unrelated to maternal/child health.',41:'Birth definition alone does not establish a maternal-care practice.',42:'Film is unrelated to mental health.',43:'Film is unrelated to mental health.',
44:'Education-board function does not establish primary/secondary curriculum.',46:'Madrasa introduction does not establish a university branch.',47:'Indian regulator does not establish Bangladesh university coverage.',48:'Health education is unrelated to vocational training.',49:'Child development is unrelated to vocational training.',50:'Housing/support project does not establish scholarship criteria.',51:'Circle definition is unrelated to scholarships.',52:'Singapore jobs council is outside Bangladesh career scope.',53:'Biography does not explain government recruitment.',54:'Labour-organizer biography does not establish assigned labour-law branch.',55:'British Labour Party biography is unrelated to labour rights.',56:'Songwriter biography is unrelated to migration.',57:'Brunei passport is outside Bangladesh migration scope.',
60:'Literary award is not evidence for assigned classical-literature branch.',61:'Award founding date is not evidence for assigned classical-literature branch.',62:'General translation definition does not establish regional dialects or Bangla-English translation.',63:'Fragmented translator list is incomplete and includes a contentious characterization.',65:'Calendar introduction does not establish a festival.',66:'Netherlands religious demographics do not establish Islam in Bangladesh.',67:'Religions comparison does not establish Islam in Bangladesh.',68:'Nonprofit definition appears contradictory about distributing surplus; source review needed.',69:'Civil-servant biography is unrelated to society/community branch.',71:'Activist biography does not establish assigned women-rights branch.',72:'Train service belongs to rail transport, not tourist-destination branch.',73:'Indian reserve is outside Bangladesh tourist scope.',75:'Chinese-city transport is outside Bangladesh transport scope.',76:'Islamic-economics book is unrelated to land/housing.',78:'Actor named Vidyut is unrelated to electrical energy.',79:'Indian petroleum company is outside Bangladesh energy scope.',80:'Soft-drink definition is unrelated to water/sanitation.',81:'Plastics project does not establish assigned drinking-water branch.',83:'Pet definition does not establish forests/wildlife.',84:'Fish dish is unrelated to climate/disasters.',85:'Film title is unrelated to disaster information.',86:'Roblox child-safety debate does not establish assigned basic-computer-skills branch.',87:'Literacy awareness day does not teach basic computer skills.',88:'Privacy observance belongs to data privacy, not default online-fraud branch.',89:'Privacy definition belongs to data privacy, not default online-fraud branch.',91:'Turing AI paper belongs to AI, not software-industry branch.',92:'Cognitive-science definition does not establish default branch confidently.',93:'Science academy belongs to scientific research, not automatic basic-science branch.',94:'Cricket format is appropriate at topic level; complete format name must be retained.',95:'Indian cricket board is outside Bangladesh national-sports scope.',96:'Language martyr belongs to T02, not ancient Bengal.',97:'Liberation-war sculpture is not ancient Bengal.',98:'Liberation-war award is not ancient Bengal.',99:'1763 battle belongs to colonial Bengal, not ancient Bengal.'}
SEMANTIC_OK={0,1,19,23,40,59,62,82}
SEMANTIC_UNCERTAIN={50,66,67,68,94}
def main():
 old=load(OUT/'previous_checkpoint/qa_candidates.jsonl'); assert len(old)==100
 taxonomy=json.loads((ROOT/'taxonomy.json').read_text())['topics']
 audit=[]
 for i,r in enumerate(old):
  semantic='PASS' if i in SEMANTIC_OK else 'UNCERTAIN' if i in SEMANTIC_UNCERTAIN else 'FAIL'
  reason=('Complete question entity is identifiable; answer addresses it.' if semantic=='PASS' else 'Entity/scope or source meaning requires review.' if semantic=='UNCERTAIN' else 'Question uses a clipped entity, generic word, pronoun or incomplete fragment; answer describes a different or more specific subject.')
  mapping='FAIL' if i in ISSUES else ('PASS' if i==59 else 'UNCERTAIN')
  status='FAIL' if 'FAIL' in (semantic,mapping) else 'UNCERTAIN' if 'UNCERTAIN' in (semantic,mapping) else 'PASS'
  audit.append(dict(id=r['id'],source_index=i,question=r['messages'][0]['content'],answer=r['messages'][1]['content'],source_url=r['source_url'],original_topic_id=r['topic_id'],original_subtopic=r['subtopic'],semantic_status=semantic,semantic_reason=reason,mapping_status=mapping,mapping_reason=ISSUES.get(i,'Single vowel belongs to Bangla alphabet & script.' if i==59 else 'Previous unsubstantiated default mapping requires explicit record-level review.'),status=status,reviewer_type='automated',review_method='AI editorial assessment against retained evidence, not human fact verification'))
 jsonl('original_100_review.jsonl',audit)
 revised=[]
 for i,tid,branch,q,reason in REPAIRS:
  r=copy.deepcopy(old[i]); parent=r['id']; answer=r['messages'][1]['content']
  r.update(id='QA-PHASE1-'+hashlib.sha256((parent+q).encode()).hexdigest()[:12],parent_candidate_id=parent,topic_id=tid,subtopic=taxonomy[tid]['subtopics'][branch],subtopic_mapping_confidence='ai_reviewed',messages=[dict(role='user',content=q),dict(role='assistant',content=answer)],question_type='evidence_specific',generation_method='AI_editorial_rewrite_from_retained_evidence',modification_notice='AI rewrote question and reviewed taxonomy. Answer and source evidence retained verbatim.',quality_flags=['license_needs_review','not_human_verified'],review_status='ai_editorial_pass',verification_status='pending',reviewer_type='automated',license_status='needs_review',split='staging',excluded_from_training=True,review_findings=dict(semantic_status='PASS',mapping_status='PASS',reason=reason,review_method='AI editorial review; no keyword/punctuation semantic scoring'))
  r['content_hash']=hashlib.sha256(json.dumps(r['messages'],ensure_ascii=False,sort_keys=True).encode()).hexdigest()
  revised.append(r)
 assert len(revised)==20
 jsonl('qa_candidates.jsonl',revised)
 validate(revised,old,audit)
def validate(revised,old,audit):
 ev=load(ROOT/'evaluation/heldout.jsonl')
 splits=[r for f in (ROOT/'instructions').glob('*.jsonl') for r in load(f)]
 corpus=load(ROOT/'corpus/validated.jsonl')
 norm=lambda s:re.sub(r'\s+','',s).casefold()
 identity=lambda r:(r.get('source_id'),r.get('source_url'))
 taxonomy=json.loads((ROOT/'taxonomy.json').read_text())['topics']
 leakage=[]; duplicates=[]; memberships=Counter()
 for i,r in enumerate(revised):
  parent=next(x for x in old if x['id']==r['parent_candidate_id'])
  for k in ['source_url','revision_or_version','evidence_locator','evidence_text_or_permitted_reference']:
   assert r[k]==parent[k],(r['id'],k)
  assert r['subtopic'] in taxonomy[r['topic_id']]['subtopics']
  assert r['messages'][1]['content']==parent['messages'][1]['content']
  assert r['messages'][1]['content'] in r['evidence_text_or_permitted_reference']
  source=next(c for c in corpus if identity(c)==identity(r))
  assert r['evidence_text_or_permitted_reference'] in source['text']
  r['source_content_hash']=source['content_hash']
  for e in ev:
   if identity(r)==identity(e) or (r.get('split_group') and r['split_group']==e.get('split_group')) or source['content_hash']==e.get('content_hash') or norm(r['messages'][1]['content']) in norm(e.get('text','')):
    leakage.append(r['id']);break
  memberships.update({s['split'] for s in splits if identity(r)==identity(s) or r.get('split_group')==s.get('split_group')})
  for s in revised[:i]:
   if SequenceMatcher(None,norm(r['messages'][1]['content']),norm(s['messages'][1]['content'])).ratio()>=.85: duplicates.append([s['id'],r['id']])
 assert not leakage and not duplicates,(leakage,duplicates)
 before=json.loads((OUT/'preserved_release_hashes.json').read_text())
 changed=[p for p,h in before.items() if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=h]
 assert not changed,changed
 checks=dict(total_candidates=len(revised),eval_overlap_ids=leakage,near_duplicate_pairs=duplicates,overlap_method='source URL + split_group + original source hash + normalized answer against evaluation text; within-sample answer similarity >= 0.85',existing_source_split_memberships=dict(memberships),preserved_release_files=len(before),changed_release_files=changed,all_candidates_excluded_from_training=all(r['excluded_from_training'] for r in revised))
 dump('duplicate_check.json',checks);jsonl('qa_candidates_clean.jsonl',revised);jsonl('qa_candidates.jsonl',revised)
 counts=dict(Counter(r['status'] for r in audit))
 findings=dict(generated_at=datetime.now(timezone.utc).isoformat(),phase=1,status='complete_at_staged_review_checkpoint',original_candidates_reviewed=len(audit),original_review_results=counts,revised_candidates=len(revised),revised_topics=len({r['topic_id'] for r in revised}),reviewer_type='automated',license_status='needs_review',human_fact_verification=False,checks=checks)
 dump('review_findings.json',findings)
 lines=['# Phase 1 — Revised QA sample','','20 AI-edited examples. Automated editorial review, not human/expert factual verification. Evidence and answers are verbatim. Licenses need review. Every example is excluded from training.','']
 for i,r in enumerate(revised,1):
  lines += [f'## {i}. {r["id"]}','',f'- Topic: {r["topic_id"]} / {r["subtopic"]}',f'- Question: {r["messages"][0]["content"]}',f'- Answer: {r["messages"][1]["content"]}',f'- Evidence: {r["evidence_text_or_permitted_reference"]}',f'- Source: {r["source_url"]}',f'- Revision: {r["revision_or_version"]}',f'- Assessment: {r["review_findings"]["reason"]}','- Semantic/mapping: AI editorial PASS; factual verification pending.','']
 (ROOT/'QA_REBUILD_SAMPLE.md').write_text('\n'.join(lines))
 (OUT/'FINDINGS_REPORT.md').write_text(f'''# Phase 1 — QA quality review complete

All {len(audit)} original candidates reviewed: {json.dumps(counts)}.
The former 100 PASS claim is withdrawn. Full questions, answers, source URLs,
record-level decisions and reasons: original_100_review.jsonl.

Created {len(revised)} revised examples across {findings['revised_topics']} topics.
See QA_REBUILD_SAMPLE.md. Full entities retained; questions ask specific facts
stated in evidence. Explicit per-record taxonomy assignments replace the default
first-subtopic fallback. Unreviewed records cannot auto-pass.

Checks: zero evaluation-source/group/hash overlap; zero within-sample near
 duplicates at 0.85 answer similarity; answers and evidence match original corpus;
valid taxonomy branches; {len(before)} release files unchanged.
Existing source split memberships: {dict(memberships)}. All examples remain staging
only and excluded from training; inherit source-document splits in any later build.

AI editorial/automated review is not human/expert factual verification. Matching
words or punctuation never determines semantic PASS. No external fact or license
verification was performed. All licenses remain needs_review; generic CC URLs are
unverified metadata. Old checkpoint retained in previous_checkpoint/.

Phase 1 is complete at the bounded sample checkpoint. No full rebuild or training.
Phase 2 remains: verify licenses, clean/expand source data, address topic coverage,
and rebuild the full dataset with source-document split protection.
''')
 print(json.dumps(findings,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
