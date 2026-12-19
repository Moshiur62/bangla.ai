# Bounded review: job05 / opencode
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
{"job_id":"job05","reviewer_agent":"opencode","records":[{"document_id":"actual input ID","relevance_status":"PASS|FAIL|UNCERTAIN","proposed_topic_id":null,"proposed_subtopic":null,"mapping_rationale":"specific reason","evidence_text":"verbatim excerpt or empty when no usable evidence","issues":[],"optional_question":null,"optional_answer":null}],"missing_topics":[],"summary":"short honest summary"}
missing_topics must list exactly the topic IDs with no documents in input.json.
Complete 100% of provided IDs, once each. Do not call this a full dataset rebuild.

Additional coordinator rules:
- Every optional question and answer must be Bengali; evidence/answer remain verbatim.
- Do not reject universally useful banking, language or science concepts only because
  they lack the word Bangladesh. Judge usefulness and actual taxonomy fit.
- Historical Bengal may include places in present-day India: e.g. Plassey/Palashi
  colonial history must be considered under Mughal & colonial Bengal, not rejected
  solely because the town is now in India. Read the entire provided excerpt.
- Avoid unsupported martyr ordinals, political assertions and undated current claims;
  when stronger source review is needed, omit QA and explain the issue.
- Never claim coordinator validation has passed; only the coordinator runs it.
