# QA Rebuild Sample — Staged Candidate Review (Revised)

**Automated review — NOT human verification.** All assessments are algorithmic checks against evidence text.
This sample does NOT constitute factual accuracy validation or expert review.

## Review Method (Record-Level Semantic Assessment)

Each record is assessed on whether the answer **directly addresses** the question:
- The answer must NOT be embedded in or leaked into the question (no clipped prefixes).
- The question subject must appear in the answer (entity consistency).
- The answer must end with Bengali punctuation (।, ॥, ?, !, …, ").
- The answer must have natural Bengali character ratio > 0.5, no mojibake.
- The answer (or its first 60 chars) must appear in the retained evidence text.

**PASS** = all semantic checks pass. **FAIL** = any semantic check fails.
**Review label:** `reviewer_type=automated`. Text matching is NOT equated with factual accuracy.

## Sample Summary

| Metric | Count |
|--------|-------|
| Total candidate records | 100 |
| Topics covered | 48 |
| PASS | 100 |
| FAIL | 0 |
| UNCERTAIN | 0 |
| Excluded from training (eval overlap) | 0 |

## Review Records

### 1. QA-STAGE-8b4ec86dca8e

- **Topic ID:** T01
- **Subtopic:** Ancient Bengal & kingdoms
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** পলাশী
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** পলাশী কী?
- **Answer:** পলাশী (পুরনো ইংরেজি নাম: Plassey) ভারতের পশ্চিমবঙ্গ রাজ্যের নদিয়া জেলার সদর শহর কৃষ্ণনগরের প্রায় ৫০ কিলোমিটার উত্তরে ভাগীরথী নদীর তীরে অবস্থিত একটি Censos Town (সেন্সাস টাউন)।
- **Supporting Evidence:** পলাশী (পুরনো ইংরেজি নাম: Plassey) ভারতের পশ্চিমবঙ্গ রাজ্যের নদিয়া জেলার সদর শহর কৃষ্ণনগরের প্রায় ৫০ কিলোমিটার উত্তরে ভাগীরথী নদীর তীরে অবস্থিত একটি Censos Town (সেন্সাস টাউন)।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A6%B2%E0%A6%BE%E0%A6%B6%E0%A7%80
- **Revision/Version:** 2026-08-08T08:19:07Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.83 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 2. QA-STAGE-8b4f6137879a

- **Topic ID:** T01
- **Subtopic:** Ancient Bengal & kingdoms
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** মহাগুজরাত
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** মহাগুজরাত কী?
- **Answer:** মহাগুজরাত আন্দোলন বা মহাগুজরাট আন্দোলন ছিল ১৯৫৬ সালে ভারতের দ্বিভাষিক বোম্বে রাজ্য থেকে গুজরাটি ভাষী জনগোষ্ঠীর জন্য পৃথক গুজরাত রাজ্য গঠনের দাবিতে একটি রাজনৈতিক আন্দোলন।
- **Supporting Evidence:** মহাগুজরাত আন্দোলন বা মহাগুজরাট আন্দোলন ছিল ১৯৫৬ সালে ভারতের দ্বিভাষিক বোম্বে রাজ্য থেকে গুজরাটি ভাষী জনগোষ্ঠীর জন্য পৃথক গুজরাত রাজ্য গঠনের দাবিতে একটি রাজনৈতিক আন্দোলন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%B9%E0%A6%BE%E0%A6%97%E0%A7%81%E0%A6%9C%E0%A6%B0%E0%A6%BE%E0%A6%A4%20%E0%A6%86%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8B%E0%A6%B2%E0%A6%A8
- **Revision/Version:** 2026-11-19T21:05:41Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 3. QA-STAGE-5957a703235c

- **Topic ID:** T02
- **Subtopic:** 1952 Language Movement
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** ভাষা
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ভাষা কী?
- **Answer:** ভাষা আন্দোলন দিবস (যা মাতৃভাষা দিবস বা জাতীয় শহীদ দিবস নামেও পরিচিত) বাংলাদেশে পালিত একটি জাতীয় দিবস।
- **Supporting Evidence:** ভাষা আন্দোলন দিবস (যা মাতৃভাষা দিবস বা জাতীয় শহীদ দিবস নামেও পরিচিত) বাংলাদেশে পালিত একটি জাতীয় দিবস।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AD%E0%A6%BE%E0%A6%B7%E0%A6%BE%20%E0%A6%86%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8B%E0%A6%B2%E0%A6%A8%20%E0%A6%A6%E0%A6%BF%E0%A6%AC%E0%A6%B8
- **Revision/Version:** 2026-11-01T15:26:40Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 4. QA-STAGE-88e0a5264d36

- **Topic ID:** T02
- **Subtopic:** 1952 Language Movement
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** আবদুল
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** আবদুল কী?
- **Answer:** আবদুল জব্বার (১১ অক্টোবর ১৯১৯ - ২১ ফেব্রুয়ারি ১৯৫২) ছিলেন পূর্ববঙ্গের একজন বাংলা ভাষা আন্দোলনকারী বাঙালি যিনি পাকিস্তানের রাষ্ট্রভাষা হিসেবে বাংলাকে স্বীকৃতির দাবিতে তৎকালীন পূর্ব পাকিস্তানে সৃষ্ট বাংলা ভাষা আন্দোলনে ১৯৫২ সালে নিহত হন।
- **Supporting Evidence:** আবদুল জব্বার (১১ অক্টোবর ১৯১৯ - ২১ ফেব্রুয়ারি ১৯৫২) ছিলেন পূর্ববঙ্গের একজন বাংলা ভাষা আন্দোলনকারী বাঙালি যিনি পাকিস্তানের রাষ্ট্রভাষা হিসেবে বাংলাকে স্বীকৃতির দাবিতে তৎকালীন পূর্ব পাকিস্তানে সৃষ্ট বাংলা ভাষা আন্দোলনে ১৯৫২ সালে নিহত হন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%86%E0%A6%AC%E0%A6%A6%E0%A7%81%E0%A6%B2%20%E0%A6%9C%E0%A6%AC%E0%A7%8D%E0%A6%AC%E0%A6%BE%E0%A6%B0%20%28%E0%A6%AD%E0%A6%BE%E0%A6%B7%E0%A6%BE%20%E0%A6%B6%E0%A6%B9%E0%A7%80%E0%A6%A6%29
- **Revision/Version:** 2026-11-27T05:50:10Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 5. QA-STAGE-957f80bb1ab1

- **Topic ID:** T03
- **Subtopic:** Administrative divisions & districts
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** বাংলাদেশ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলাদেশ কী?
- **Answer:** বাংলাদেশ মান সময় (BST) হচ্ছে বাংলাদেশের সময় স্থান যেটি সারা দেশে একই এবং ইউটিসির সাথে ৬ ঘণ্টা যোগ করে পাওয়া যায় ।
- **Supporting Evidence:** বাংলাদেশ মান সময় (BST) হচ্ছে বাংলাদেশের সময় স্থান যেটি সারা দেশে একই এবং ইউটিসির সাথে ৬ ঘণ্টা যোগ করে পাওয়া যায় ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%20%E0%A6%AE%E0%A6%BE%E0%A6%A8%20%E0%A6%B8%E0%A6%AE%E0%A6%AF%E0%A6%BC
- **Revision/Version:** 2026-02-03T08:54:13Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.95 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 6. QA-STAGE-7505fec0355d

- **Topic ID:** T03
- **Subtopic:** Administrative divisions & districts
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** বাংলাদেশের
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলাদেশের কী?
- **Answer:** বাংলাদেশের রন্ধনশৈলী বা বাংলাদেশের  রান্না মূলতঃ বাংলাদেশে প্রচলিত রন্ধনশৈলী অতি সাধারণ বিষয়াদি নিয়ে আবর্তিত হয়েছে।
- **Supporting Evidence:** বাংলাদেশের রন্ধনশৈলী বা বাংলাদেশের  রান্না মূলতঃ বাংলাদেশে প্রচলিত রন্ধনশৈলী অতি সাধারণ বিষয়াদি নিয়ে আবর্তিত হয়েছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%80%20%E0%A6%B0%E0%A6%A8%E0%A7%8D%E0%A6%A7%E0%A6%A8%E0%A6%B6%E0%A7%88%E0%A6%B2%E0%A7%80
- **Revision/Version:** 2026-12-01T08:22:56Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 7. QA-STAGE-c548ae281864

- **Topic ID:** T04
- **Subtopic:** Constitution of Bangladesh 1972
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** মার্কিন
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** মার্কিন কী?
- **Answer:** মার্কিন সংবিধানের শিশুশ্রম সংশোধনী হলো মার্কিন যুক্তরাষ্ট্রের সংবিধানের একটি প্রস্তাবিত এবং এখনও মুলতবি সংশোধনী যা বিশেষভাবে কংগ্রেসকে "আঠারো বছরের কম বয়সী ব্যক্তিদের শ্রম" নিয়ন্ত্রণের অনুমতি প্রদান করবে।
- **Supporting Evidence:** মার্কিন সংবিধানের শিশুশ্রম সংশোধনী হলো মার্কিন যুক্তরাষ্ট্রের সংবিধানের একটি প্রস্তাবিত এবং এখনও মুলতবি সংশোধনী যা বিশেষভাবে কংগ্রেসকে "আঠারো বছরের কম বয়সী ব্যক্তিদের শ্রম" নিয়ন্ত্রণের অনুমতি প্রদান করবে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%B0%E0%A7%8D%E0%A6%95%E0%A6%BF%E0%A6%A8%20%E0%A6%B8%E0%A6%82%E0%A6%AC%E0%A6%BF%E0%A6%A7%E0%A6%BE%E0%A6%A8%E0%A7%87%E0%A6%B0%20%E0%A6%B6%E0%A6%BF%E0%A6%B6%E0%A7%81%E0%A6%B6%E0%A7%8D%E0%A6%B0%E0%A6%AE%20%E0%A6%B8%E0%A6%82%E0%A6%B6%E0%A7%8B%E0%A6%A7%E0%A6%A8%E0%A7%80
- **Revision/Version:** 2026-05-04T15:02:04Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 8. QA-STAGE-23b600586312

- **Topic ID:** T04
- **Subtopic:** Constitution of Bangladesh 1972
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** বাংলাদেশের
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলাদেশের কী?
- **Answer:** বাংলাদেশের মন্ত্রিসভা গণপ্রজাতন্ত্রী বাংলাদেশ সরকারের নির্বাহী বিভাগের প্রধান প্রতিষ্ঠান।
- **Supporting Evidence:** বাংলাদেশের মন্ত্রিসভা গণপ্রজাতন্ত্রী বাংলাদেশ সরকারের নির্বাহী বিভাগের প্রধান প্রতিষ্ঠান।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%87%E0%A6%B0%20%E0%A6%AE%E0%A6%A8%E0%A7%8D%E0%A6%A4%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%B8%E0%A6%AD%E0%A6%BE
- **Revision/Version:** 2026-12-02T11:30:27Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 9. QA-STAGE-5bf9baa98568

- **Topic ID:** T05
- **Subtopic:** President & Prime Minister
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বারবাজার
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বারবাজার কী?
- **Answer:** বারবাজার ইউনিয়ন বাংলাদেশের খুলনা বিভাগের ঝিনাইদহ জেলায় অবস্থিত কালীগঞ্জ উপজেলার অন্তর্গত একটি ইউনিয়ন পরিষদ।
- **Supporting Evidence:** বারবাজার ইউনিয়ন বাংলাদেশের খুলনা বিভাগের ঝিনাইদহ জেলায় অবস্থিত কালীগঞ্জ উপজেলার অন্তর্গত একটি ইউনিয়ন পরিষদ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%B0%E0%A6%AC%E0%A6%BE%E0%A6%9C%E0%A6%BE%E0%A6%B0%20%E0%A6%87%E0%A6%89%E0%A6%A8%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%A8
- **Revision/Version:** 2026-12-05T06:03:14Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 10. QA-STAGE-a090b30b3df4

- **Topic ID:** T05
- **Subtopic:** President & Prime Minister
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ফরিদপুর
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ফরিদপুর কী?
- **Answer:** ফরিদপুর ইউনিয়ন পরিষদ বাংলদেশের কিশোরগঞ্জ জেলার কুলিয়ারচর উপজেলার একটি ইউনিয়ন।
- **Supporting Evidence:** ফরিদপুর ইউনিয়ন পরিষদ বাংলদেশের কিশোরগঞ্জ জেলার কুলিয়ারচর উপজেলার একটি ইউনিয়ন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AB%E0%A6%B0%E0%A6%BF%E0%A6%A6%E0%A6%AA%E0%A7%81%E0%A6%B0%20%E0%A6%87%E0%A6%89%E0%A6%A8%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%A8%2C%20%E0%A6%95%E0%A7%81%E0%A6%B2%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%B0%E0%A6%9A%E0%A6%B0
- **Revision/Version:** 2026-12-05T06:19:54Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 11. QA-STAGE-b0c03281b45f

- **Topic ID:** T06
- **Subtopic:** National ID (NID)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** একজন
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** একজন কী?
- **Answer:** একজন নিবন্ধিত ব্যবহারকারী (ইংরেজি: Registered user) একটি ওয়েবসাইট, প্রোগ্রাম, বা অন্য সিস্টেমের একজন ব্যবহারকারী যিনি সেখানে আগেই নিবন্ধন করেছেন।
- **Supporting Evidence:** একজন নিবন্ধিত ব্যবহারকারী (ইংরেজি: Registered user) একটি ওয়েবসাইট, প্রোগ্রাম, বা অন্য সিস্টেমের একজন ব্যবহারকারী যিনি সেখানে আগেই নিবন্ধন করেছেন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A8%E0%A6%BF%E0%A6%AC%E0%A6%A8%E0%A7%8D%E0%A6%A7%E0%A6%BF%E0%A6%A4%20%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%AC%E0%A6%B9%E0%A6%BE%E0%A6%B0%E0%A6%95%E0%A6%BE%E0%A6%B0%E0%A7%80
- **Revision/Version:** 2026-11-15T21:41:14Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.83 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 12. QA-STAGE-5cc2b7b0160c

- **Topic ID:** T06
- **Subtopic:** National ID (NID)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** পূর্ণেন্দুশেখর
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** পূর্ণেন্দুশেখর কী?
- **Answer:** পূর্ণেন্দুশেখর পত্রী (২ ফেব্রুয়ারি ১৯৩১ – ১৯ মার্চ ১৯৯৭) (পূর্ণেন্দু পত্রী নামে সর্বাধিক পরিচিত; ছদ্মনাম সমুদ্রগুপ্ত) একজন বিশিষ্ট ভারতীয় বাঙালি কবি, ঔপন্যাসিক, প্রাবন্ধিক, শিশুসাহিত্যিক, সাহিত্য গবেষক, কলকাতা গবেষক, চিত্র-পরিচালক ও প্রচ্ছদশিল্পী।
- **Supporting Evidence:** পূর্ণেন্দুশেখর পত্রী (২ ফেব্রুয়ারি ১৯৩১ – ১৯ মার্চ ১৯৯৭) (পূর্ণেন্দু পত্রী নামে সর্বাধিক পরিচিত; ছদ্মনাম সমুদ্রগুপ্ত) একজন বিশিষ্ট ভারতীয় বাঙালি কবি, ঔপন্যাসিক, প্রাবন্ধিক, শিশুসাহিত্যিক, সাহিত্য গবেষক, কলকাতা গবেষক, চিত্র-পরিচালক ও প্রচ্ছদশিল্পী।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A7%82%E0%A6%B0%E0%A7%8D%E0%A6%A3%E0%A7%87%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%81%20%E0%A6%AA%E0%A6%A4%E0%A7%8D%E0%A6%B0%E0%A7%80
- **Revision/Version:** 2026-10-15T16:08:37Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 13. QA-STAGE-69cda4f5838e

- **Topic ID:** T07
- **Subtopic:** Criminal law & procedure
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ন্যাশনাল
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ন্যাশনাল কী?
- **Answer:** ন্যাশনাল লিগাল এইড সার্ভিসেস অর্গানাইজেশন ( জাতীয় আইনগত সহায়তা প্রদান সংস্থা  ) আইন, বিচার ও সংসদ বিষয়ক মন্ত্রকের অধীনে বাংলাদেশ সরকারের একটি বিধিবদ্ধ সংস্থা যা দরিদ্র বাংলাদেশীদের আইনি সহায়তা দেওয়ার জন্য দায়বদ্ধ।
- **Supporting Evidence:** ন্যাশনাল লিগাল এইড সার্ভিসেস অর্গানাইজেশন ( জাতীয় আইনগত সহায়তা প্রদান সংস্থা  ) আইন, বিচার ও সংসদ বিষয়ক মন্ত্রকের অধীনে বাংলাদেশ সরকারের একটি বিধিবদ্ধ সংস্থা যা দরিদ্র বাংলাদেশীদের আইনি সহায়তা দেওয়ার জন্য দায়বদ্ধ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%BE%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%86%E0%A6%87%E0%A6%A8%E0%A6%97%E0%A6%A4%20%E0%A6%B8%E0%A6%B9%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A6%A4%E0%A6%BE%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%A6%E0%A6%BE%E0%A6%A8%20%E0%A6%B8%E0%A6%82%E0%A6%B8%E0%A7%8D%E0%A6%A5%E0%A6%BE
- **Revision/Version:** 2026-05-21T18:05:08Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 14. QA-STAGE-69e2b802269a

- **Topic ID:** T07
- **Subtopic:** Criminal law & procedure
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** এইড
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** এইড কী?
- **Answer:** এইড অর্গানাইজেশন অব দ্য ওলামা (সংক্ষেপে আইওইউ; পূর্বনাম আর রশিদ ট্রাস্ট) পাকিস্তান ভিত্তিক একটি বেসরকারি দাতব্য সংস্থা।
- **Supporting Evidence:** এইড অর্গানাইজেশন অব দ্য ওলামা (সংক্ষেপে আইওইউ; পূর্বনাম আর রশিদ ট্রাস্ট) পাকিস্তান ভিত্তিক একটি বেসরকারি দাতব্য সংস্থা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%8F%E0%A6%87%E0%A6%A1%20%E0%A6%85%E0%A6%B0%E0%A7%8D%E0%A6%97%E0%A6%BE%E0%A6%A8%E0%A6%BE%E0%A6%87%E0%A6%9C%E0%A7%87%E0%A6%B6%E0%A6%A8%20%E0%A6%85%E0%A6%AC%20%E0%A6%A6%E0%A7%8D%E0%A6%AF%20%E0%A6%93%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A6%BE
- **Revision/Version:** 2023-12-21T05:44:50Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 15. QA-STAGE-5adfafa61371

- **Topic ID:** T08
- **Subtopic:** Election Commission
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ১৯৫৮
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ১৯৫৮ কী?
- **Answer:** ১৯৫৮ সালে সিকিমে সাধারণ নির্বাচন অনুষ্ঠিত হয়।
- **Supporting Evidence:** ১৯৫৮ সালে সিকিমে সাধারণ নির্বাচন অনুষ্ঠিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A6%BF%E0%A6%95%E0%A6%BF%E0%A6%AE%E0%A7%87%E0%A6%B0%20%E0%A6%B8%E0%A6%BE%E0%A6%A7%E0%A6%BE%E0%A6%B0%E0%A6%A3%20%E0%A6%A8%E0%A6%BF%E0%A6%B0%E0%A7%8D%E0%A6%AC%E0%A6%BE%E0%A6%9A%E0%A6%A8%2C%20%E0%A7%A7%E0%A7%AF%E0%A7%AB%E0%A7%AE
- **Revision/Version:** 2024-04-20T17:46:11Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS
**Quality flags:** short_evidence

---

### 16. QA-STAGE-cb00e2af0b52

- **Topic ID:** T08
- **Subtopic:** Election Commission
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** উজিরপুর
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** উজিরপুর কী?
- **Answer:** উজিরপুর পৌরসভা বাংলাদেশের বরিশাল জেলার উজিরপুর শহরের স্থানীয় সরকার সংস্থা।
- **Supporting Evidence:** উজিরপুর পৌরসভা বাংলাদেশের বরিশাল জেলার উজিরপুর শহরের স্থানীয় সরকার সংস্থা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%89%E0%A6%9C%E0%A6%BF%E0%A6%B0%E0%A6%AA%E0%A7%81%E0%A6%B0%20%E0%A6%AA%E0%A7%8C%E0%A6%B0%E0%A6%B8%E0%A6%AD%E0%A6%BE
- **Revision/Version:** 2026-11-10T04:20:12Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 17. QA-STAGE-0a09e7c6aacc

- **Topic ID:** T09
- **Subtopic:** GDP & economic growth
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** নিচের
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** নিচের কী?
- **Answer:** নিচের তালিকাটি ২০১৪ সালের জন্য তাদের মাথাপিছু জিডিপি অনুসারে শীর্ষ ৬ টি ভারতীয় মহানগরকে তালিকাভুক্ত করে।
- **Supporting Evidence:** নিচের তালিকাটি ২০১৪ সালের জন্য তাদের মাথাপিছু জিডিপি অনুসারে শীর্ষ ৬ টি ভারতীয় মহানগরকে তালিকাভুক্ত করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%B6%E0%A6%B9%E0%A6%B0%E0%A6%B8%E0%A6%AE%E0%A7%82%E0%A6%B9%E0%A7%87%E0%A6%B0%20%E0%A6%AE%E0%A6%BE%E0%A6%A5%E0%A6%BE%E0%A6%AA%E0%A6%BF%E0%A6%9B%E0%A7%81%20%E0%A6%9C%E0%A6%BF%E0%A6%A1%E0%A6%BF%E0%A6%AA%E0%A6%BF%20%E0%A6%85%E0%A6%A8%E0%A7%81%E0%A6%AF%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A7%80%20%E0%A6%A4%E0%A6%BE%E0%A6%B2%E0%A6%BF%E0%A6%95%E0%A6%BE
- **Revision/Version:** 2023-05-16T21:10:03Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 18. QA-STAGE-3267c9d99aa3

- **Topic ID:** T09
- **Subtopic:** GDP & economic growth
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** এটি
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** এটি কী?
- **Answer:** এটি এশীয় দেশগুলোর একটি সাজানো তালিকা, যা আন্তর্জাতিক মুদ্রা তহবিল (IMF) কর্তৃক নির্ধারিত প্রকৃত ও আনুমানিক মোট দেশজ উৎপাদন (GDP) তথ্য অনুযায়ী র‍্যাঙ্কিং অনুযায়ী উপস্থাপন করা হয়েছে।
- **Supporting Evidence:** এটি এশীয় দেশগুলোর একটি সাজানো তালিকা, যা আন্তর্জাতিক মুদ্রা তহবিল (IMF) কর্তৃক নির্ধারিত প্রকৃত ও আনুমানিক মোট দেশজ উৎপাদন (GDP) তথ্য অনুযায়ী র‍্যাঙ্কিং অনুযায়ী উপস্থাপন করা হয়েছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%BF%E0%A6%A1%E0%A6%BF%E0%A6%AA%E0%A6%BF%20%E0%A6%85%E0%A6%A8%E0%A7%81%E0%A6%B8%E0%A6%BE%E0%A6%B0%E0%A7%87%20%E0%A6%8F%E0%A6%B6%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%87%E0%A6%B0%20%E0%A6%A4%E0%A6%BE%E0%A6%B2%E0%A6%BF%E0%A6%95%E0%A6%BE
- **Revision/Version:** 2026-04-30T04:45:18Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.94 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 19. QA-STAGE-510605d617bc

- **Topic ID:** T10
- **Subtopic:** Bank accounts & deposits
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** আল-আরাফাহ্
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** আল-আরাফাহ্ কী?
- **Answer:** আল-আরাফাহ্ ইসলামী ব্যাংক পিএলসি. বাংলাদেশের বেসরকারি খাতে ইসলামী শরিয়াভিত্তিক একটি বাণিজ্যিক ব্যাংক।
- **Supporting Evidence:** আল-আরাফাহ্ ইসলামী ব্যাংক পিএলসি. বাংলাদেশের বেসরকারি খাতে ইসলামী শরিয়াভিত্তিক একটি বাণিজ্যিক ব্যাংক।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%86%E0%A6%B2-%E0%A6%86%E0%A6%B0%E0%A6%BE%E0%A6%AB%E0%A6%BE%E0%A6%B9%E0%A7%8D%20%E0%A6%87%E0%A6%B8%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%80%20%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%82%E0%A6%95
- **Revision/Version:** 2026-08-06T11:31:20Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 20. QA-STAGE-34b89ba7d77d

- **Topic ID:** T10
- **Subtopic:** Bank accounts & deposits
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ঋণমান
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ঋণমান কী?
- **Answer:** ঋণমান নির্ধারন বা ক্রেডিট রেটিং (ইংরেজি: Credit rating) বলতে কোনও হবু ঋণগ্রহীতার (ব্যক্তি, ব্যবসা, কোম্পানি বা সরকার) ঋণ পরিশোধের ঝুঁকির (Credit Risk) বা ঋণপ্রাপ্তিযোগ্যতার (Creditworthiness) এক ধরনের মূল্যায়নকে বোঝায়, যার দ্বারা ঋণ পরিশোধে তার সক্ষমতার পূর্বাভাস প্রদান করা হয়।
- **Supporting Evidence:** ঋণমান নির্ধারন বা ক্রেডিট রেটিং (ইংরেজি: Credit rating) বলতে কোনও হবু ঋণগ্রহীতার (ব্যক্তি, ব্যবসা, কোম্পানি বা সরকার) ঋণ পরিশোধের ঝুঁকির (Credit Risk) বা ঋণপ্রাপ্তিযোগ্যতার (Creditworthiness) এক ধরনের মূল্যায়নকে বোঝায়, যার দ্বারা ঋণ পরিশোধে তার সক্ষমতার পূর্বাভাস প্রদান করা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%8B%E0%A6%A3%20%E0%A6%AA%E0%A6%B0%E0%A6%BF%E0%A6%B6%E0%A7%8B%E0%A6%A7%E0%A7%87%20%E0%A6%9D%E0%A7%81%E0%A6%81%E0%A6%95%E0%A6%BF%E0%A6%B0%20%E0%A6%AE%E0%A7%82%E0%A6%B2%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A6%A8
- **Revision/Version:** 2025-06-24T12:01:16Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.76 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 21. QA-STAGE-e1d740dc1bf5

- **Topic ID:** T11
- **Subtopic:** Mobile financial services (bKash, Nagad, Rocket)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ডিজিটাল
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ডিজিটাল কী?
- **Answer:** ডিজিটাল ব্যাংকিং অনলাইন ব্যাংকিংয়ের দিকে এগিয়ে যাওয়ার বৃহত্তর প্রেক্ষাপটের অংশ, যেখানে ইন্টারনেটের মাধ্যমে ব্যাংকিং পরিষেবা প্রদান করা হয়।
- **Supporting Evidence:** ডিজিটাল ব্যাংকিং অনলাইন ব্যাংকিংয়ের দিকে এগিয়ে যাওয়ার বৃহত্তর প্রেক্ষাপটের অংশ, যেখানে ইন্টারনেটের মাধ্যমে ব্যাংকিং পরিষেবা প্রদান করা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A1%E0%A6%BF%E0%A6%9C%E0%A6%BF%E0%A6%9F%E0%A6%BE%E0%A6%B2%20%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%82%E0%A6%95%E0%A6%BF%E0%A6%82
- **Revision/Version:** 2026-09-24T18:23:51Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 22. QA-STAGE-a4fba1279ec5

- **Topic ID:** T11
- **Subtopic:** Mobile financial services (bKash, Nagad, Rocket)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** দক্ষিণ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** দক্ষিণ কী?
- **Answer:** দক্ষিণ এশিয়ায় অন্তর্গত বাংলাদেশ একটি নদীমাতৃক দেশ।
- **Supporting Evidence:** দক্ষিণ এশিয়ায় অন্তর্গত বাংলাদেশ একটি নদীমাতৃক দেশ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%87%E0%A6%B0%20%E0%A6%A8%E0%A6%A6-%E0%A6%A8%E0%A6%A6%E0%A7%80%E0%A6%B0%20%E0%A6%A4%E0%A6%BE%E0%A6%B2%E0%A6%BF%E0%A6%95%E0%A6%BE
- **Revision/Version:** 2026-12-11T11:42:12Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 23. QA-STAGE-1b458adebb40

- **Topic ID:** T12
- **Subtopic:** Income tax
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** আয়কর
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** আয়কর কী?
- **Answer:** আয়কর গোয়েন্দা ও তদন্ত ইউনিট (আইটিআইআইইউ) বাংলাদেশ সরকারের জাতীয় রাজস্ব বোর্ডের (এনবিআর) অধীন একটি বিশেষায়িত সংস্থা।
- **Supporting Evidence:** আয়কর গোয়েন্দা ও তদন্ত ইউনিট (আইটিআইআইইউ) বাংলাদেশ সরকারের জাতীয় রাজস্ব বোর্ডের (এনবিআর) অধীন একটি বিশেষায়িত সংস্থা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%86%E0%A6%AF%E0%A6%BC%E0%A6%95%E0%A6%B0%20%E0%A6%97%E0%A7%8B%E0%A6%AF%E0%A6%BC%E0%A7%87%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A6%BE%20%E0%A6%93%20%E0%A6%A4%E0%A6%A6%E0%A6%A8%E0%A7%8D%E0%A6%A4%20%E0%A6%87%E0%A6%89%E0%A6%A8%E0%A6%BF%E0%A6%9F
- **Revision/Version:** 2025-08-07T15:51:20Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 24. QA-STAGE-25e2de2e6e85

- **Topic ID:** T12
- **Subtopic:** Income tax
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** অন্ধ্রপ্রদেশ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** অন্ধ্রপ্রদেশ কী?
- **Answer:** অন্ধ্রপ্রদেশ (তেলুগু: ఆంధ్ర ప్రదేశ్ তেলুগু: [আন্ধ্র্য প্র্যদেশ্     ] ()) হল ভারতের ২৮টি রাজ্যের একটি।
- **Supporting Evidence:** অন্ধ্রপ্রদেশ (তেলুগু: ఆంధ్ర ప్రదేశ్ তেলুগু: [আন্ধ্র্য প্র্যদেশ্     ] ()) হল ভারতের ২৮টি রাজ্যের একটি।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%85%E0%A6%A8%E0%A7%8D%E0%A6%A7%E0%A7%8D%E0%A6%B0%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%A6%E0%A7%87%E0%A6%B6
- **Revision/Version:** 2026-11-26T07:51:34Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.84 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 25. QA-STAGE-9d06f38ca19c

- **Topic ID:** T13
- **Subtopic:** Business registration
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাংলাদেশ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলাদেশ কী?
- **Answer:** বাংলাদেশ মেরিটাইম বিশ্ববিদ্যালয় হলো বাংলাদেশের ৩৭তম সরকারি বিশ্ববিদ্যালয়।
- **Supporting Evidence:** বাংলাদেশ মেরিটাইম বিশ্ববিদ্যালয় হলো বাংলাদেশের ৩৭তম সরকারি বিশ্ববিদ্যালয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%20%E0%A6%AE%E0%A7%87%E0%A6%B0%E0%A6%BF%E0%A6%9F%E0%A6%BE%E0%A6%87%E0%A6%AE%20%E0%A6%AC%E0%A6%BF%E0%A6%B6%E0%A7%8D%E0%A6%AC%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%E0%A6%AF%E0%A6%BC
- **Revision/Version:** 2026-09-06T13:34:18Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 26. QA-STAGE-6b07233d156d

- **Topic ID:** T13
- **Subtopic:** Business registration
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ইডেন
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ইডেন কী?
- **Answer:** ইডেন মহিলা কলেজ বাংলাদেশের রাজধানী ঢাকা শহরে অবস্থিত একটি সরকারি মহিলা মহাবিদ্যালয়।
- **Supporting Evidence:** ইডেন মহিলা কলেজ বাংলাদেশের রাজধানী ঢাকা শহরে অবস্থিত একটি সরকারি মহিলা মহাবিদ্যালয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%87%E0%A6%A1%E0%A7%87%E0%A6%A8%20%E0%A6%AE%E0%A6%B9%E0%A6%BF%E0%A6%B2%E0%A6%BE%20%E0%A6%95%E0%A6%B2%E0%A7%87%E0%A6%9C
- **Revision/Version:** 2026-12-11T20:16:44Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 27. QA-STAGE-e5c0e7dbf420

- **Topic ID:** T14
- **Subtopic:** Online marketplaces
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ফ্রিল্যান্সার.কম
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ফ্রিল্যান্সার.কম কী?
- **Answer:** ফ্রিল্যান্সার.কম হলো বিশ্বব্যাপী সমাদৃত মুক্তপেশাজীবীদের জন্য অনলাইন মার্কেট প্লেসের ওয়েবসাইট।
- **Supporting Evidence:** ফ্রিল্যান্সার.কম হলো বিশ্বব্যাপী সমাদৃত মুক্তপেশাজীবীদের জন্য অনলাইন মার্কেট প্লেসের ওয়েবসাইট।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AB%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%B2%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%A8%E0%A7%8D%E0%A6%B8%E0%A6%BE%E0%A6%B0.%E0%A6%95%E0%A6%AE
- **Revision/Version:** 2025-08-14T19:53:01Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 28. QA-STAGE-ed7204bda5da

- **Topic ID:** T14
- **Subtopic:** Online marketplaces
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বিশ্ব
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বিশ্ব কী?
- **Answer:** বিশ্ব ক্রেতা অধিকার দিবস বা বিশ্ব ভোক্তা অধিকার দিবস হলো ক্রেতাদের অধিকার ও সুরক্ষার স্বার্থে পালিত একটি আন্তর্জাতিক দিবস।
- **Supporting Evidence:** বিশ্ব ক্রেতা অধিকার দিবস বা বিশ্ব ভোক্তা অধিকার দিবস হলো ক্রেতাদের অধিকার ও সুরক্ষার স্বার্থে পালিত একটি আন্তর্জাতিক দিবস।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BF%E0%A6%B6%E0%A7%8D%E0%A6%AC%20%E0%A6%95%E0%A7%8D%E0%A6%B0%E0%A7%87%E0%A6%A4%E0%A6%BE%20%E0%A6%85%E0%A6%A7%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%B0%20%E0%A6%A6%E0%A6%BF%E0%A6%AC%E0%A6%B8
- **Revision/Version:** 2026-10-08T23:10:39Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 29. QA-STAGE-60f2d6373820

- **Topic ID:** T15
- **Subtopic:** Crop cultivation
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাংলাদেশ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলাদেশ কী?
- **Answer:** বাংলাদেশ কৃষি গবেষণা ইনস্টিটিউট বাংলাদেশের সর্ব বৃহৎ একটি গবেষণা প্রতিষ্ঠান যা ২০৫ টির ও বেশি কৃষি বিষয়ক ফসলের গবেষণা কার্যক্রম পরিচালনা করে।
- **Supporting Evidence:** বাংলাদেশ কৃষি গবেষণা ইনস্টিটিউট বাংলাদেশের সর্ব বৃহৎ একটি গবেষণা প্রতিষ্ঠান যা ২০৫ টির ও বেশি কৃষি বিষয়ক ফসলের গবেষণা কার্যক্রম পরিচালনা করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%20%E0%A6%95%E0%A7%83%E0%A6%B7%E0%A6%BF%20%E0%A6%97%E0%A6%AC%E0%A7%87%E0%A6%B7%E0%A6%A3%E0%A6%BE%20%E0%A6%87%E0%A6%A8%E0%A6%B8%E0%A7%8D%E0%A6%9F%E0%A6%BF%E0%A6%9F%E0%A6%BF%E0%A6%89%E0%A6%9F
- **Revision/Version:** 2026-08-28T08:21:42Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 30. QA-STAGE-8c895d1b9c56

- **Topic ID:** T15
- **Subtopic:** Crop cultivation
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** জাতীয়
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** জাতীয় কী?
- **Answer:** জাতীয় কৃষি পুরস্কার (পূর্বনাম: রাষ্ট্রপতি কৃষি উন্নয়ন পদক এবং বঙ্গবন্ধু জাতীয় কৃষি পুরস্কার) বাংলাদেশের একটি পুরস্কার।
- **Supporting Evidence:** জাতীয় কৃষি পুরস্কার (পূর্বনাম: রাষ্ট্রপতি কৃষি উন্নয়ন পদক এবং বঙ্গবন্ধু জাতীয় কৃষি পুরস্কার) বাংলাদেশের একটি পুরস্কার।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%BE%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%95%E0%A7%83%E0%A6%B7%E0%A6%BF%20%E0%A6%AA%E0%A7%81%E0%A6%B0%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A6%BE%E0%A6%B0
- **Revision/Version:** 2026-09-26T20:05:47Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 31. QA-STAGE-096439347518

- **Topic ID:** T16
- **Subtopic:** Fish culture
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** চৈতা
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** চৈতা কী?
- **Answer:** চৈতা নদী ইছামতি নদী থেকে উৎপন্ন হয়ে গাইঘাটায় যমুনা নদীতে মিলিত হয়ছে।
- **Supporting Evidence:** চৈতা নদী ইছামতি নদী থেকে উৎপন্ন হয়ে গাইঘাটায় যমুনা নদীতে মিলিত হয়ছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9A%E0%A7%88%E0%A6%A4%E0%A6%BE%20%E0%A6%A8%E0%A6%A6%E0%A7%80
- **Revision/Version:** 2023-07-06T07:51:56Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 32. QA-STAGE-8d64de430fc7

- **Topic ID:** T16
- **Subtopic:** Fish culture
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ডলু
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ডলু কী?
- **Answer:** ডলু নদী বা টংকাবতী নদী বাংলাদেশের পূর্ব-পাহাড়ি অঞ্চলের বান্দরবান ও চট্টগ্রাম জেলার একটি নদী।
- **Supporting Evidence:** ডলু নদী বা টংকাবতী নদী বাংলাদেশের পূর্ব-পাহাড়ি অঞ্চলের বান্দরবান ও চট্টগ্রাম জেলার একটি নদী।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A1%E0%A6%B2%E0%A7%81%20%E0%A6%A8%E0%A6%A6%E0%A7%80
- **Revision/Version:** 2026-06-22T07:29:18Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 33. QA-STAGE-2aa87880513a

- **Topic ID:** T17
- **Subtopic:** Cattle & dairy
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** সূরা
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** সূরা কী?
- **Answer:** সূরা বাকারা, কুরআনের সবচেয়ে দীর্ঘতম সূরা, আয়াত সংখ্যা ২৮৬, মাসহাফে এটি সূরা ফাতিহার পর দ্বিতীয় ক্রমে অবস্থান করছে।
- **Supporting Evidence:** সূরা বাকারা, কুরআনের সবচেয়ে দীর্ঘতম সূরা, আয়াত সংখ্যা ২৮৬, মাসহাফে এটি সূরা ফাতিহার পর দ্বিতীয় ক্রমে অবস্থান করছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%82%E0%A6%B0%E0%A6%BE%20%E0%A6%AC%E0%A6%BE%E0%A6%95%E0%A6%BE%E0%A6%B0%E0%A6%BE
- **Revision/Version:** 2026-11-06T04:12:14Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 34. QA-STAGE-8d6a5169cb12

- **Topic ID:** T17
- **Subtopic:** Cattle & dairy
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** উমারকোট
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** উমারকোট কী?
- **Answer:** উমারকোট শিব মন্দির (উর্দু: شِو مندِر‎‎) বা অমরকোট শিব মন্দির হল একটি হিন্দু মন্দির যা পাকিস্তানের সিন্ধু প্রদেশের রানা জাগীর গোথের কাছে উমরকোট জেলায় অবস্থিত।
- **Supporting Evidence:** উমারকোট শিব মন্দির (উর্দু: شِو مندِر‎‎) বা অমরকোট শিব মন্দির হল একটি হিন্দু মন্দির যা পাকিস্তানের সিন্ধু প্রদেশের রানা জাগীর গোথের কাছে উমরকোট জেলায় অবস্থিত।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%89%E0%A6%AE%E0%A6%BE%E0%A6%B0%E0%A6%95%E0%A7%8B%E0%A6%9F%20%E0%A6%B6%E0%A6%BF%E0%A6%AC%20%E0%A6%AE%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A6%BF%E0%A6%B0
- **Revision/Version:** 2024-12-15T14:37:58Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.93 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 35. QA-STAGE-9d5a6efe71b5

- **Topic ID:** T18
- **Subtopic:** Traditional Bengali food
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** নিরাপদ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** নিরাপদ কী?
- **Answer:** নিরাপদ খাদ্য নিশ্চিতকরণ বা খাদ্য সুরক্ষা (ইংরেজি: Food safety) বলতে খাদ্যবাহিত অসুস্থতা প্রতিরোধ করার উদ্দেশ্যে খাদ্য ব্যবহার, প্রস্তুতকরণ, প্রক্রিয়াজাতকরণ ও সংরক্ষণের বৈজ্ঞানিক পদ্ধতি বা বিদ্যাকে বোঝায়।
- **Supporting Evidence:** নিরাপদ খাদ্য নিশ্চিতকরণ বা খাদ্য সুরক্ষা (ইংরেজি: Food safety) বলতে খাদ্যবাহিত অসুস্থতা প্রতিরোধ করার উদ্দেশ্যে খাদ্য ব্যবহার, প্রস্তুতকরণ, প্রক্রিয়াজাতকরণ ও সংরক্ষণের বৈজ্ঞানিক পদ্ধতি বা বিদ্যাকে বোঝায়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A8%E0%A6%BF%E0%A6%B0%E0%A6%BE%E0%A6%AA%E0%A6%A6%20%E0%A6%96%E0%A6%BE%E0%A6%A6%E0%A7%8D%E0%A6%AF
- **Revision/Version:** 2025-01-10T19:34:32Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.91 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 36. QA-STAGE-730d9dc8d35d

- **Topic ID:** T18
- **Subtopic:** Traditional Bengali food
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** খাদ্য
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** খাদ্য কী?
- **Answer:** খাদ্য বিজ্ঞান ফলিত বিজ্ঞানের একটি শাখা যা খাদ্য সম্পর্কিত বিষয়ে আলোচনা করে।
- **Supporting Evidence:** খাদ্য বিজ্ঞান ফলিত বিজ্ঞানের একটি শাখা যা খাদ্য সম্পর্কিত বিষয়ে আলোচনা করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%96%E0%A6%BE%E0%A6%A6%E0%A7%8D%E0%A6%AF%20%E0%A6%AC%E0%A6%BF%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%A8
- **Revision/Version:** 2026-11-12T07:42:29Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 37. QA-STAGE-e8f7430dd9c5

- **Topic ID:** T19
- **Subtopic:** Common diseases
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বর্তমানে
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বর্তমানে কী?
- **Answer:** বর্তমানে বাংলাদেশে ওষুধ শিল্পের অভ্যন্তরীণ বাজার প্রায় ১৩ হাজার কোটি টাকার উপরে এবং আন্তর্জাতিক বাজার ৬৫০ কোটি টাকারও বেশি।
- **Supporting Evidence:** বর্তমানে বাংলাদেশে ওষুধ শিল্পের অভ্যন্তরীণ বাজার প্রায় ১৩ হাজার কোটি টাকার উপরে এবং আন্তর্জাতিক বাজার ৬৫০ কোটি টাকারও বেশি।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%87%E0%A6%B0%20%E0%A6%94%E0%A6%B7%E0%A6%A7%20%E0%A6%B6%E0%A6%BF%E0%A6%B2%E0%A7%8D%E0%A6%AA
- **Revision/Version:** 2026-08-28T14:09:10Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 38. QA-STAGE-9565881d1d8d

- **Topic ID:** T19
- **Subtopic:** Common diseases
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** স্বাস্থ্য
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** স্বাস্থ্য কী?
- **Answer:** স্বাস্থ্য বিজ্ঞান -  মানুষের স্বাস্থ্যসেবার জন্য বিজ্ঞানের যে প্রায়োগিক দিক সরবরাহ করা হয় তাকে স্বাস্থ্য বিজ্ঞান বলে।
- **Supporting Evidence:** স্বাস্থ্য বিজ্ঞান -  মানুষের স্বাস্থ্যসেবার জন্য বিজ্ঞানের যে প্রায়োগিক দিক সরবরাহ করা হয় তাকে স্বাস্থ্য বিজ্ঞান বলে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%8D%E0%A6%AC%E0%A6%BE%E0%A6%B8%E0%A7%8D%E0%A6%A5%E0%A7%8D%E0%A6%AF%20%E0%A6%AC%E0%A6%BF%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%A8%E0%A6%B8%E0%A6%AE%E0%A7%82%E0%A6%B9%E0%A7%87%E0%A6%B0%20%E0%A6%B0%E0%A7%82%E0%A6%AA%E0%A6%B0%E0%A7%87%E0%A6%96%E0%A6%BE
- **Revision/Version:** 2025-11-15T12:48:15Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 39. QA-STAGE-b93199a60cc0

- **Topic ID:** T20
- **Subtopic:** Emergency services (999, ambulance)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাংলাদেশ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলাদেশ কী?
- **Answer:** বাংলাদেশ রেলওয়ে হাসপাতাল হলো বাংলাদেশের রেলওয়ে  কর্তৃপক্ষের অধীনে পরিচালিত একটি বিস্তৃত স্বাস্থ্যসেবা নেটওয়ার্ক।
- **Supporting Evidence:** বাংলাদেশ রেলওয়ে হাসপাতাল হলো বাংলাদেশের রেলওয়ে  কর্তৃপক্ষের অধীনে পরিচালিত একটি বিস্তৃত স্বাস্থ্যসেবা নেটওয়ার্ক।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%20%E0%A6%B0%E0%A7%87%E0%A6%B2%E0%A6%93%E0%A6%AF%E0%A6%BC%E0%A7%87%20%E0%A6%B9%E0%A6%BE%E0%A6%B8%E0%A6%AA%E0%A6%BE%E0%A6%A4%E0%A6%BE%E0%A6%B2
- **Revision/Version:** 2026-11-10T11:16:24Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 40. QA-STAGE-8a43c214d1d1

- **Topic ID:** T20
- **Subtopic:** Emergency services (999, ambulance)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ইমারজেন্সি
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ইমারজেন্সি কী?
- **Answer:** ইমারজেন্সি মেডিকেল সার্ভিস(EMS)তথা জরুরি চিকিৎসাসেবা,যাকে অ্যাম্বুলেন্স বা ভ্রাম্যমাণ স্বাস্থ্যসেবা হিসেবেও অভিহিত করা হয়, হল ঐসব সেবা যেগুলো মূলত হাসপাতালের বাইরে অ্যাম্বুলেন্স বা অনুরূপ গাড়িতে জরুরি অবস্থায় তাৎক্ষণিক অসুস্থতা বা আঘাতের চিকিৎসায় দেয়া হয়।
- **Supporting Evidence:** ইমারজেন্সি মেডিকেল সার্ভিস(EMS)তথা জরুরি চিকিৎসাসেবা,যাকে অ্যাম্বুলেন্স বা ভ্রাম্যমাণ স্বাস্থ্যসেবা হিসেবেও অভিহিত করা হয়, হল ঐসব সেবা যেগুলো মূলত হাসপাতালের বাইরে অ্যাম্বুলেন্স বা অনুরূপ গাড়িতে জরুরি অবস্থায় তাৎক্ষণিক অসুস্থতা বা আঘাতের চিকিৎসায় দেয়া হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%B0%E0%A7%81%E0%A6%B0%E0%A6%BF%20%E0%A6%9A%E0%A6%BF%E0%A6%95%E0%A6%BF%E0%A7%8E%E0%A6%B8%E0%A6%BE%20%E0%A6%B8%E0%A7%87%E0%A6%AC%E0%A6%BE
- **Revision/Version:** 2026-03-24T15:28:01Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.98 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 41. QA-STAGE-d744fcdb70c1

- **Topic ID:** T21
- **Subtopic:** Maternal care
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** কেপলার-১১ডি
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** কেপলার-১১ডি কী?
- **Answer:** কেপলার-১১ডি একটি বহির্গ্রহ যা সূর্য সদৃশ নক্ষত্র কেপলার-১১ এর কক্ষপথে আবিষ্কৃত হয়েছে।
- **Supporting Evidence:** কেপলার-১১ডি একটি বহির্গ্রহ যা সূর্য সদৃশ নক্ষত্র কেপলার-১১ এর কক্ষপথে আবিষ্কৃত হয়েছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A7%87%E0%A6%AA%E0%A6%B2%E0%A6%BE%E0%A6%B0-%E0%A7%A7%E0%A7%A7%E0%A6%A1%E0%A6%BF
- **Revision/Version:** 2026-10-02T16:28:10Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 42. QA-STAGE-4af30d53fdc0

- **Topic ID:** T21
- **Subtopic:** Maternal care
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** জন্ম
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** জন্ম কী?
- **Answer:** জন্ম, জনম বা প্রসব হচ্ছে কার্য-সম্পাদনকারী, প্রাকৃতিক ও আচরণগত প্রক্রিয়া যা মাতৃগর্ভ থেকে সন্তান প্রসব করতে সাহায্য করে বা ভূমিষ্ঠ হয়।
- **Supporting Evidence:** জন্ম, জনম বা প্রসব হচ্ছে কার্য-সম্পাদনকারী, প্রাকৃতিক ও আচরণগত প্রক্রিয়া যা মাতৃগর্ভ থেকে সন্তান প্রসব করতে সাহায্য করে বা ভূমিষ্ঠ হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%A8%E0%A7%8D%E0%A6%AE
- **Revision/Version:** 2025-06-01T06:17:07Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 43. QA-STAGE-0239169af978

- **Topic ID:** T22
- **Subtopic:** Depression & anxiety
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** কাহো
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** কাহো কী?
- **Answer:** কাহো না... পেয়্যার হ্যায় (হিন্দি: कहो ना प्यार है; বাংলা: বলো না... ভালোবাসি) হল ২০০০ সালে মুক্তিপ্রাপ্ত একটি ভারতীয় রোম্যান্টিক থ্রিলার চলচ্চিত্র।
- **Supporting Evidence:** কাহো না... পেয়্যার হ্যায় (হিন্দি: कहो ना प्यार है; বাংলা: বলো না... ভালোবাসি) হল ২০০০ সালে মুক্তিপ্রাপ্ত একটি ভারতীয় রোম্যান্টিক থ্রিলার চলচ্চিত্র।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A6%BE%E0%A6%B9%E0%A7%8B%20%E0%A6%A8%E0%A6%BE...%20%E0%A6%AA%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%B0%20%E0%A6%B9%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%AF%E0%A6%BC
- **Revision/Version:** 2026-04-10T13:24:10Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.89 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 44. QA-STAGE-d5feb2c4c73f

- **Topic ID:** T22
- **Subtopic:** Depression & anxiety
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** সে
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** সে কী?
- **Answer:** সে আমার মন কেড়েছে হচ্ছে ২০১২ সালে মুক্তিপ্রাপ্ত একটি বাংলাদেশী প্রণয়ধর্মী মারপিট চলচ্চিত্র।
- **Supporting Evidence:** সে আমার মন কেড়েছে হচ্ছে ২০১২ সালে মুক্তিপ্রাপ্ত একটি বাংলাদেশী প্রণয়ধর্মী মারপিট চলচ্চিত্র।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%87%20%E0%A6%86%E0%A6%AE%E0%A6%BE%E0%A6%B0%20%E0%A6%AE%E0%A6%A8%20%E0%A6%95%E0%A7%87%E0%A6%A1%E0%A6%BC%E0%A7%87%E0%A6%9B%E0%A7%87
- **Revision/Version:** 2026-04-24T06:23:52Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 45. QA-STAGE-d70681d54da1

- **Topic ID:** T23
- **Subtopic:** Primary & secondary curriculum
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** মাধ্যমিক
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** মাধ্যমিক কী?
- **Answer:** মাধ্যমিক ও উচ্চ মাধ্যমিক শিক্ষা বোর্ড, ঢাকা বাংলাদেশের ঢাকা বিভাগের মাধ্যমিক ও উচ্চ মাধ্যমিক পর্যায়ের শিক্ষাপ্রতিষ্ঠানগুলোর নিয়ন্ত্রক কর্তৃপক্ষ হিসেবে কাজ করে।
- **Supporting Evidence:** মাধ্যমিক ও উচ্চ মাধ্যমিক শিক্ষা বোর্ড, ঢাকা বাংলাদেশের ঢাকা বিভাগের মাধ্যমিক ও উচ্চ মাধ্যমিক পর্যায়ের শিক্ষাপ্রতিষ্ঠানগুলোর নিয়ন্ত্রক কর্তৃপক্ষ হিসেবে কাজ করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%A7%E0%A7%8D%E0%A6%AF%E0%A6%AE%E0%A6%BF%E0%A6%95%20%E0%A6%93%20%E0%A6%89%E0%A6%9A%E0%A7%8D%E0%A6%9A%20%E0%A6%AE%E0%A6%BE%E0%A6%A7%E0%A7%8D%E0%A6%AF%E0%A6%AE%E0%A6%BF%E0%A6%95%20%E0%A6%B6%E0%A6%BF%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A6%BE%20%E0%A6%AC%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%A1%2C%20%E0%A6%A2%E0%A6%BE%E0%A6%95%E0%A6%BE
- **Revision/Version:** 2026-12-14T11:51:34Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 46. QA-STAGE-bad6b27017b3

- **Topic ID:** T23
- **Subtopic:** Primary & secondary curriculum
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** প্রাথমিক
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** প্রাথমিক কী?
- **Answer:** প্রাথমিক বিদ্যালয় (ইংরেজি: Primary school বা Elementary school) হলো এমন একটি শিক্ষাপ্রতিষ্ঠান, যেখানে শিশুরা প্রাথমিক স্তরের আনুষ্ঠানিক শিক্ষা লাভ করে।
- **Supporting Evidence:** প্রাথমিক বিদ্যালয় (ইংরেজি: Primary school বা Elementary school) হলো এমন একটি শিক্ষাপ্রতিষ্ঠান, যেখানে শিশুরা প্রাথমিক স্তরের আনুষ্ঠানিক শিক্ষা লাভ করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%BE%E0%A6%A5%E0%A6%AE%E0%A6%BF%E0%A6%95%20%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%E0%A6%AF%E0%A6%BC
- **Revision/Version:** 2026-11-17T00:38:56Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.67 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 47. QA-STAGE-560886398b49

- **Topic ID:** T24
- **Subtopic:** Universities (public & private)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** কুওয়াতুল
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** কুওয়াতুল কী?
- **Answer:** কুওয়াতুল ইসলাম কামিল মাদ্রাসা খুলনা বিভাগের কুষ্টিয়া জেলার সদর উপজেলার একটি খ্যাতনামা আলিয়া মাদ্রাসা।
- **Supporting Evidence:** কুওয়াতুল ইসলাম কামিল মাদ্রাসা খুলনা বিভাগের কুষ্টিয়া জেলার সদর উপজেলার একটি খ্যাতনামা আলিয়া মাদ্রাসা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A7%81%E0%A6%93%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%A4%E0%A7%81%E0%A6%B2%20%E0%A6%87%E0%A6%B8%E0%A6%B2%E0%A6%BE%E0%A6%AE%20%E0%A6%95%E0%A6%BE%E0%A6%AE%E0%A6%BF%E0%A6%B2%20%E0%A6%AE%E0%A6%BE%E0%A6%A6%E0%A7%8D%E0%A6%B0%E0%A6%BE%E0%A6%B8%E0%A6%BE
- **Revision/Version:** 2026-11-11T15:21:38Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 48. QA-STAGE-6798b0468494

- **Topic ID:** T24
- **Subtopic:** Universities (public & private)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বিশ্ববিদ্যালয়
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বিশ্ববিদ্যালয় কী?
- **Answer:** বিশ্ববিদ্যালয় মঞ্জুরি কমিশন (ইউজিসি) ভারতের কেন্দ্রীয় সরকার কর্তৃক স্থাপিত একটি বিধিবদ্ধ সংস্থা।
- **Supporting Evidence:** বিশ্ববিদ্যালয় মঞ্জুরি কমিশন (ইউজিসি) ভারতের কেন্দ্রীয় সরকার কর্তৃক স্থাপিত একটি বিধিবদ্ধ সংস্থা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BF%E0%A6%B6%E0%A7%8D%E0%A6%AC%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%E0%A6%AF%E0%A6%BC%20%E0%A6%AE%E0%A6%9E%E0%A7%8D%E0%A6%9C%E0%A7%81%E0%A6%B0%E0%A6%BF%20%E0%A6%95%E0%A6%AE%E0%A6%BF%E0%A6%B6%E0%A6%A8%20%28%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%29
- **Revision/Version:** 2025-08-02T08:16:31Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 49. QA-STAGE-907c923d66c2

- **Topic ID:** T25
- **Subtopic:** Technical education
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** স্বাস্থ্য
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** স্বাস্থ্য কী?
- **Answer:** স্বাস্থ্য শিক্ষা হলো এমন একটি প্রক্রিয়া যা মানুষকে তাদের স্বাস্থ্যগত আচরণ পরিবর্তন করতে এবং উন্নত করতে সহায়তা করে।
- **Supporting Evidence:** স্বাস্থ্য শিক্ষা হলো এমন একটি প্রক্রিয়া যা মানুষকে তাদের স্বাস্থ্যগত আচরণ পরিবর্তন করতে এবং উন্নত করতে সহায়তা করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%8D%E0%A6%AC%E0%A6%BE%E0%A6%B8%E0%A7%8D%E0%A6%A5%E0%A7%8D%E0%A6%AF%20%E0%A6%B6%E0%A6%BF%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A6%BE
- **Revision/Version:** 2025-10-21T03:54:56Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 50. QA-STAGE-5ac25541b0a7

- **Topic ID:** T25
- **Subtopic:** Technical education
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** শিশু
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** শিশু কী?
- **Answer:** শিশু বিকাশ বলতে জন্ম থেকে বয়ঃসন্ধি শেষ হওয়া পর্যন্ত মানুষের মধ্যে ঘটে যাওয়া জীবতাত্ত্বিক, মনস্তাত্ত্বিক এবং আবেগজনিত পরিবর্তনসমূহকে বোঝায়।
- **Supporting Evidence:** শিশু বিকাশ বলতে জন্ম থেকে বয়ঃসন্ধি শেষ হওয়া পর্যন্ত মানুষের মধ্যে ঘটে যাওয়া জীবতাত্ত্বিক, মনস্তাত্ত্বিক এবং আবেগজনিত পরিবর্তনসমূহকে বোঝায়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B6%E0%A6%BF%E0%A6%B6%E0%A7%81%20%E0%A6%AC%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%B6
- **Revision/Version:** 2026-10-12T20:16:14Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 51. QA-STAGE-023d5e644d8f

- **Topic ID:** T26
- **Subtopic:** Government scholarships
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** মেধাবী
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** মেধাবী কী?
- **Answer:** মেধাবী (আবাসন প্রকল্প) হলো আস-সুন্নাহ ফাউন্ডেশন পরিচালিত একটি আবাসন ও শিক্ষাসহায়তা প্রকল্প, যা জগন্নাথ বিশ্ববিদ্যালয়-এর শিক্ষার্থীদের জন্য পরিচালিত হয়।
- **Supporting Evidence:** মেধাবী (আবাসন প্রকল্প) হলো আস-সুন্নাহ ফাউন্ডেশন পরিচালিত একটি আবাসন ও শিক্ষাসহায়তা প্রকল্প, যা জগন্নাথ বিশ্ববিদ্যালয়-এর শিক্ষার্থীদের জন্য পরিচালিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A7%87%E0%A6%A7%E0%A6%BE%E0%A6%AC%E0%A7%80%20%28%E0%A6%86%E0%A6%AC%E0%A6%BE%E0%A6%B8%E0%A6%A8%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%95%E0%A6%B2%E0%A7%8D%E0%A6%AA%29
- **Revision/Version:** 2026-12-08T12:24:33Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 52. QA-STAGE-2143e0a2fb44

- **Topic ID:** T26
- **Subtopic:** Government scholarships
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ইউক্লিডীয়
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ইউক্লিডীয় কী?
- **Answer:** ইউক্লিডীয় জ্যামিতি অনুসারে বৃত্ত হলো  একটি নির্দিষ্ট বিন্দুকে কেন্দ্র করে বিন্দু থেকে সমান দূরত্বে এবং একই সমতলে অবস্থিত সকল বিন্দুসমূহের সমষ্টি।
- **Supporting Evidence:** ইউক্লিডীয় জ্যামিতি অনুসারে বৃত্ত হলো  একটি নির্দিষ্ট বিন্দুকে কেন্দ্র করে বিন্দু থেকে সমান দূরত্বে এবং একই সমতলে অবস্থিত সকল বিন্দুসমূহের সমষ্টি।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%83%E0%A6%A4%E0%A7%8D%E0%A6%A4
- **Revision/Version:** 2026-08-16T12:21:27Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 53. QA-STAGE-db01866e8b4e

- **Topic ID:** T27
- **Subtopic:** Job markets
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** সিঙ্গাপুরের
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** সিঙ্গাপুরের কী?
- **Answer:** সিঙ্গাপুরের ন্যাশনাল জবস কাউন্সিল (NJC) হল একটি ১৭-সদস্যের উচ্চ-স্তরের কাউন্সিল যার লক্ষ্য চাকরি সৃষ্টি এবং প্রশিক্ষণ, যা ২০২০ সালে সিঙ্গাপুর সরকার গঠন করে।
- **Supporting Evidence:** সিঙ্গাপুরের ন্যাশনাল জবস কাউন্সিল (NJC) হল একটি ১৭-সদস্যের উচ্চ-স্তরের কাউন্সিল যার লক্ষ্য চাকরি সৃষ্টি এবং প্রশিক্ষণ, যা ২০২০ সালে সিঙ্গাপুর সরকার গঠন করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A6%BF%E0%A6%99%E0%A7%8D%E0%A6%97%E0%A6%BE%E0%A6%AA%E0%A7%81%E0%A6%B0%20%E0%A6%9C%E0%A6%BE%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%9A%E0%A6%BE%E0%A6%95%E0%A6%B0%E0%A6%BF%20%E0%A6%95%E0%A6%BE%E0%A6%89%E0%A6%A8%E0%A7%8D%E0%A6%B8%E0%A6%BF%E0%A6%B2
- **Revision/Version:** 2025-04-03T06:23:38Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.96 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 54. QA-STAGE-215537e706fe

- **Topic ID:** T27
- **Subtopic:** Job markets
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** দেওয়ান
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** দেওয়ান কী?
- **Answer:** দেওয়ান নুরুল আনোয়ার হোসেন চৌধুরী (১৯৩৯-২০২১) বাংলাদেশের একজন বিশিষ্ট সাহিত্যিক, গবেষক ও সরকারি কর্মকর্তা।
- **Supporting Evidence:** দেওয়ান নুরুল আনোয়ার হোসেন চৌধুরী (১৯৩৯-২০২১) বাংলাদেশের একজন বিশিষ্ট সাহিত্যিক, গবেষক ও সরকারি কর্মকর্তা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A6%E0%A7%87%E0%A6%93%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%A8%20%E0%A6%A8%E0%A7%81%E0%A6%B0%E0%A7%81%E0%A6%B2%20%E0%A6%86%E0%A6%A8%E0%A7%8B%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%B0%20%E0%A6%B9%E0%A7%8B%E0%A6%B8%E0%A7%87%E0%A6%A8%20%E0%A6%9A%E0%A7%8C%E0%A6%A7%E0%A7%81%E0%A6%B0%E0%A7%80
- **Revision/Version:** 2026-03-30T22:25:02Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 55. QA-STAGE-622bcef89d81

- **Topic ID:** T28
- **Subtopic:** Labor law
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** আমিনুল
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** আমিনুল কী?
- **Answer:** আমিনুল ইসলাম (১৯৭৩ – ৪ এপ্রিল ২০১২) একজন বাংলাদেশী শ্রম সংগঠক ছিলেন যিনি ২০১২ সালে খুন হয়েছিলেন এবং বিষয়টি আন্তর্জাতিক দৃষ্টি আকর্ষণ করেছিল।
- **Supporting Evidence:** আমিনুল ইসলাম (১৯৭৩ – ৪ এপ্রিল ২০১২) একজন বাংলাদেশী শ্রম সংগঠক ছিলেন যিনি ২০১২ সালে খুন হয়েছিলেন এবং বিষয়টি আন্তর্জাতিক দৃষ্টি আকর্ষণ করেছিল।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B6%E0%A7%8D%E0%A6%B0%E0%A6%AE%20%E0%A6%B8%E0%A6%82%E0%A6%97%E0%A6%A0%E0%A6%95%20%E0%A6%86%E0%A6%AE%E0%A6%BF%E0%A6%A8%E0%A7%81%E0%A6%B2%20%E0%A6%87%E0%A6%B8%E0%A6%B2%E0%A6%BE%E0%A6%AE%20%E0%A6%B9%E0%A6%A4%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%95%E0%A6%BE%E0%A6%A3%E0%A7%8D%E0%A6%A1
- **Revision/Version:** 2024-01-14T10:43:32Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 56. QA-STAGE-fbaf14a71b6e

- **Topic ID:** T28
- **Subtopic:** Labor law
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** অ্যান্থনি
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** অ্যান্থনি কী?
- **Answer:** অ্যান্থনি চার্লস লিন্টন ব্লেয়ার বা টোনি ব্লেয়ার (ইংরেজিতে: Anthony Charles Lynton Blair বা Tony Blair) (জন্ম: ৬ই মে, ১৯৫৩) একজন ব্রিটিশ রাজনীতিবিদ, যিনি ১৯৯৭ থেকে ২০০৭ সাল পর্যন্ত যুক্তরাজ্যের প্রধানমন্ত্রী এবং ১৯৯৪ থেকে ২০০৭ সাল পর্যন্ত লেবার পার্টির নেতা হিসেবে দায়িত্ব পালন করেছেন।
- **Supporting Evidence:** অ্যান্থনি চার্লস লিন্টন ব্লেয়ার বা টোনি ব্লেয়ার (ইংরেজিতে: Anthony Charles Lynton Blair বা Tony Blair) (জন্ম: ৬ই মে, ১৯৫৩) একজন ব্রিটিশ রাজনীতিবিদ, যিনি ১৯৯৭ থেকে ২০০৭ সাল পর্যন্ত যুক্তরাজ্যের প্রধানমন্ত্রী এবং ১৯৯৪ থেকে ২০০৭ সাল পর্যন্ত লেবার পার্টির নেতা হিসেবে দায়িত্ব পালন করেছেন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9F%E0%A6%A8%E0%A6%BF%20%E0%A6%AC%E0%A7%8D%E0%A6%B2%E0%A7%87%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%B0
- **Revision/Version:** 2026-07-04T08:30:19Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.76 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 57. QA-STAGE-f199e03bb279

- **Topic ID:** T29
- **Subtopic:** Overseas employment
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাউল
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাউল কী?
- **Answer:** বাউল কামাল উদ্দিন বা কামাল পাশা; (জন্ম- ৬ ডিসেম্বর, ১৯০১—মৃত্যু, ৬ মে ১৯৮৫) বাংলাদেশী মরমী কবি, গীতিকার, সুরকার, ভাষা সৈনিক, মুক্তিযুদ্ধের একজন সংগঠক।
- **Supporting Evidence:** বাউল কামাল উদ্দিন বা কামাল পাশা; (জন্ম- ৬ ডিসেম্বর, ১৯০১—মৃত্যু, ৬ মে ১৯৮৫) বাংলাদেশী মরমী কবি, গীতিকার, সুরকার, ভাষা সৈনিক, মুক্তিযুদ্ধের একজন সংগঠক।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A6%BE%E0%A6%AE%E0%A6%BE%E0%A6%B2%20%E0%A6%89%E0%A6%A6%E0%A7%8D%E0%A6%A6%E0%A6%BF%E0%A6%A8
- **Revision/Version:** 2026-08-12T05:35:41Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 58. QA-STAGE-85a06bbab17b

- **Topic ID:** T29
- **Subtopic:** Overseas employment
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ব্রুনাইয়ের
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ব্রুনাইয়ের কী?
- **Answer:** ব্রুনাইয়ের পাসপোর্ট আন্তর্জাতিক ভ্রমণের উদ্দেশ্যে ব্রুনাইয়ের নাগরিকদের প্রদান করা হয়।
- **Supporting Evidence:** ব্রুনাইয়ের পাসপোর্ট আন্তর্জাতিক ভ্রমণের উদ্দেশ্যে ব্রুনাইয়ের নাগরিকদের প্রদান করা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%8D%E0%A6%B0%E0%A7%81%E0%A6%A8%E0%A6%BE%E0%A6%87%E0%A6%AF%E0%A6%BC%E0%A7%87%E0%A6%B0%20%E0%A6%AA%E0%A6%BE%E0%A6%B8%E0%A6%AA%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%9F
- **Revision/Version:** 2025-09-25T03:29:16Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 59. QA-STAGE-908e9918cadb

- **Topic ID:** T30
- **Subtopic:** Bangla alphabet & script
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাংলা
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলা কী?
- **Answer:** বাংলা স্বরবর্ণ হচ্ছে বাংলা ভাষার এমন কিছু লিখিতরূপ যারা ব্যঞ্জনবর্ণের সাহায্য ছাড়াই নিজে নিজে উচ্চারিত হতে পারে ।
- **Supporting Evidence:** বাংলা স্বরবর্ণ হচ্ছে বাংলা ভাষার এমন কিছু লিখিতরূপ যারা ব্যঞ্জনবর্ণের সাহায্য ছাড়াই নিজে নিজে উচ্চারিত হতে পারে ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%20%E0%A6%B8%E0%A7%8D%E0%A6%AC%E0%A6%B0%E0%A6%AC%E0%A6%B0%E0%A7%8D%E0%A6%A3
- **Revision/Version:** 2026-07-27T13:15:06Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 60. QA-STAGE-d8c99f37886c

- **Topic ID:** T30
- **Subtopic:** Bangla alphabet & script
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ৡ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ৡ কী?
- **Answer:** ৡ (উচ্চারণ: দীর্ঘ লি) বাংলা বর্ণমালার একটি স্বরবর্ণ।
- **Supporting Evidence:** ৡ (উচ্চারণ: দীর্ঘ লি) বাংলা বর্ণমালার একটি স্বরবর্ণ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A7%A1
- **Revision/Version:** 2025-10-31T04:06:19Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 61. QA-STAGE-3dcdff378f23

- **Topic ID:** T31
- **Subtopic:** Classical literature
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাংলা
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলা কী?
- **Answer:** বাংলা একাডেমি সাহিত্য পুরস্কার বাংলা সাহিত্যের ক্ষেত্রে গুরুত্বপূর্ণ অবদানের জন্য প্রদান করা হয়।
- **Supporting Evidence:** বাংলা একাডেমি সাহিত্য পুরস্কার বাংলা সাহিত্যের ক্ষেত্রে গুরুত্বপূর্ণ অবদানের জন্য প্রদান করা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%20%E0%A6%8F%E0%A6%95%E0%A6%BE%E0%A6%A1%E0%A7%87%E0%A6%AE%E0%A6%BF%20%E0%A6%B8%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A4%E0%A7%8D%E0%A6%AF%20%E0%A6%AA%E0%A7%81%E0%A6%B0%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A6%BE%E0%A6%B0%20%E0%A6%AC%E0%A6%BF%E0%A6%9C%E0%A6%AF%E0%A6%BC%E0%A7%80%E0%A6%A6%E0%A7%87%E0%A6%B0%20%E0%A6%A4%E0%A6%BE%E0%A6%B2%E0%A6%BF%E0%A6%95%E0%A6%BE%20%28%E0%A7%A7%E0%A7%AF%E0%A7%AD%E0%A7%A6-%E0%A7%AD%E0%A7%AF%29
- **Revision/Version:** 2026-08-09T18:08:27Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 62. QA-STAGE-e781c2602961

- **Topic ID:** T31
- **Subtopic:** Classical literature
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাংলা
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলা কী?
- **Answer:** বাংলা একাডেমি সাহিত্য পুরস্কার ১৯৬০ সালে প্রবর্তিত একটি বাৎসরিক সাহিত্য পুরস্কার।
- **Supporting Evidence:** বাংলা একাডেমি সাহিত্য পুরস্কার ১৯৬০ সালে প্রবর্তিত একটি বাৎসরিক সাহিত্য পুরস্কার।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%20%E0%A6%8F%E0%A6%95%E0%A6%BE%E0%A6%A1%E0%A7%87%E0%A6%AE%E0%A6%BF%20%E0%A6%B8%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A4%E0%A7%8D%E0%A6%AF%20%E0%A6%AA%E0%A7%81%E0%A6%B0%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A6%BE%E0%A6%B0
- **Revision/Version:** 2026-11-17T18:13:43Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 63. QA-STAGE-3289a146ff4c

- **Topic ID:** T32
- **Subtopic:** Regional dialects (Sylheti, Chittagonian, etc.)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ভাষান্তর
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ভাষান্তর কী?
- **Answer:** ভাষান্তর বা অনুবাদ একটি ভাষা থেকে অন্য আরেকটি ভাষায় পরিকল্পনাগত রূপান্তর প্রক্রিয়া।
- **Supporting Evidence:** ভাষান্তর বা অনুবাদ একটি ভাষা থেকে অন্য আরেকটি ভাষায় পরিকল্পনাগত রূপান্তর প্রক্রিয়া।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%85%E0%A6%A8%E0%A7%81%E0%A6%AC%E0%A6%BE%E0%A6%A6
- **Revision/Version:** 2025-05-08T13:51:42Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 64. QA-STAGE-a42c7e7b8f07

- **Topic ID:** T32
- **Subtopic:** Regional dialects (Sylheti, Chittagonian, etc.)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাংলা
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলা কী?
- **Answer:** বাংলা ভাষায় কুরআনের অনুবাদকবৃন্দ
শাহ মুহম্মদ সগীর, ১৩৮৯
আবদুল হাকিম, ১৬২০
রাজেন্দ্রলাল মিত্র, ১৭৭৯ (প্রথম পারা, সাম্প্রদায়িক বিদ্বেষ প্রসূত ত্রুটিপূর্ণ অনুবাদ)
মওলানা আমিরুদ্দীন বসুনিয়া ,১৮০৮ (আমপারা।
- **Supporting Evidence:** বাংলা ভাষায় কুরআনের অনুবাদকবৃন্দ
শাহ মুহম্মদ সগীর, ১৩৮৯
আবদুল হাকিম, ১৬২০
রাজেন্দ্রলাল মিত্র, ১৭৭৯ (প্রথম পারা, সাম্প্রদায়িক বিদ্বেষ প্রসূত ত্রুটিপূর্ণ অনুবাদ)
মওলানা আমিরুদ্দীন বসুনিয়া ,১৮০৮ (আমপারা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A7%81%E0%A6%B0%E0%A6%86%E0%A6%A8%E0%A7%87%E0%A6%B0%20%E0%A6%85%E0%A6%A8%E0%A7%81%E0%A6%AC%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B0%20%E0%A6%A4%E0%A6%BE%E0%A6%B2%E0%A6%BF%E0%A6%95%E0%A6%BE
- **Revision/Version:** 2025-12-14T17:59:24Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 65. QA-STAGE-95ee0967c145

- **Topic ID:** T33
- **Subtopic:** Festivals (Pohela Boishakh, etc.)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** পহেলা
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** পহেলা কী?
- **Answer:** পহেলা ফাল্গুন বা পয়লা ফাল্গুন বাংলা পঞ্জিকার একাদশতম মাস ফাল্গুনের প্রথম দিন ও বসন্তের প্রথম দিন।
- **Supporting Evidence:** পহেলা ফাল্গুন বা পয়লা ফাল্গুন বাংলা পঞ্জিকার একাদশতম মাস ফাল্গুনের প্রথম দিন ও বসন্তের প্রথম দিন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A6%B9%E0%A7%87%E0%A6%B2%E0%A6%BE%20%E0%A6%AB%E0%A6%BE%E0%A6%B2%E0%A7%8D%E0%A6%97%E0%A7%81%E0%A6%A8
- **Revision/Version:** 2026-04-06T19:46:22Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 66. QA-STAGE-8c0b1acfe6b6

- **Topic ID:** T33
- **Subtopic:** Festivals (Pohela Boishakh, etc.)
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাংলাদেশী
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলাদেশী কী?
- **Answer:** বাংলাদেশী বর্ষপঞ্জি (বাংলা সাল, এছাড়াও বাংলা বছর নামে পরিচিত) গ্রেগরীয় ক্যালেণ্ডার এবং ইসলামী ক্যালেণ্ডারের পাশাপাশি বাংলাদেশে ব্যবহৃত একটি সরকারি ক্যালেণ্ডার।
- **Supporting Evidence:** বাংলাদেশী বর্ষপঞ্জি (বাংলা সাল, এছাড়াও বাংলা বছর নামে পরিচিত) গ্রেগরীয় ক্যালেণ্ডার এবং ইসলামী ক্যালেণ্ডারের পাশাপাশি বাংলাদেশে ব্যবহৃত একটি সরকারি ক্যালেণ্ডার।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%80%20%E0%A6%AC%E0%A6%B0%E0%A7%8D%E0%A6%B7%E0%A6%AA%E0%A6%9E%E0%A7%8D%E0%A6%9C%E0%A6%BF
- **Revision/Version:** 2026-10-31T06:02:39Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 67. QA-STAGE-e14fbd23140d

- **Topic ID:** T34
- **Subtopic:** Islam in Bangladesh
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** হিন্দুধর্ম
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** হিন্দুধর্ম কী?
- **Answer:** হিন্দুধর্ম নেদারল্যান্ডসের একটি সংখ্যালঘু ধর্ম, যা ২০১৯ সালে মোট জনসংখ্যার প্রায় ১.০% প্রতিনিধিত্ব করে।
- **Supporting Evidence:** হিন্দুধর্ম নেদারল্যান্ডসের একটি সংখ্যালঘু ধর্ম, যা ২০১৯ সালে মোট জনসংখ্যার প্রায় ১.০% প্রতিনিধিত্ব করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A8%E0%A7%87%E0%A6%A6%E0%A6%BE%E0%A6%B0%E0%A6%B2%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%A8%E0%A7%8D%E0%A6%A1%E0%A6%B8%E0%A7%87%20%E0%A6%B9%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%81%E0%A6%A7%E0%A6%B0%E0%A7%8D%E0%A6%AE
- **Revision/Version:** 2026-11-16T00:58:09Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 68. QA-STAGE-704cd6f8ecea

- **Topic ID:** T34
- **Subtopic:** Islam in Bangladesh
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** হিন্দুধর্ম
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** হিন্দুধর্ম কী?
- **Answer:** হিন্দুধর্ম ও বৌদ্ধধর্মের মধ্যে উত্তর ভারতের গাঙ্গেয় সংস্কৃতির সাধারণ মিল রয়েছে, যা দ্বিতীয় নগরায়নের সময় ৫০০ খ্রিস্টপূর্ব অব্দের সময় সংঘটিত হয়।
- **Supporting Evidence:** হিন্দুধর্ম ও বৌদ্ধধর্মের মধ্যে উত্তর ভারতের গাঙ্গেয় সংস্কৃতির সাধারণ মিল রয়েছে, যা দ্বিতীয় নগরায়নের সময় ৫০০ খ্রিস্টপূর্ব অব্দের সময় সংঘটিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B9%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%81%E0%A6%A7%E0%A6%B0%E0%A7%8D%E0%A6%AE%20%E0%A6%93%20%E0%A6%AC%E0%A7%8C%E0%A6%A6%E0%A7%8D%E0%A6%A7%E0%A6%A7%E0%A6%B0%E0%A7%8D%E0%A6%AE
- **Revision/Version:** 2026-09-13T02:08:29Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 69. QA-STAGE-ea74aef886f2

- **Topic ID:** T35
- **Subtopic:** Family structure
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** অলাভজনক
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** অলাভজনক কী?
- **Answer:** অলাভজনক সংগঠন (এনপিও, এছাড়াও অ-ব্যবসায়িক সত্তা হিসাবে পরিচিত) হলো একটি সংগঠন যা উদ্দেশ্য বা লক্ষ্য অর্জন করতে সংগঠনের পরিচালক (বা সমতূল্য) কর্তৃক লাভ বা লভ্যাংশ হিসেবে উদ্বৃত্ত আয় বিতরণের পাশাপাশি উদ্বৃত্ত আয় ব্যবহার করে থাকে।
- **Supporting Evidence:** অলাভজনক সংগঠন (এনপিও, এছাড়াও অ-ব্যবসায়িক সত্তা হিসাবে পরিচিত) হলো একটি সংগঠন যা উদ্দেশ্য বা লক্ষ্য অর্জন করতে সংগঠনের পরিচালক (বা সমতূল্য) কর্তৃক লাভ বা লভ্যাংশ হিসেবে উদ্বৃত্ত আয় বিতরণের পাশাপাশি উদ্বৃত্ত আয় ব্যবহার করে থাকে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%85%E0%A6%B2%E0%A6%BE%E0%A6%AD%E0%A6%9C%E0%A6%A8%E0%A6%95%20%E0%A6%B8%E0%A6%82%E0%A6%97%E0%A6%A0%E0%A6%A8
- **Revision/Version:** 2026-04-29T14:10:00Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 70. QA-STAGE-2bd7d581cea5

- **Topic ID:** T35
- **Subtopic:** Family structure
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** হেদায়েতুল্লাহ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** হেদায়েতুল্লাহ কী?
- **Answer:** হেদায়েতুল্লাহ আল মামুন এনডিসি বাংলাদেশ সিভিল সার্ভিসের একজন অবসরপ্রাপ্ত কর্মকর্তা।
- **Supporting Evidence:** হেদায়েতুল্লাহ আল মামুন এনডিসি বাংলাদেশ সিভিল সার্ভিসের একজন অবসরপ্রাপ্ত কর্মকর্তা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B9%E0%A7%87%E0%A6%A6%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A7%87%E0%A6%A4%E0%A7%81%E0%A6%B2%E0%A7%8D%E0%A6%B2%E0%A6%BE%E0%A6%B9%20%E0%A6%86%E0%A6%B2%20%E0%A6%AE%E0%A6%BE%E0%A6%AE%E0%A7%81%E0%A6%A8
- **Revision/Version:** 2026-12-02T10:33:14Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 71. QA-STAGE-607fa7469e32

- **Topic ID:** T36
- **Subtopic:** Women's rights
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** প্রতিবন্ধী
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** প্রতিবন্ধী কী?
- **Answer:** প্রতিবন্ধী অধিকার আন্দোলন একটি বিশ্বব্যাপী সামাজিক আন্দোলন যা প্রতিবন্ধী সকল মানুষের জন্য সমান সুযোগ এবং সমান অধিকার নিশ্চিত করতে চায়।
- **Supporting Evidence:** প্রতিবন্ধী অধিকার আন্দোলন একটি বিশ্বব্যাপী সামাজিক আন্দোলন যা প্রতিবন্ধী সকল মানুষের জন্য সমান সুযোগ এবং সমান অধিকার নিশ্চিত করতে চায়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%A4%E0%A6%BF%E0%A6%AC%E0%A6%A8%E0%A7%8D%E0%A6%A7%E0%A7%80%20%E0%A6%85%E0%A6%A7%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%B0%20%E0%A6%86%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8B%E0%A6%B2%E0%A6%A8
- **Revision/Version:** 2026-11-25T18:22:08Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 72. QA-STAGE-b5eeec6b8e10

- **Topic ID:** T36
- **Subtopic:** Women's rights
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** নিধি
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** নিধি কী?
- **Answer:** নিধি গোয়েল (জন্ম: ২১শে সেপ্টেম্বর ১৯৮৫) একজন ভারতীয় প্রতিবন্ধী এবং লিঙ্গ অধিকার কর্মী।
- **Supporting Evidence:** নিধি গোয়েল (জন্ম: ২১শে সেপ্টেম্বর ১৯৮৫) একজন ভারতীয় প্রতিবন্ধী এবং লিঙ্গ অধিকার কর্মী।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A8%E0%A6%BF%E0%A6%A7%E0%A6%BF%20%E0%A6%97%E0%A7%8B%E0%A6%AF%E0%A6%BC%E0%A7%87%E0%A6%B2
- **Revision/Version:** 2025-12-15T07:16:00Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 73. QA-STAGE-94f60a1ffc1c

- **Topic ID:** T37
- **Subtopic:** Tourist destinations
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** সুন্দরবন
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** সুন্দরবন কী?
- **Answer:** সুন্দরবন এক্সপ্রেস (ট্রেন নম্বর ৭২৫/৭২৬) খুলনা এবং ঢাকা শহরের মাঝে চলাচলকারী একটি আন্তঃনগর ট্রেন।
- **Supporting Evidence:** সুন্দরবন এক্সপ্রেস (ট্রেন নম্বর ৭২৫/৭২৬) খুলনা এবং ঢাকা শহরের মাঝে চলাচলকারী একটি আন্তঃনগর ট্রেন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%81%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A6%B0%E0%A6%AC%E0%A6%A8%20%E0%A6%8F%E0%A6%95%E0%A7%8D%E0%A6%B8%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A7%87%E0%A6%B8
- **Revision/Version:** 2026-09-03T15:27:57Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 74. QA-STAGE-c08cbc7eb595

- **Topic ID:** T37
- **Subtopic:** Tourist destinations
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** সুন্দরবন
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** সুন্দরবন কী?
- **Answer:** সুন্দরবন বায়োস্ফিয়ার রিজার্ভ বা সুন্দরবন জীবমণ্ডল সংরক্ষণ হল ভারতের পশ্চিমবঙ্গ রাজ্যের একটি বায়োস্ফিয়ার রিজার্ভ, যা ইউনেস্কোর ম্যান অ্যান্ড দ্য বায়োস্ফিয়ার (এমএবি) কর্মসূচির তালিকার অন্তর্ভুক্ত রয়েছে।
- **Supporting Evidence:** সুন্দরবন বায়োস্ফিয়ার রিজার্ভ বা সুন্দরবন জীবমণ্ডল সংরক্ষণ হল ভারতের পশ্চিমবঙ্গ রাজ্যের একটি বায়োস্ফিয়ার রিজার্ভ, যা ইউনেস্কোর ম্যান অ্যান্ড দ্য বায়োস্ফিয়ার (এমএবি) কর্মসূচির তালিকার অন্তর্ভুক্ত রয়েছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%81%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A6%B0%E0%A6%AC%E0%A6%A8%20%E0%A6%9C%E0%A7%80%E0%A6%AC%E0%A6%AE%E0%A6%A3%E0%A7%8D%E0%A6%A1%E0%A6%B2%20%E0%A6%B8%E0%A6%82%E0%A6%B0%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A6%A3
- **Revision/Version:** 2026-11-21T09:51:11Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 75. QA-STAGE-a7c01519d647

- **Topic ID:** T38
- **Subtopic:** Road transport
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ওসমানী
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ওসমানী কী?
- **Answer:** ওসমানী আন্তর্জাতিক বিমানবন্দর (আইএটিএ: ZYL, আইসিএও: VGSY) বাংলাদেশের একটি অন্যতম প্রধান এবং তৃতীয় বৃহত্তম আন্তর্জাতিক বিমানবন্দর।
- **Supporting Evidence:** ওসমানী আন্তর্জাতিক বিমানবন্দর (আইএটিএ: ZYL, আইসিএও: VGSY) বাংলাদেশের একটি অন্যতম প্রধান এবং তৃতীয় বৃহত্তম আন্তর্জাতিক বিমানবন্দর।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%93%E0%A6%B8%E0%A6%AE%E0%A6%BE%E0%A6%A8%E0%A7%80%20%E0%A6%86%E0%A6%A8%E0%A7%8D%E0%A6%A4%E0%A6%B0%E0%A7%8D%E0%A6%9C%E0%A6%BE%E0%A6%A4%E0%A6%BF%E0%A6%95%20%E0%A6%AC%E0%A6%BF%E0%A6%AE%E0%A6%BE%E0%A6%A8%E0%A6%AC%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A6%B0
- **Revision/Version:** 2026-10-21T17:24:27Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.91 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 76. QA-STAGE-8cdee72bea34

- **Topic ID:** T38
- **Subtopic:** Road transport
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** কুয়াংচৌ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** কুয়াংচৌ কী?
- **Answer:** কুয়াংচৌ শহরের এর পরিবহন ব্যবস্থা বিশ্বের উন্নতমানের পরিবহন ব্যবস্থা যুক্ত শহর গুলির মধ্যে একটি।
- **Supporting Evidence:** কুয়াংচৌ শহরের এর পরিবহন ব্যবস্থা বিশ্বের উন্নতমানের পরিবহন ব্যবস্থা যুক্ত শহর গুলির মধ্যে একটি।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A7%81%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%82%E0%A6%9A%E0%A7%8C%20%E0%A6%B6%E0%A6%B9%E0%A6%B0%E0%A7%87%E0%A6%B0%20%E0%A6%AA%E0%A6%B0%E0%A6%BF%E0%A6%AC%E0%A6%B9%E0%A6%A8%20%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%AC%E0%A6%B8%E0%A7%8D%E0%A6%A5%E0%A6%BE
- **Revision/Version:** 2022-07-10T17:07:35Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 77. QA-STAGE-4c1c38eb35f0

- **Topic ID:** T39
- **Subtopic:** Land ownership & deeds
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ইসলামী
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ইসলামী কী?
- **Answer:** ইসলামী অর্থনীতির আধুনিক রূপায়ণ আবুল ফাতাহ মুহাম্মদ ইয়াহইয়ার রচিত ইসলামি অর্থনীতি বিষয়ক একটি বই।
- **Supporting Evidence:** ইসলামী অর্থনীতির আধুনিক রূপায়ণ আবুল ফাতাহ মুহাম্মদ ইয়াহইয়ার রচিত ইসলামি অর্থনীতি বিষয়ক একটি বই।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%87%E0%A6%B8%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%80%20%E0%A6%85%E0%A6%B0%E0%A7%8D%E0%A6%A5%E0%A6%A8%E0%A7%80%E0%A6%A4%E0%A6%BF%E0%A6%B0%20%E0%A6%86%E0%A6%A7%E0%A7%81%E0%A6%A8%E0%A6%BF%E0%A6%95%20%E0%A6%B0%E0%A7%82%E0%A6%AA%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A6%A3
- **Revision/Version:** 2026-08-20T15:23:40Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 78. QA-STAGE-9e02ffd8c5cc

- **Topic ID:** T39
- **Subtopic:** Land ownership & deeds
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বি
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বি কী?
- **Answer:** বি এস জরিপ (BS জরিপ) বাংলাদেশের একটি আধুনিক ভূমি জরিপ পদ্ধতি, যার পূর্ণরূপ হলো বাংলাদেশ সার্ভে।
- **Supporting Evidence:** বি এস জরিপ (BS জরিপ) বাংলাদেশের একটি আধুনিক ভূমি জরিপ পদ্ধতি, যার পূর্ণরূপ হলো বাংলাদেশ সার্ভে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BF%20%E0%A6%8F%E0%A6%B8%20%E0%A6%9C%E0%A6%B0%E0%A6%BF%E0%A6%AA
- **Revision/Version:** 2026-05-30T19:43:30Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.96 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 79. QA-STAGE-ced6aa42d733

- **Topic ID:** T40
- **Subtopic:** Electricity generation
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বিদ্যুৎ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বিদ্যুৎ কী?
- **Answer:** বিদ্যুৎ দেব সিং জামওয়াল (হিন্দী: विद्युत देव सिंह जामवाल ৱিদ্যুত দেৱ সিংহ জামৱাল, জন্ম: ১০ ডিসেম্বর ১৯৮০) একজন ভারতীয় অভিনেতা, মার্শাল আর্টিস্ট এবং চলচ্চিত্র প্রযোজক।
- **Supporting Evidence:** বিদ্যুৎ দেব সিং জামওয়াল (হিন্দী: विद्युत देव सिंह जामवाल ৱিদ্যুত দেৱ সিংহ জামৱাল, জন্ম: ১০ ডিসেম্বর ১৯৮০) একজন ভারতীয় অভিনেতা, মার্শাল আর্টিস্ট এবং চলচ্চিত্র প্রযোজক।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%8D%E0%A6%AF%E0%A7%81%E0%A7%8E%20%E0%A6%9C%E0%A6%BE%E0%A6%AE%E0%A6%93%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%B2
- **Revision/Version:** 2026-11-18T12:00:04Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.85 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 80. QA-STAGE-f4b8edd9ab6a

- **Topic ID:** T40
- **Subtopic:** Electricity generation
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** হিন্দুস্তান
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** হিন্দুস্তান কী?
- **Answer:** হিন্দুস্তান পেট্রোলিয়াম কর্পোরেশন লিমিটেড (এইচপিসিএল) একটি সরকারি খাতের ভারতীয় খনিজ তেল ও গ্যাস সংস্থা।
- **Supporting Evidence:** হিন্দুস্তান পেট্রোলিয়াম কর্পোরেশন লিমিটেড (এইচপিসিএল) একটি সরকারি খাতের ভারতীয় খনিজ তেল ও গ্যাস সংস্থা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B9%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%81%E0%A6%B8%E0%A7%8D%E0%A6%A4%E0%A6%BE%E0%A6%A8%20%E0%A6%AA%E0%A7%87%E0%A6%9F%E0%A7%8D%E0%A6%B0%E0%A7%8B%E0%A6%B2%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%AE
- **Revision/Version:** 2026-12-12T11:42:37Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 81. QA-STAGE-5440b625a69f

- **Topic ID:** T41
- **Subtopic:** Drinking water
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** কোমল
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** কোমল কী?
- **Answer:** কোমল পানীয় (ইংরেজি: soft drink) হচ্ছে এক প্রকার মাদকবিহীন তরল পানীয়বিশেষ।
- **Supporting Evidence:** কোমল পানীয় (ইংরেজি: soft drink) হচ্ছে এক প্রকার মাদকবিহীন তরল পানীয়বিশেষ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A7%8B%E0%A6%AE%E0%A6%B2%20%E0%A6%AA%E0%A6%BE%E0%A6%A8%E0%A7%80%E0%A6%AF%E0%A6%BC
- **Revision/Version:** 2026-12-09T04:46:18Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.79 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 82. QA-STAGE-97caeb600dd7

- **Topic ID:** T41
- **Subtopic:** Drinking water
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** প্লাস্টিক
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** প্লাস্টিক কী?
- **Answer:** প্লাস্টিক ডিসক্লোজার প্রজেক্ট (পিডিপি) হল এমন একটি প্রকল্প যা পণ্য ও মোড়কজাতকরণে প্লাস্টিকের ব্যবহার বৃদ্ধির পরিবেশগত প্রভাব হ্রাসে কাজ করে।
- **Supporting Evidence:** প্লাস্টিক ডিসক্লোজার প্রজেক্ট (পিডিপি) হল এমন একটি প্রকল্প যা পণ্য ও মোড়কজাতকরণে প্লাস্টিকের ব্যবহার বৃদ্ধির পরিবেশগত প্রভাব হ্রাসে কাজ করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A7%8D%E0%A6%B2%E0%A6%BE%E0%A6%B8%E0%A7%8D%E0%A6%9F%E0%A6%BF%E0%A6%95%20%E0%A6%A1%E0%A6%BF%E0%A6%B8%E0%A6%95%E0%A7%8D%E0%A6%B2%E0%A7%8B%E0%A6%9C%E0%A6%BE%E0%A6%B0%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%9C%E0%A7%87%E0%A6%95%E0%A7%8D%E0%A6%9F
- **Revision/Version:** 2026-11-17T02:11:46Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 83. QA-STAGE-a3d96182a975

- **Topic ID:** T42
- **Subtopic:** Forests & wildlife
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বায়ুদূষণ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বায়ুদূষণ কী?
- **Answer:** বায়ুদূষণ মানে হলো বায়ুতে এমন পদার্থ থাকা, যা মানুষ, অন্য জীবিত প্রাণী বা পরিবেশের ক্ষতি করে।
- **Supporting Evidence:** বায়ুদূষণ মানে হলো বায়ুতে এমন পদার্থ থাকা, যা মানুষ, অন্য জীবিত প্রাণী বা পরিবেশের ক্ষতি করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A7%81%E0%A6%A6%E0%A7%82%E0%A6%B7%E0%A6%A3
- **Revision/Version:** 2026-11-18T06:17:16Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 84. QA-STAGE-6ee28f6ace88

- **Topic ID:** T42
- **Subtopic:** Forests & wildlife
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** একটি
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** একটি কী?
- **Answer:** একটি পোষা প্রাণী বা সঙ্গী প্রাণী হলো এমন একটি প্রাণী, যাকে মূলত মানুষের সঙ্গ দেওয়ার জন্য পালন করা হয়; কর্মজীবী প্রাণী, গবাদি পশু বা পরীক্ষাগার প্রাণী হিসেবে নয়।
- **Supporting Evidence:** একটি পোষা প্রাণী বা সঙ্গী প্রাণী হলো এমন একটি প্রাণী, যাকে মূলত মানুষের সঙ্গ দেওয়ার জন্য পালন করা হয়; কর্মজীবী প্রাণী, গবাদি পশু বা পরীক্ষাগার প্রাণী হিসেবে নয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A7%8B%E0%A6%B7%E0%A6%BE%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%BE%E0%A6%A3%E0%A7%80
- **Revision/Version:** 2026-12-05T05:38:26Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 85. QA-STAGE-799ead18b700

- **Topic ID:** T43
- **Subtopic:** Cyclones & storms
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** হরগৌরী
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** হরগৌরী কী?
- **Answer:** হরগৌরী বা গঙ্গাযমুনা বাঙালি হিন্দু রন্ধনশৈলীর অন্তর্গত একটি ঐতিহ্যবাহী মাছের পদ যেখানে মাছের এক পাশটা হয় ঝাল ও অন্য পাশটা টক।
- **Supporting Evidence:** হরগৌরী বা গঙ্গাযমুনা বাঙালি হিন্দু রন্ধনশৈলীর অন্তর্গত একটি ঐতিহ্যবাহী মাছের পদ যেখানে মাছের এক পাশটা হয় ঝাল ও অন্য পাশটা টক।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B9%E0%A6%B0%E0%A6%97%E0%A7%8C%E0%A6%B0%E0%A7%80
- **Revision/Version:** 2026-01-07T05:24:15Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 86. QA-STAGE-e302d9b022db

- **Topic ID:** T43
- **Subtopic:** Cyclones & storms
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** রূপসা
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** রূপসা কী?
- **Answer:** রূপসা নদীর বাঁকে (ইংরেজি: Quiet Flows The River Rupsa) ২০২০ সালের একটি ঐতিহাসিক প্রেক্ষাপটসংশ্লিষ্ট জীবন কাহিনি ভিত্তিক বাংলাদেশি পূর্ণদৈর্ঘ্য চলচ্চিত্র।
- **Supporting Evidence:** রূপসা নদীর বাঁকে (ইংরেজি: Quiet Flows The River Rupsa) ২০২০ সালের একটি ঐতিহাসিক প্রেক্ষাপটসংশ্লিষ্ট জীবন কাহিনি ভিত্তিক বাংলাদেশি পূর্ণদৈর্ঘ্য চলচ্চিত্র।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B0%E0%A7%82%E0%A6%AA%E0%A6%B8%E0%A6%BE%20%E0%A6%A8%E0%A6%A6%E0%A7%80%E0%A6%B0%20%E0%A6%AC%E0%A6%BE%E0%A6%81%E0%A6%95%E0%A7%87
- **Revision/Version:** 2026-11-22T13:12:49Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.72 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 87. QA-STAGE-2d6700a689bf

- **Topic ID:** T44
- **Subtopic:** Basic computer skills
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** আমেরিকান
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** আমেরিকান কী?
- **Answer:** আমেরিকান ভিডিও গেম কোম্পানি রোবলক্স কর্পোরেশন পরিচালিত মাল্টিপ্লেয়ার গেম প্ল্যাটফর্ম রোবলক্সে শিশুদের নিরাপত্তা নিয়ে ব্যাপক বিতর্ক ও সমালোচনা রয়েছে।
- **Supporting Evidence:** আমেরিকান ভিডিও গেম কোম্পানি রোবলক্স কর্পোরেশন পরিচালিত মাল্টিপ্লেয়ার গেম প্ল্যাটফর্ম রোবলক্সে শিশুদের নিরাপত্তা নিয়ে ব্যাপক বিতর্ক ও সমালোচনা রয়েছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B0%E0%A7%8B%E0%A6%AC%E0%A6%B2%E0%A6%95%E0%A7%8D%E0%A6%B8%E0%A7%87%20%E0%A6%B6%E0%A6%BF%E0%A6%B6%E0%A7%81%20%E0%A6%A8%E0%A6%BF%E0%A6%B0%E0%A6%BE%E0%A6%AA%E0%A6%A4%E0%A7%8D%E0%A6%A4%E0%A6%BE
- **Revision/Version:** 2026-12-12T10:03:19Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 88. QA-STAGE-404bf3b87292

- **Topic ID:** T44
- **Subtopic:** Basic computer skills
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বিশ্ব
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বিশ্ব কী?
- **Answer:** বিশ্ব কম্পিউটার সাক্ষরতা দিবস হলো কম্পিউটার সাক্ষরতা প্রচার এবং সকলের জন্য কম্পিউটার ব্যবহার সহজলভ্য করার লক্ষ্যে পালিত একটি দিবস।
- **Supporting Evidence:** বিশ্ব কম্পিউটার সাক্ষরতা দিবস হলো কম্পিউটার সাক্ষরতা প্রচার এবং সকলের জন্য কম্পিউটার ব্যবহার সহজলভ্য করার লক্ষ্যে পালিত একটি দিবস।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BF%E0%A6%B6%E0%A7%8D%E0%A6%AC%20%E0%A6%95%E0%A6%AE%E0%A7%8D%E0%A6%AA%E0%A6%BF%E0%A6%89%E0%A6%9F%E0%A6%BE%E0%A6%B0%20%E0%A6%B8%E0%A6%BE%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A6%B0%E0%A6%A4%E0%A6%BE%20%E0%A6%A6%E0%A6%BF%E0%A6%AC%E0%A6%B8
- **Revision/Version:** 2026-10-31T22:22:01Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 89. QA-STAGE-201ac40e2ec8

- **Topic ID:** T45
- **Subtopic:** Online fraud & scams
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** তথ্য
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** তথ্য কী?
- **Answer:** তথ্য গোপনীয়তা দিবস (ইউরোপে তথ্য সুরক্ষা দিবস হিসাবে পরিচিত) একটি আন্তর্জাতিক দিবস যা প্রতি বছর ২৮ শে জানুয়ারি পালন করা হয়।
- **Supporting Evidence:** তথ্য গোপনীয়তা দিবস (ইউরোপে তথ্য সুরক্ষা দিবস হিসাবে পরিচিত) একটি আন্তর্জাতিক দিবস যা প্রতি বছর ২৮ শে জানুয়ারি পালন করা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A4%E0%A6%A5%E0%A7%8D%E0%A6%AF%20%E0%A6%97%E0%A7%8B%E0%A6%AA%E0%A6%A8%E0%A7%80%E0%A6%AF%E0%A6%BC%E0%A6%A4%E0%A6%BE%20%E0%A6%A6%E0%A6%BF%E0%A6%AC%E0%A6%B8
- **Revision/Version:** 2025-05-30T16:46:05Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 90. QA-STAGE-f8d65ec8d7ae

- **Topic ID:** T45
- **Subtopic:** Online fraud & scams
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** তথ্য
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** তথ্য কী?
- **Answer:** তথ্য গোপণীয়তা বা ডাটা গোপণীয়তা বা ডাটা সুরক্ষা হল ডাটা, প্রযুক্তি, জনগণের গোপনীয়তার প্রত্যাশা এবং আইন সংক্রান্ত ও রাজনৈতিক বিষয়াদির সংগ্রহ এবং বিতরণের মধ্যকার সম্পর্ক।
- **Supporting Evidence:** তথ্য গোপণীয়তা বা ডাটা গোপণীয়তা বা ডাটা সুরক্ষা হল ডাটা, প্রযুক্তি, জনগণের গোপনীয়তার প্রত্যাশা এবং আইন সংক্রান্ত ও রাজনৈতিক বিষয়াদির সংগ্রহ এবং বিতরণের মধ্যকার সম্পর্ক।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A4%E0%A6%A5%E0%A7%8D%E0%A6%AF%20%E0%A6%97%E0%A7%8B%E0%A6%AA%E0%A6%A8%E0%A7%80%E0%A6%AF%E0%A6%BC%E0%A6%A4%E0%A6%BE
- **Revision/Version:** 2026-12-12T07:47:17Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 91. QA-STAGE-6ec74cd8a63b

- **Topic ID:** T46
- **Subtopic:** Software industry
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** উৎপাদনী
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** উৎপাদনী কী?
- **Answer:** উৎপাদনী কৃত্রিম বুদ্ধিমত্তা (উকৃবু) বা জেনারেটিভ আর্টিফিশিয়াল ইন্টেলিজেন্স (ইংরেজি: Generative artificial intelligence, generative AI, GenAI বা GAI) বলতে এমন এক ধরনের কৃত্রিম বুদ্ধিমত্তাকে বোঝায় যেটি উৎপাদনী প্রতিমান ব্যবহার করে পাঠ্যবস্তু (টেক্সট), চিত্র ও অন্যান্য সম্প্রচারযোগ্য বিষয়বস্তু (মিডিয়া) উৎপাদন করার সামর্থ্য রাখে।
- **Supporting Evidence:** উৎপাদনী কৃত্রিম বুদ্ধিমত্তা (উকৃবু) বা জেনারেটিভ আর্টিফিশিয়াল ইন্টেলিজেন্স (ইংরেজি: Generative artificial intelligence, generative AI, GenAI বা GAI) বলতে এমন এক ধরনের কৃত্রিম বুদ্ধিমত্তাকে বোঝায় যেটি উৎপাদনী প্রতিমান ব্যবহার করে পাঠ্যবস্তু (টেক্সট), চিত্র ও অন্যান্য সম্প্রচারযোগ্য বিষয়বস্তু (মিডি…
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%89%E0%A7%8E%E0%A6%AA%E0%A6%BE%E0%A6%A6%E0%A6%A8%E0%A7%80%20%E0%A6%95%E0%A7%83%E0%A6%A4%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%AE%20%E0%A6%AC%E0%A7%81%E0%A6%A6%E0%A7%8D%E0%A6%A7%E0%A6%BF%E0%A6%AE%E0%A6%A4%E0%A7%8D%E0%A6%A4%E0%A6%BE
- **Revision/Version:** 2026-04-20T09:58:36Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.73 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 92. QA-STAGE-cf331f9b7854

- **Topic ID:** T46
- **Subtopic:** Software industry
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** কম্পিউটিং
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** কম্পিউটিং কী?
- **Answer:** কম্পিউটিং মেশিনারি অ্যান্ড ইনটেলিজেন্স  ("পরিগণনীয় যন্ত্রপাতি ও বুদ্ধিমত্তা") হলো কৃত্রিম বুদ্ধিমত্তার বিষয়ের উপর লিখিত অ্যালান টুরিং-এর একটি গবেষণাপত্র।
- **Supporting Evidence:** কম্পিউটিং মেশিনারি অ্যান্ড ইনটেলিজেন্স  ("পরিগণনীয় যন্ত্রপাতি ও বুদ্ধিমত্তা") হলো কৃত্রিম বুদ্ধিমত্তার বিষয়ের উপর লিখিত অ্যালান টুরিং-এর একটি গবেষণাপত্র।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A6%AE%E0%A7%8D%E0%A6%AA%E0%A6%BF%E0%A6%89%E0%A6%9F%E0%A6%BF%E0%A6%82%20%E0%A6%AE%E0%A7%87%E0%A6%B6%E0%A6%BF%E0%A6%A8%E0%A6%BE%E0%A6%B0%E0%A6%BF%20%E0%A6%85%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%A8%E0%A7%8D%E0%A6%A1%20%E0%A6%87%E0%A6%A8%E0%A6%9F%E0%A7%87%E0%A6%B2%E0%A6%BF%E0%A6%9C%E0%A7%87%E0%A6%A8%E0%A7%8D%E0%A6%B8
- **Revision/Version:** 2025-08-24T03:59:50Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 93. QA-STAGE-e872e27af140

- **Topic ID:** T48
- **Subtopic:** Basic science
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** সংজ্ঞানাত্মক
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** সংজ্ঞানাত্মক কী?
- **Answer:** সংজ্ঞানাত্মক বিজ্ঞান (ইংরেজি: Cognitive science) হচ্ছে মন, মস্তিষ্ক ও বুদ্ধি (intelligence) সংক্রান্ত বৈজ্ঞানিক গবেষণা।
- **Supporting Evidence:** সংজ্ঞানাত্মক বিজ্ঞান (ইংরেজি: Cognitive science) হচ্ছে মন, মস্তিষ্ক ও বুদ্ধি (intelligence) সংক্রান্ত বৈজ্ঞানিক গবেষণা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A6%82%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%A8%E0%A6%BE%E0%A6%A4%E0%A7%8D%E0%A6%AE%E0%A6%95%20%E0%A6%AC%E0%A6%BF%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%A8
- **Revision/Version:** 2023-07-03T23:48:09Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.60 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 94. QA-STAGE-7aafc7297731

- **Topic ID:** T48
- **Subtopic:** Basic science
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** বাংলাদেশ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** বাংলাদেশ কী?
- **Answer:** বাংলাদেশ বিজ্ঞান একাডেমী হলো বাংলাদেশের বিজ্ঞানী ও প্রযুক্তিবিদদের একটি জাতীয় ফোরাম যা ১৯৭৩ সালে প্রতিষ্ঠিত হয়।
- **Supporting Evidence:** বাংলাদেশ বিজ্ঞান একাডেমী হলো বাংলাদেশের বিজ্ঞানী ও প্রযুক্তিবিদদের একটি জাতীয় ফোরাম যা ১৯৭৩ সালে প্রতিষ্ঠিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%20%E0%A6%AC%E0%A6%BF%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%A8%20%E0%A6%8F%E0%A6%95%E0%A6%BE%E0%A6%A1%E0%A7%87%E0%A6%AE%E0%A6%BF
- **Revision/Version:** 2026-10-25T17:50:09Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 95. QA-STAGE-e842818136bc

- **Topic ID:** T49
- **Subtopic:** Cricket
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** লিস্ট
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** লিস্ট কী?
- **Answer:** লিস্ট এ ক্রিকেট হল সীমিতসংখ্যক ওভারের (একদিনের) ক্রিকেট খেলা।
- **Supporting Evidence:** লিস্ট এ ক্রিকেট হল সীমিতসংখ্যক ওভারের (একদিনের) ক্রিকেট খেলা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B2%E0%A6%BF%E0%A6%B8%E0%A7%8D%E0%A6%9F%20%E0%A6%8F%20%E0%A6%95%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%95%E0%A7%87%E0%A6%9F
- **Revision/Version:** 2023-07-05T13:19:34Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 96. QA-STAGE-0762baa2e1f8

- **Topic ID:** T49
- **Subtopic:** Cricket
- **Subtopic mapping:** uncertain
- **Question type:** general
- **Question subject:** ভারতীয়
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** ভারতীয় কী?
- **Answer:** ভারতীয় ক্রিকেট নিয়ন্ত্রণ বোর্ড বা বোর্ড অব কন্ট্রোল ফর ক্রিকেট ইন ইন্ডিয়া (বিসিসিআই) (হিন্দি: भारतीय क्रिकेट नियंत्रण बोर्ड) ভারতের সকল স্তরের ক্রিকেট পরিচালনায় জাতীয় সংস্থা।
- **Supporting Evidence:** ভারতীয় ক্রিকেট নিয়ন্ত্রণ বোর্ড বা বোর্ড অব কন্ট্রোল ফর ক্রিকেট ইন ইন্ডিয়া (বিসিসিআই) (হিন্দি: भारतीय क्रिकेट नियंत्रण बोर्ड) ভারতের সকল স্তরের ক্রিকেট পরিচালনায় জাতীয় সংস্থা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%95%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%95%E0%A7%87%E0%A6%9F%20%E0%A6%A8%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%A8%E0%A7%8D%E0%A6%A4%E0%A7%8D%E0%A6%B0%E0%A6%A3%20%E0%A6%AC%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%A1
- **Revision/Version:** 2026-12-07T15:47:02Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=0.82 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 97. QA-STAGE-0726bc35c91b

- **Topic ID:** T01
- **Subtopic:** Pakistan period (1947-1971)
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** আবদুস
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** আবদুস কী?
- **Answer:** আবদুস সালাম (২৭ নভেম্বর ১৯২৫ - ৭ এপ্রিল ১৯৫২) ছিলেন পূর্ববঙ্গের একজন বাংলা ভাষা আন্দোলনকারী যিনি পাকিস্তানের রাষ্ট্রভাষা হিসেবে মাতৃভাষা বাংলাকে স্বীকৃতির দাবিতে তৎকালীন পূর্ব পাকিস্তানে সৃষ্ট বাংলা ভাষা আন্দোলনে ১৯৫২ সালে নিহত হন।
- **Supporting Evidence:** আবদুস সালাম (২৭ নভেম্বর ১৯২৫ - ৭ এপ্রিল ১৯৫২) ছিলেন পূর্ববঙ্গের একজন বাংলা ভাষা আন্দোলনকারী যিনি পাকিস্তানের রাষ্ট্রভাষা হিসেবে মাতৃভাষা বাংলাকে স্বীকৃতির দাবিতে তৎকালীন পূর্ব পাকিস্তানে সৃষ্ট বাংলা ভাষা আন্দোলনে ১৯৫২ সালে নিহত হন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%86%E0%A6%AC%E0%A6%A6%E0%A7%81%E0%A6%B8%20%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%20%28%E0%A6%AD%E0%A6%BE%E0%A6%B7%E0%A6%BE%20%E0%A6%B6%E0%A6%B9%E0%A7%80%E0%A6%A6%29
- **Revision/Version:** 2026-12-12T00:59:24Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 98. QA-STAGE-4580ce8594a9

- **Topic ID:** T01
- **Subtopic:** Post-independence Bangladesh (1971-present)
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** একাত্তরের
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** একাত্তরের কী?
- **Answer:** একাত্তরের গণহত্যা ও মুক্তিযুদ্ধের প্রস্তুতি হলো বাংলাদেশের একমাত্র গুচ্ছ ভাস্কর্য।
- **Supporting Evidence:** একাত্তরের গণহত্যা ও মুক্তিযুদ্ধের প্রস্তুতি হলো বাংলাদেশের একমাত্র গুচ্ছ ভাস্কর্য।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%8F%E0%A6%95%E0%A6%BE%E0%A6%A4%E0%A7%8D%E0%A6%A4%E0%A6%B0%E0%A7%87%E0%A6%B0%20%E0%A6%97%E0%A6%A3%E0%A6%B9%E0%A6%A4%E0%A7%8D%E0%A6%AF%E0%A6%BE%20%E0%A6%93%20%E0%A6%AE%E0%A7%81%E0%A6%95%E0%A7%8D%E0%A6%A4%E0%A6%BF%E0%A6%AF%E0%A7%81%E0%A6%A6%E0%A7%8D%E0%A6%A7%E0%A7%87%E0%A6%B0%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%B8%E0%A7%8D%E0%A6%A4%E0%A7%81%E0%A6%A4%E0%A6%BF%20%28%E0%A6%AD%E0%A6%BE%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A6%B0%E0%A7%8D%E0%A6%AF%29
- **Revision/Version:** 2025-08-01T21:30:46Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 99. QA-STAGE-f3e976bcbd20

- **Topic ID:** T01
- **Subtopic:** Post-independence Bangladesh (1971-present)
- **Subtopic mapping:** high
- **Question type:** general
- **Question subject:** মুক্তিযুদ্ধ
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** মুক্তিযুদ্ধ কী?
- **Answer:** মুক্তিযুদ্ধ পদক বা মুক্তিযুদ্ধ পুরস্কার বাংলাদেশ সরকার কর্তৃক প্রদত্ত বেসামরিক সম্মাননা পদক।
- **Supporting Evidence:** মুক্তিযুদ্ধ পদক বা মুক্তিযুদ্ধ পুরস্কার বাংলাদেশ সরকার কর্তৃক প্রদত্ত বেসামরিক সম্মাননা পদক।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A7%81%E0%A6%95%E0%A7%8D%E0%A6%A4%E0%A6%BF%E0%A6%AF%E0%A7%81%E0%A6%A6%E0%A7%8D%E0%A6%A7%20%E0%A6%AA%E0%A6%A6%E0%A6%95
- **Revision/Version:** 2024-12-13T18:45:40Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---

### 100. QA-STAGE-7d6afbe8dc2b

- **Topic ID:** T01
- **Subtopic:** Ancient Bengal & kingdoms
- **Subtopic mapping:** medium
- **Question type:** general
- **Question subject:** সোতির
- **License status:** needs_review (generic_cc_by_sa_3_0)
- **Split:** train (excluded_from_training=False)
- **Question:** সোতির কী?
- **Answer:** সোতির যুদ্ধ ১৭৬৩ সালে বর্তমান ভারতের সোতি নামক স্থানে বাংলাে নবাব মীর কাশিম এবং ব্রিটিশ ইস্ট ইন্ডিয়া কোম্পানির মধ্যে সংঘটিত হয়।
- **Supporting Evidence:** সোতির যুদ্ধ ১৭৬৩ সালে বর্তমান ভারতের সোতি নামক স্থানে বাংলাে নবাব মীর কাশিম এবং ব্রিটিশ ইস্ট ইন্ডিয়া কোম্পানির মধ্যে সংঘটিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%8B%E0%A6%A4%E0%A6%BF%E0%A6%B0%20%E0%A6%AF%E0%A7%81%E0%A6%A6%E0%A7%8D%E0%A6%A7
- **Revision/Version:** 2023-01-04T21:55:45Z
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Semantic fit | ✅ | ok |
| Natural Bengali | ✅ | bn_ratio=1.00 |
| Completeness | ✅ | ends_with_bengali_punctuation=True |
| Evidence support | ✅ | answer_in_evidence=True |

**Overall Status:** PASS

---


## Notes

- **No source-attribution/license questions** in the training set (excluded by design).
- **No eval overlap:** candidates checked against evaluation held-out set (content_hash + split_group).
- **License:** All records carry a generic CC BY-SA 3.0 URL from Wikipedia Bengali; none are marked resolved (generic URL is insufficient for per-source license confirmation). Status: `needs_review`.
- **Generation method:** `rule_based_semantic_question_from_evidence` (replaces sentence-prefix generator).
- **Review:** automated. Text matching is NOT equated with factual accuracy.

## Checkpoint

STOP: This is a review checkpoint. Do not rebuild the full dataset until this sample is reviewed.
Existing data in /Users/mdrafiullah/bangla.ai/ is preserved and not overwritten.