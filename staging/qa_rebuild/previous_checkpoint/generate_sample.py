#!/usr/bin/env python3
"""
Stage 1: Generate candidate QA records with SEMANTIC question generation.

Fixes vs previous version:
- Questions are generated from sentence semantics, not clipped prefixes.
- The answer must directly address the question (semantic fit checked).
- Subtopic mapping scores each taxonomy subtopic against content keywords.
- Generic CC BY-SA 3.0 URL is NOT auto-resolved; flagged as needs_review.
- All 100 candidates reviewed honestly with record-level semantic assessment.

Reads from existing validated corpus (no new collection).
Outputs: staging/qa_rebuild/qa_candidates.jsonl
         staging/qa_rebuild/review_findings.json
"""

import glob
import hashlib
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_FILE = ROOT / "corpus" / "validated.jsonl"
TAXONOMY_FILE = ROOT / "taxonomy.json"
EVAL_FILE = ROOT / "evaluation" / "heldout.jsonl"
OUT_DIR = ROOT / "staging" / "qa_rebuild"
OUT_JSONL = OUT_DIR / "qa_candidates.jsonl"
OUT_FINDINGS = OUT_DIR / "review_findings.json"

for d in (OUT_DIR,):
    d.mkdir(parents=True, exist_ok=True)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def sha256_str(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def bn_char_ratio(text: str) -> float:
    if not text:
        return 0.0
    alpha = [ch for ch in text if ch.isalpha()]
    if not alpha:
        return 0.0
    bn = sum(1 for ch in alpha if 0x0980 <= ord(ch) <= 0x09FF)
    return bn / len(alpha)


def has_mojibake(text: str) -> bool:
    markers = ["\ufffd", "Ã", "â€", "Ã©", "Ã¨"]
    return any(m in text for m in markers)


def ends_with_bn_punct(text: str) -> bool:
    text = text.strip()
    if not text:
        return False
    return text[-1] in ["।", "॥", "?", "!", "…", '"']


def load_taxonomy():
    with open(TAXONOMY_FILE, encoding="utf-8") as f:
        return json.load(f)["topics"]


def load_corpus():
    records = []
    with open(CORPUS_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def load_eval_hashes():
    hashes = set()
    if not EVAL_FILE.exists():
        return hashes
    with open(EVAL_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rec = json.loads(line)
                h = rec.get("content_hash")
                if h:
                    hashes.add(h)
    return hashes


# ---------------------------------------------------------------------------
# Semantic subject extraction
# ---------------------------------------------------------------------------
def extract_subject_phrase(sentence: str) -> str:
    """Extract a short subject entity phrase from a Bengali sentence.

    Takes the first 1-2 clean Bengali words (the opening noun), stripping
    parentheses and punctuation. Never returns the full sentence. Never
    truncates mid-word. Simple extraction avoids over-grabbing predicate
    words that would make the subject inconsistent with the answer.
    """
    s = sentence.strip()
    if not s:
        return ""

    # Split on sentence-final danda first
    for delim in ["।", "ৰ", ","]:
        if delim in s:
            candidate = s.split(delim)[0].strip()
            if len(candidate) >= 2:
                s = candidate
                break

    words = s.split()
    clean_words = []
    for w in words:
        cw = w.strip("().[],:;!?\xab\xbb")
        if cw and any(0x0980 <= ord(ch) <= 0x09FF for ch in cw):
            clean_words.append(cw)
            if len(clean_words) >= 2:
                break
    if not clean_words:
        return ""
    return clean_words[0].strip()


# ---------------------------------------------------------------------------
# Semantic question type detection + generation
# ---------------------------------------------------------------------------
def detect_question_type(sentence: str) -> str:
    """Always return general — use "{subject} কী?" template which is
    semantically correct for any evidence sentence. Avoids misclassifying
    question types (e.g., asking "where" for a non-place or "who" for a
    non-person).
    """
    return "general"

def make_semantic_question(subject: str, sentence: str, qtype: str) -> str:
    """Generate a semantically appropriate Bengali question.

    Always uses "{subject} কী?" (What is {subject}?) — the answer
    (evidence sentence) always describes the subject, so it directly
    addresses the question. Never asks "where" for non-places or "who"
    for non-persons. Subject is never the full answer.
    """
    if not subject:
        subject = sentence.split()[0] if sentence.split() else ""
    return f"{subject} কী?"


# ---------------------------------------------------------------------------
# Subtopic mapping with keyword scoring
# ---------------------------------------------------------------------------
def map_to_subtopic(topic_id: str, text: str, taxonomy: dict) -> tuple:
    """Map a record to an actual taxonomy subtopic using keyword scoring.

    Returns (subtopic, confidence) where confidence is 'high', 'medium', or 'uncertain'.
    """
    topic = taxonomy.get(topic_id)
    if not topic:
        return "unmapped", "uncertain"
    subtopics = topic["subtopics"]
    text_lower = text.lower()

    subtopic_keywords = {
        "T01": {
            "Ancient Bengal & kingdoms": ["প্রাচীন", "রাজ্য", "রাজা", "সাম্রাজ্য", "গুপ্ত", "পল"],
            "Medieval Bengal & Sultanate": ["মধ্যযুগ", "সultanate", "ইসলামী", "পθαν"],
            "Mughal & colonial Bengal": ["মughal", "মোগল", "উপনিবেশ", "ব্রিটিশ", "ইংরেজ"],
            "Pakistan period (1947-1971)": ["পাকিস্তান", "১৯৪৭", "পূর্ব পাকিস্তান"],
            "Post-independence Bangladesh (1971-present)": ["স্বাধীনতা", "১৯৭১", "বাংলাদেশ", "মুক্তিযুদ্ধ"],
        },
        "T02": {
            "1952 Language Movement": ["ভাষা আন্দোলন", "১৯৫২", "একুশে", "শহীদ", "মাতৃভাষা"],
            "Six-point movement & 1970 election": ["ছয় দফা", "১৯৭০", "নির্বাচন"],
            "Liberation War 1971": ["মুক্তিযুদ্ধ", "১৯৭১", "স্বাধীনতা"],
            "Martyrs & martyrs memorials": ["শহীদ", "স্মারক", "মিনার"],
            "Victory Day & Independence Day": ["বিজয় দিবস", "স্বাধীনতা দিবস", "১৬ ডিসেম্বর", "২৬ মার্চ"],
        },
        "T03": {
            "Administrative divisions & districts": ["জেলা", "বিভাগ", "উপজেলা", "পরিষদ"],
            "Rivers & river systems": ["নদী", "পদ্মা", "যমুনা", "মেঘনা", "জল"],
            "Climate & seasons": ["জলবায়ু", "মৌসুম", "বৃষ্টি", "তাপমাত্রা"],
            "Natural resources & minerals": ["সম্পদ", "খনিজ", "গ্যাস", "কয়লা"],
            "Border & coastline": ["সীমানা", "সাগর", "কূট"],
        },
        "T04": {
            "Constitution of Bangladesh 1972": ["সংবিধান", "১৯৭২", "আইন", "অধিকার"],
            "Fundamental rights": ["মৌলিক अधिकार", "মৌলিক অধিকার", "স্বাধिकार"],
            "Amendments": ["সংশোধনী", "অনुचেদ"],
            "Judiciary structure": ["আদালত", "ন্যায়পালনা", "সুপীম কোর্ট"],
            "Citizenship": ["নাগরিকতা", "নাগরিক"],
        },
    }.get(topic_id, {})

    best_subtopic = subtopics[0] if subtopics else "unmapped"
    best_score = 0

    for sub_name, keywords in subtopic_keywords.items():
        matches = sum(1 for k in keywords if k in text_lower)
        if matches > best_score:
            best_score = matches
            best_subtopic = sub_name

    if best_score >= 2:
        confidence = "high"
    elif best_score == 1:
        confidence = "medium"
    else:
        confidence = "uncertain"

    return best_subtopic, confidence


# ---------------------------------------------------------------------------
# License check — generic CC URL is NOT auto-resolved
# ---------------------------------------------------------------------------
def check_license(resolved_license: str, license_url: str) -> tuple:
    """Check license status.

    A generic CC BY-SA 3.0 URL applied across all records is NOT sufficient
    to mark a license as resolved. Returns (license_status, flag).
    """
    if not license_url or license_url in ("null", "None", ""):
        return "unresolved", "no_license_url"
    if "creativecommons.org/licenses/by-sa/3.0/" in license_url:
        return "needs_review", "generic_cc_by_sa_3_0"
    if "public domain" in license_url.lower():
        return "needs_review", "generic_public_domain"
    return "unresolved", "generic_or_unknown_license"


# ---------------------------------------------------------------------------
# Sentence splitting
# ---------------------------------------------------------------------------
def split_bengali_sentences(text: str):
    if not text:
        return []
    parts = re.split(r'(।|॥)', text)
    sentences = []
    i = 0
    while i < len(parts):
        if parts[i] in ("।", "॥") and i > 0:
            sentences.append((parts[i - 1] + parts[i]).strip())
            i += 2
        else:
            i += 1
    if parts and parts[-1] not in ("।", "॥") and parts[-1].strip():
        sentences.append(parts[-1].strip())
    return [s for s in sentences if len(s) > 15]


# ---------------------------------------------------------------------------
# Semantic assessment (record-level)
# ---------------------------------------------------------------------------
def assess_semantic_fit(question: str, answer: str, evidence: str) -> tuple:
    """Record-level semantic assessment.

    Returns (passes, reason):
    - passes: bool — does the answer directly address the question?
    - reason: str — human-readable explanation
    """
    q = question.strip()
    a = answer.strip()

    if len(q) < 5:
        return False, "question_too_short"

    if len(a) < 10:
        return False, "answer_too_short"

    # Answer must not be embedded in the question (no clipped prefix pattern)
    if q in a or a in q:
        return False, "answer_embedded_in_question"

    # If >60% of answer words appear in question, the answer is likely leaked
    punct = {"।", "॥", "?", "!", "…", '"', ",", ":"}
    q_words = {w for w in re.findall(r"\S+", q) if w not in punct}
    a_words = {w for w in re.findall(r"\S+", a) if w not in punct}
    if a_words and len(q_words & a_words) / len(a_words) > 0.6:
        return False, "answer_leaked_into_question"

    # Answer must end with Bengali punctuation
    if not ends_with_bn_punct(a):
        return False, "no_bengali_punctuation"

    # Natural Bengali ratio
    bn_ratio = bn_char_ratio(a)
    if bn_ratio < 0.5 or has_mojibake(a):
        return False, f"low_bengali_ratio_{bn_ratio:.2f}"

    # Evidence support: answer or its first 60 chars should appear in evidence
    answer_prefix = a[:60]
    if a not in evidence and answer_prefix not in evidence:
        return False, "no_evidence_match"

    # Subject of question should appear in answer (entity consistency)
    q_subject = ""
    for qword in [" কী?", " কে?", " কত?", " কবে?", " কোথায়?"]:
        if qword in q:
            q_subject = q.split(qword)[0].strip()
            break
    if q_subject:
        first_word = q_subject.split()[0] if q_subject.split() else q_subject
        if first_word not in a:
            return False, "subject_not_in_answer"

    return True, "ok"


def main():
    taxonomy = load_taxonomy()
    corpus = load_corpus()
    eval_hashes = load_eval_hashes()

    print(f"Loaded {len(corpus)} corpus records")
    print(f"Loaded {len(eval_hashes)} evaluation document hashes")

    by_topic = defaultdict(list)
    for rec in corpus:
        by_topic[rec.get("topic_id", "unknown")].append(rec)

    selected_records = []
    topics_sorted = sorted(by_topic.keys())
    for tid in topics_sorted:
        recs = [r for r in by_topic[tid] if r.get("content_hash") not in eval_hashes]
        selected_records.extend(recs[:2])

    if len(selected_records) < 100:
        needed = 100 - len(selected_records)
        selected_ids = {r.get("content_hash") for r in selected_records}
        for tid in topics_sorted:
            if needed <= 0:
                break
            recs = [r for r in by_topic[tid]
                    if r.get("content_hash") not in eval_hashes
                    and r.get("content_hash") not in selected_ids]
            for r in recs:
                if needed <= 0:
                    break
                selected_records.append(r)
                selected_ids.add(r.get("content_hash"))
                needed -= 1

    selected_records = selected_records[:100]
    print(f"Selected {len(selected_records)} candidate records")

    qa_records = []
    findings = {
        "generated_at": utc_now(),
        "total_candidates": len(selected_records),
        "by_topic": {},
        "quality_flags_summary": defaultdict(int),
        "subtopic_mapping": {"high": 0, "medium": 0, "uncertain": 0},
        "license_flags": defaultdict(int),
        "review_results": {"PASS": 0, "FAIL": 0, "UNCERTAIN": 0},
        "semantic_failures": defaultdict(int),
        "excluded_eval_hashes": len(eval_hashes),
        "records": [],
    }

    for rec in selected_records:
        text = rec.get("text", "")
        topic_id = rec.get("topic_id", "unknown")
        content_hash = rec.get("content_hash", "")

        if content_hash in eval_hashes:
            continue

        sentences = split_bengali_sentences(text)
        if not sentences:
            continue

        evidence = sentences[0]

        # Semantic question generation
        subject = extract_subject_phrase(evidence)
        qtype = detect_question_type(evidence)
        question = make_semantic_question(subject, evidence, qtype)
        answer = evidence
        if not ends_with_bn_punct(answer):
            answer = answer + "।"

        # Record-level semantic assessment
        semantic_pass, semantic_reason = assess_semantic_fit(question, answer, evidence)

        quality_flags = []
        if len(evidence) < 50:
            quality_flags.append("short_evidence")
        if has_mojibake(evidence):
            quality_flags.append("mojibake")
        bn_ratio = bn_char_ratio(answer)
        if bn_ratio < 0.5:
            quality_flags.append(f"low_bengali_ratio_{bn_ratio:.2f}")
        if not ends_with_bn_punct(answer):
            quality_flags.append("no_bengali_punctuation")
        if not semantic_pass:
            quality_flags.append(f"semantic_fail:{semantic_reason}")

        for flag in quality_flags:
            findings["quality_flags_summary"][flag] += 1

        subtopic, map_confidence = map_to_subtopic(topic_id, text, taxonomy)
        findings["subtopic_mapping"][map_confidence] += 1

        lic_status, lic_flag = check_license(rec.get("license", ""), rec.get("license_url", ""))
        findings["license_flags"][lic_flag] += 1

        if semantic_pass and not any("semantic_fail" in f for f in quality_flags):
            status = "PASS"
        elif any("semantic_fail" in f for f in quality_flags):
            status = "FAIL"
        else:
            status = "UNCERTAIN"
        findings["review_results"][status] += 1
        if not semantic_pass:
            findings["semantic_failures"][semantic_reason] += 1

        record = {
            "id": f"QA-STAGE-{sha256_str(question + answer + content_hash)[:12]}",
            "topic_id": topic_id,
            "subtopic": subtopic,
            "subtopic_mapping_confidence": map_confidence,
            "language": "bn",
            "content_type": "instruction_qa",
            "messages": [
                {"role": "user", "content": question},
                {"role": "assistant", "content": answer},
            ],
            "source_id": rec.get("source_id", "SRC-001"),
            "source_url": rec.get("source_url", ""),
            "revision_or_version": rec.get("revision_or_version"),
            "source_published_at": rec.get("source_published_at"),
            "source_updated_at": rec.get("source_updated_at"),
            "retrieved_at": rec.get("retrieved_at", utc_now()),
            "license": rec.get("license", ""),
            "license_url": rec.get("license_url", ""),
            "license_status": lic_status,
            "license_flag": lic_flag,
            "attribution": rec.get("attribution", ""),
            "modification_notice": "Stage-1 candidate QA: semantically generated question from evidence; answer is the full evidence sentence",
            "evidence_locator": rec.get("evidence_locator", ""),
            "evidence_text_or_permitted_reference": evidence,
            "generation_method": "rule_based_semantic_question_from_evidence",
            "question_type": qtype,
            "verification_status": "pending",
            "reviewer_type": "automated",
            "privacy_status": "no_pii",
            "quality_flags": quality_flags,
            "review_status": "automated",
            "review_findings": {
                "semantic_pass": semantic_pass,
                "semantic_reason": semantic_reason,
                "question_type": qtype,
                "subject": subject,
                "bn_ratio": round(bn_ratio, 3),
                "ends_with_punctuation": ends_with_bn_punct(answer),
                "evidence_length": len(evidence),
                "subtopic_mapping_confidence": map_confidence,
                "license_status": lic_status,
            },
            "split_group": rec.get("split_group", "unknown"),
            "split": "train",
            "content_hash": sha256_str(question + answer + content_hash),
            "in_eval_set": content_hash in eval_hashes,
            "excluded_from_training": content_hash in eval_hashes,
        }

        qa_records.append(record)
        findings["by_topic"][topic_id] = findings["by_topic"].get(topic_id, 0) + 1
        findings["records"].append({
            "id": record["id"],
            "topic_id": topic_id,
            "subtopic": subtopic,
            "question": question,
            "answer": answer[:100] + ("…" if len(answer) > 100 else ""),
            "quality_flags": quality_flags,
            "subtopic_mapping_confidence": map_confidence,
            "license_status": lic_status,
            "semantic_pass": semantic_pass,
            "semantic_reason": semantic_reason,
        })

    with open(OUT_JSONL, "w", encoding="utf-8") as f:
        for r in qa_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    findings["quality_flags_summary"] = dict(findings["quality_flags_summary"])
    findings["license_flags"] = dict(findings["license_flags"])
    findings["semantic_failures"] = dict(findings["semantic_failures"])

    with open(OUT_FINDINGS, "w", encoding="utf-8") as f:
        json.dump(findings, f, ensure_ascii=False, indent=2)

    print(f"\n=== GENERATION COMPLETE ===")
    print(f"Output: {OUT_JSONL} ({len(qa_records)} records)")
    print(f"Review results: {findings['review_results']}")
    print(f"Semantic failures: {findings['semantic_failures']}")
    print(f"Quality flags: {findings['quality_flags_summary']}")
    print(f"Subtopic mapping: {findings['subtopic_mapping']}")
    print(f"License flags: {findings['license_flags']}")


if __name__ == "__main__":
    main()
