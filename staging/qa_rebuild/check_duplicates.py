#!/usr/bin/env python3
"""Check source-level leakage, evidence retention and release integrity."""
from phase1_review import OUT, load, validate
if __name__ == '__main__':
    validate(load(OUT/'qa_candidates.jsonl'),
             load(OUT/'previous_checkpoint/qa_candidates.jsonl'),
             load(OUT/'original_100_review.jsonl'))
