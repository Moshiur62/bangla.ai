# First-wave AI editorial quality gate

All 40 source excerpts and all 15 proposed QA pairs were reviewed independently
against the provided texts. This is evidence compatibility/editorial review, not
human/expert factual verification or a license finding.

Source decisions: {'ACCEPT': 26, 'REJECT': 9, 'UNCERTAIN': 5}.
QA decisions: {'REJECT': 3, 'NOT_PROPOSED': 25, 'ACCEPT': 12}.

Per-job decisions: [('job01', {'ACCEPT': 7, 'REJECT': 2, 'UNCERTAIN': 1}, {'REJECT': 2, 'NOT_PROPOSED': 4, 'ACCEPT': 4}), ('job02', {'ACCEPT': 6, 'REJECT': 4}, {'NOT_PROPOSED': 6, 'ACCEPT': 4}), ('job03', {'ACCEPT': 6, 'REJECT': 1, 'UNCERTAIN': 3}, {'NOT_PROPOSED': 10}), ('job04', {'REJECT': 2, 'ACCEPT': 7, 'UNCERTAIN': 1}, {'NOT_PROPOSED': 5, 'ACCEPT': 4, 'REJECT': 1})].

Four sources were recovered by actual-content remapping: website registration to
Digital Literacy / Internet use; Purnendu Patri to Bengali Literature / Poets &
writers; agricultural research institute to Science / Scientific research; food
science to Science / Basic science. No response/input/release was changed.

Three proposed QAs are rejected pending repair: Plassey answer has unresolved
এই গ্রাম reference; Faridpur Union question lacks district disambiguation; health
science answer is unnatural Bengali despite exact evidence matching. Original
proposals are retained; no replacement QA was invented by this gate.

Other source acceptance does not verify every statement in the document. Martyr
ordinals, political/current institutional claims, river counts, market figures,
medical/legal assertions and ranking claims stay pending or have no QA proposed.
Five taxonomy/content cases remain uncertain rather than forced into a default
branch. Every record is still excluded from training and needs source-license
and factual release work. Only coordinator.py may integrate these decisions.
