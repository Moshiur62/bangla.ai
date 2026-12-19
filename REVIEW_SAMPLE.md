# BanglaBot Dataset — QA Review Sample

**Automated review — NOT human verification.** All assessments are algorithmic checks against evidence text. This sample does not constitute factual accuracy validation or expert review.

## Sample Summary

| Metric | Count |
|--------|-------|
| Total records reviewed | 99 |
| Topics covered | 48 (T50 not attempted — no search performed) |
| Splits | train (71), validation (13), test (15) |
| PASS | 78 |
| FAIL | 1 |
| UNCERTAIN | 20 |

## Assessment Criteria

| Criterion | Check Method |
|-----------|-------------|
| Relevance | Keyword overlap between question and answer (Bengali token intersection) |
| Natural Bengali | Bengali character ratio > 0.5, no mojibake/replacement characters |
| Completeness | Answer ends with Bengali punctuation (।, ॥, ?, !, …, ") |
| Evidence support | Answer prefix (first 60 chars) or key sentence found in evidence text |

**Status rules:** PASS = all 4 checks pass; UNCERTAIN = 1-2 checks fail; FAIL = 3-4 checks fail.

---

## Review Records
### 1. QA-313748bf0949

- **Topic ID:** T01
- **Split:** train
- **Question:** দেশের গৌরবোজ্জ্বল মুক্তির ইতিহাসকে জ্যামিতিক ও বিমূর্ত প্রতী সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** দেশের গৌরবোজ্জ্বল মুক্তির ইতিহাসকে জ্যামিতিক ও বিমূর্ত প্রতীকের মাধ্যমে নতুন প্রজন্মের কাছে তুলে ধরতে এটি নির্মাণ করা হয়েছে।
- **Supporting Evidence:** দেশের গৌরবোজ্জ্বল মুক্তির ইতিহাসকে জ্যামিতিক ও বিমূর্ত প্রতীকের মাধ্যমে নতুন প্রজন্মের কাছে তুলে ধরতে এটি নির্মাণ করা হয়েছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BF%E0%A6%AE%E0%A7%82%E0%A6%B0%E0%A7%8D%E0%A6%A4%20%E0%A6%AE%E0%A7%81%E0%A6%95%E0%A7%8D%E0%A6%A4%E0%A6%BF%E0%A6%AF%E0%A7%81%E0%A6%A6%E0%A7%8D%E0%A6%A7
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 2. QA-4f5f35b03b44

- **Topic ID:** T01
- **Split:** train
- **Question:** পটভূমি
১৭৬০ সালে ক্লাইভ ব্রিটেনে চলে যান। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** পটভূমি
১৭৬০ সালে ক্লাইভ ব্রিটেনে চলে যান।
- **Supporting Evidence:** পটভূমি
১৭৬০ সালে ক্লাইভ ব্রিটেনে চলে যান।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%95%E0%A7%8D%E0%A6%B8%E0%A6%BE%E0%A6%B0%E0%A7%87%E0%A6%B0%20%E0%A6%AF%E0%A7%81%E0%A6%A6%E0%A7%8D%E0%A6%A7
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 3. QA-411fd0c07403

- **Topic ID:** T02
- **Split:** test
- **Question:** আসামের বরাক উপত্যকার বাংলা ভাষা আন্দোলন ছিল আসাম সরকারের অসম সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** আসামের বরাক উপত্যকার বাংলা ভাষা আন্দোলন ছিল আসাম সরকারের অসমীয়া ভাষাকে রাজ্যের একমাত্র দাপ্তরিক ভাষা করার সিদ্ধান্তের বিরুদ্ধে প্রতিবাদ, যেহেতু ঐ অঞ্চলের জনসংখ্যার সংখ্যাগরিষ্ঠ অংশ ছিল বাংলাভাষী।
- **Supporting Evidence:** আসামের বরাক উপত্যকার বাংলা ভাষা আন্দোলন ছিল আসাম সরকারের অসমীয়া ভাষাকে রাজ্যের একমাত্র দাপ্তরিক ভাষা করার সিদ্ধান্তের বিরুদ্ধে প্রতিবাদ, যেহেতু ঐ অঞ্চলের জনসংখ্যার সংখ্যাগরিষ্ঠ অংশ ছিল বাংলাভাষী।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%B0%E0%A6%BE%E0%A6%95%20%E0%A6%89%E0%A6%AA%E0%A6%A4%E0%A7%8D%E0%A6%AF%E0%A6%95%E0%A6%BE%E0%A6%B0%20%E0%A6%AD%E0%A6%BE%E0%A6%B7%E0%A6%BE%20%E0%A6%86%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8B%E0%A6%B2%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 4. QA-f8ae19893956

- **Topic ID:** T02
- **Split:** train
- **Question:** বাংলা ভাষা আন্দোলন-এর একটি কালপঞ্জি নিম্নে লিখিত হল। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বাংলা ভাষা আন্দোলন-এর একটি কালপঞ্জি নিম্নে লিখিত হল।
- **Supporting Evidence:** বাংলা ভাষা আন্দোলন-এর একটি কালপঞ্জি নিম্নে লিখিত হল।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%20%E0%A6%AD%E0%A6%BE%E0%A6%B7%E0%A6%BE%20%E0%A6%86%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8B%E0%A6%B2%E0%A6%A8%E0%A7%87%E0%A6%B0%20%E0%A6%95%E0%A6%BE%E0%A6%B2%E0%A6%AA%E0%A6%9E%E0%A7%8D%E0%A6%9C%E0%A6%BF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 5. QA-ca73cf115a2e

- **Topic ID:** T03
- **Split:** train
- **Question:** অধ্যাপক জিমারম্যানের (১৯৫১) সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** অধ্যাপক জিমারম্যানের (১৯৫১), মতে কৃষিকাজ মানুষের এক বিশেষ ধরনের অর্থনৈতিক প্রচেষ্টা ও একটি উৎপাদনমুখী কাজ।
- **Supporting Evidence:** অধ্যাপক জিমারম্যানের (১৯৫১), মতে কৃষিকাজ মানুষের এক বিশেষ ধরনের অর্থনৈতিক প্রচেষ্টা ও একটি উৎপাদনমুখী কাজ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A7%83%E0%A6%B7%E0%A6%BF%20%E0%A6%AD%E0%A7%82%E0%A6%97%E0%A7%8B%E0%A6%B2
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 6. QA-26833adfbf7a

- **Topic ID:** T03
- **Split:** train
- **Question:** নদীটির দৈর্ঘ্য ১৮৩ কিলোমিটার সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** নদীটির দৈর্ঘ্য ১৮৩ কিলোমিটার, গড় প্রস্থ ১৪৩ মিটার এবং নদীটির প্রকৃতি সর্পিলাকার।
- **Supporting Evidence:** নদীটির দৈর্ঘ্য ১৮৩ কিলোমিটার, গড় প্রস্থ ১৪৩ মিটার এবং নদীটির প্রকৃতি সর্পিলাকার।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%99%E0%A6%BE%E0%A6%B2%E0%A6%BF%20%E0%A6%A8%E0%A6%A6%E0%A7%80
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 7. QA-86cee2d6848c

- **Topic ID:** T03
- **Split:** train
- **Question:** পদ্মা সেতু বা পদ্মা বহুমুখী সেতু হচ্ছে বাংলাদেশের পদ্মা নদীর সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** পদ্মা সেতু বা পদ্মা বহুমুখী সেতু হচ্ছে বাংলাদেশের পদ্মা নদীর উপর নির্মিত একটি বহুমুখী সড়ক ও রেল সেতু।
- **Supporting Evidence:** পদ্মা সেতু বা পদ্মা বহুমুখী সেতু হচ্ছে বাংলাদেশের পদ্মা নদীর উপর নির্মিত একটি বহুমুখী সড়ক ও রেল সেতু।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A6%A6%E0%A7%8D%E0%A6%AE%E0%A6%BE%20%E0%A6%B8%E0%A7%87%E0%A6%A4%E0%A7%81
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 8. QA-2d66f6981ff1

- **Topic ID:** T04
- **Split:** test
- **Question:** সাধারণত সংসদ নির্বাচন পরিচালনায় নির্বাচন কমিশনকে সহযোগিতা ক সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** সাধারণত সংসদ নির্বাচন পরিচালনায় নির্বাচন কমিশনকে সহযোগিতা করাই এর প্রধান কাজ হয়ে থাকে।
- **Supporting Evidence:** সাধারণত সংসদ নির্বাচন পরিচালনায় নির্বাচন কমিশনকে সহযোগিতা করাই এর প্রধান কাজ হয়ে থাকে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%87%E0%A6%B0%20%E0%A6%A4%E0%A6%A4%E0%A7%8D%E0%A6%A4%E0%A7%8D%E0%A6%AC%E0%A6%BE%E0%A6%AC%E0%A6%A7%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A6%95%20%E0%A6%B8%E0%A6%B0%E0%A6%95%E0%A6%BE%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 9. QA-d4e3859c6918

- **Topic ID:** T04
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%A4%E0%A6%A5%E0%A7%8D%E0%A6%AF%20%E0%A6%85%E0%A6%A7%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%B0%20%E0%A6%86%E0%A6%87%E0%A6%A8%2C%20%E0%A7%A8%E0%A7%A6%E0%A7%A6%E0%A7%AB%20%28%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%29।
- **Supporting Evidence:** তথ্য জানার অধিকার (আর.টি.আই.) হল ভারতীয় সংসদ দ্বারা প্রচলিত একটি আইন যা ভারতীয় নাগরিকের তথ্য জানার অধিকার সম্বন্ধে বিধিগুলি এবং তার পদ্ধতিগুলি নির্দেশ করে। এই আইনটি আগের তথ্য জানার স্বাধীনতা আইন,২০০২ এর পরিবর্ত হিসাবে পরিগণিত হয়। আর.টি.আই. আইন অনুসারে, যেকোন ভারতীয় নাগরিক কোনো "রাষ্ট্রীয় কর্তৃপক্ষ" (সরকারী সংস্থা বা "রাষ্ট্রীয় সহায়ক সংস্থা") এর কাছে তথ্য জানতে চেয়ে অনুরোধ করতে পারে, এবং তৎপরতার সঙ্গে তা  ত্রিশ দিনের মধ্যে উত্তর দেওয়া বাধ্যতামূলক। বিষয়টি যদি আবেদনকারীর জীবন এবং তাঁর স্ব...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A4%E0%A6%A5%E0%A7%8D%E0%A6%AF%20%E0%A6%85%E0%A6%A7%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%B0%20%E0%A6%86%E0%A6%87%E0%A6%A8%2C%20%E0%A7%A8%E0%A7%A6%E0%A7%A6%E0%A7%AB%20%28%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%29
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.37 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.37; evidence:no_evidence_match

---

### 10. QA-2daee8bb6a5a

- **Topic ID:** T05
- **Split:** test
- **Question:** ইউনিয়নটিতে মোট গ্রামের সংখ্যা ১৯টি ও মৌজার সংখ্যা ১৮টি। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ইউনিয়নটিতে মোট গ্রামের সংখ্যা ১৯টি ও মৌজার সংখ্যা ১৮টি।
- **Supporting Evidence:** ইউনিয়নটিতে মোট গ্রামের সংখ্যা ১৯টি ও মৌজার সংখ্যা ১৮টি।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%B0%E0%A6%AC%E0%A6%BE%E0%A6%9C%E0%A6%BE%E0%A6%B0%20%E0%A6%87%E0%A6%89%E0%A6%A8%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 11. QA-21d1ede9789b

- **Topic ID:** T05
- **Split:** validation
- **Question:** ইউনিয়নটির আয়তন ৩২.৭৭ বর্গ কিলোমিটার। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ইউনিয়নটির আয়তন ৩২.৭৭ বর্গ কিলোমিটার।
- **Supporting Evidence:** ইউনিয়নটির আয়তন ৩২.৭৭ বর্গ কিলোমিটার।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A7%E0%A6%BE%E0%A6%AE%E0%A6%B8%E0%A7%8B%E0%A6%A8%E0%A6%BE%20%E0%A6%87%E0%A6%89%E0%A6%A8%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 12. QA-4bce14a17512

- **Topic ID:** T06
- **Split:** train
- **Question:** সরকারি তোলারাম কলেজ বাংলাদেশের একটি সরকারি উচ্চ শিক্ষাপ্রতিষ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** সরকারি তোলারাম কলেজ বাংলাদেশের একটি সরকারি উচ্চ শিক্ষাপ্রতিষ্ঠান; যেটি ১৯৩৭ সালে খগেন্দ্রনাথ চক্রবর্তী কর্তৃক নারায়াণগঞ্জ উইমেন্স কলেজ হিসেবে প্রতিষ্ঠিত হয়।
- **Supporting Evidence:** সরকারি তোলারাম কলেজ বাংলাদেশের একটি সরকারি উচ্চ শিক্ষাপ্রতিষ্ঠান; যেটি ১৯৩৭ সালে খগেন্দ্রনাথ চক্রবর্তী কর্তৃক নারায়াণগঞ্জ উইমেন্স কলেজ হিসেবে প্রতিষ্ঠিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A6%B0%E0%A6%95%E0%A6%BE%E0%A6%B0%E0%A6%BF%20%E0%A6%A4%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%E0%A6%BE%E0%A6%AE%20%E0%A6%95%E0%A6%B2%E0%A7%87%E0%A6%9C
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 13. QA-f4f8fba08b5c

- **Topic ID:** T06
- **Split:** validation
- **Question:** ইতিহাস
২০০৮ সাল থেকে বাংলাদেশে বায়োমেট্রিক আইডেনটিফিকেশন বি সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ইতিহাস
২০০৮ সাল থেকে বাংলাদেশে বায়োমেট্রিক আইডেনটিফিকেশন বিদ্যমান।
- **Supporting Evidence:** ইতিহাস
২০০৮ সাল থেকে বাংলাদেশে বায়োমেট্রিক আইডেনটিফিকেশন বিদ্যমান।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%80%20%E0%A6%9C%E0%A6%BE%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%AA%E0%A6%B0%E0%A6%BF%E0%A6%9A%E0%A6%AF%E0%A6%BC%20%E0%A6%AA%E0%A6%A4%E0%A7%8D%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 14. QA-7f0e48168442

- **Topic ID:** T07
- **Split:** train
- **Question:** তিনি স্বাধীনতা সংগ্রামী এবং ইসলামি পণ্ডিত হুসাইন আহমদ মাদানি সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** তিনি স্বাধীনতা সংগ্রামী এবং ইসলামি পণ্ডিত হুসাইন আহমদ মাদানির কনিষ্ঠ পুত্র।
- **Supporting Evidence:** তিনি স্বাধীনতা সংগ্রামী এবং ইসলামি পণ্ডিত হুসাইন আহমদ মাদানির কনিষ্ঠ পুত্র।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%86%E0%A6%B8%E0%A6%9C%E0%A6%BE%E0%A6%A6%20%E0%A6%AE%E0%A6%BE%E0%A6%A6%E0%A6%BE%E0%A6%A8%E0%A6%BF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 15. QA-e9a547adba8c

- **Topic ID:** T07
- **Split:** train
- **Question:** মানব পাচার প্রতিরোধ ও দমন আইন সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** মানব পাচার প্রতিরোধ ও দমন আইন, ২০১২ (২০১২ সনের ৩ নং আইন) এই আইনটি বাংলাদেশে মানব পাচার প্রতিরোধ, দমন এবং পাচারের শিকার ব্যক্তিদের সুরক্ষা, পুনর্বাসন ও অধিকার বাস্তবায়নের জন্য প্রণীত।
- **Supporting Evidence:** মানব পাচার প্রতিরোধ ও দমন আইন, ২০১২ (২০১২ সনের ৩ নং আইন) এই আইনটি বাংলাদেশে মানব পাচার প্রতিরোধ, দমন এবং পাচারের শিকার ব্যক্তিদের সুরক্ষা, পুনর্বাসন ও অধিকার বাস্তবায়নের জন্য প্রণীত।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%A8%E0%A6%AC%20%E0%A6%AA%E0%A6%BE%E0%A6%9A%E0%A6%BE%E0%A6%B0%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%A4%E0%A6%BF%E0%A6%B0%E0%A7%8B%E0%A6%A7%20%E0%A6%93%20%E0%A6%A6%E0%A6%AE%E0%A6%A8%20%E0%A6%86%E0%A6%87%E0%A6%A8%2C%20%E0%A7%A8%E0%A7%A6%E0%A7%A7%E0%A7%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 16. QA-1c7dddac4a40

- **Topic ID:** T08
- **Split:** train
- **Question:** ১৩ মে ২০১৫ তারিখে পঞ্চমবারের মতো কাতারে পৌরসভা নির্বাচন অনুষ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ১৩ মে ২০১৫ তারিখে পঞ্চমবারের মতো কাতারে পৌরসভা নির্বাচন অনুষ্ঠিত হয়।
- **Supporting Evidence:** ১৩ মে ২০১৫ তারিখে পঞ্চমবারের মতো কাতারে পৌরসভা নির্বাচন অনুষ্ঠিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A6%BE%E0%A6%A4%E0%A6%BE%E0%A6%B0%E0%A7%87%E0%A6%B0%20%E0%A6%AA%E0%A7%8C%E0%A6%B0%20%E0%A6%A8%E0%A6%BF%E0%A6%B0%E0%A7%8D%E0%A6%AC%E0%A6%BE%E0%A6%9A%E0%A6%A8%2C%20%E0%A7%A8%E0%A7%A6%E0%A7%A7%E0%A7%AB
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 17. QA-17a0a665045b

- **Topic ID:** T08
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%A6%E0%A7%80%E0%A6%98%E0%A6%B2%E0%A6%AC%E0%A6%BE%E0%A6%95%20%E0%A6%87%E0%A6%89%E0%A6%A8%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%A8।
- **Supporting Evidence:** দীঘলবাক ইউনিয়ন বাংলাদেশের সিলেট বিভাগের হবিগঞ্জ জেলার নবীগঞ্জ উপজেলার একটি ইউনিয়ন। এই ইউনিয়নে এশিয়া মহাদেশের সর্ববৃহৎ গ্যাসক্ষেত্র বিবিয়ানা গ্যাসক্ষেত্রটি অবস্থিত।


অবস্থান ও সীমানা
দীঘলবাক ইউনিয়ন বাংলাদেশের হবিগঞ্জ জেলার নবীগঞ্জ উপজেলার উত্তর-পূর্ব কোণে অবস্থিত একটি ইউনিয়ন। এই ইউনিয়নের উত্তরে সুনামগঞ্জের জগন্নাথপুর উপজেলা, দক্ষিনে আউশকান্দি ইউনিয়ন, পশ্চিমে ইনাতগঞ্জ ও কুর্শি ইউনিয়ন এবং পূর্বে আউশকান্দি ও সিলেটের ওসমানীনগর উপজেলা অবস্থিত।


ইতিহাস
বাংলাদেশে প্রথম ইউনিয়ন পরিষদ নির্বাচন...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A6%E0%A7%80%E0%A6%98%E0%A6%B2%E0%A6%AC%E0%A6%BE%E0%A6%95%20%E0%A6%87%E0%A6%89%E0%A6%A8%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.47 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.47; evidence:no_evidence_match

---

### 18. QA-9705c358239a

- **Topic ID:** T09
- **Split:** train
- **Question:** চট্টগ্রাম বিভাগ:- বাংলাদেশের দক্ষিণ-পূর্বাঞ্চলের একটি বিভাগ। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** চট্টগ্রাম বিভাগ:- বাংলাদেশের দক্ষিণ-পূর্বাঞ্চলের একটি বিভাগ।
- **Supporting Evidence:** চট্টগ্রাম বিভাগ:- বাংলাদেশের দক্ষিণ-পূর্বাঞ্চলের একটি বিভাগ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9A%E0%A6%9F%E0%A7%8D%E0%A6%9F%E0%A6%97%E0%A7%8D%E0%A6%B0%E0%A6%BE%E0%A6%AE%20%E0%A6%AC%E0%A6%BF%E0%A6%AD%E0%A6%BE%E0%A6%97
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 19. QA-824d9a773477

- **Topic ID:** T09
- **Split:** train
- **Question:** এটি বিশ্বের ৮ম বৃহত্তম জনসংখ্যার দেশ। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এটি বিশ্বের ৮ম বৃহত্তম জনসংখ্যার দেশ।
- **Supporting Evidence:** এটি বিশ্বের ৮ম বৃহত্তম জনসংখ্যার দেশ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%87%E0%A6%B0%20%E0%A6%9C%E0%A6%A8%E0%A6%AE%E0%A6%BF%E0%A6%A4%E0%A6%BF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 20. QA-47c0e7e6a355

- **Topic ID:** T10
- **Split:** test
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%85%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%BE%E0%A6%A4%E0%A6%BF%E0%A6%B7%E0%A7%8D%E0%A6%A0%E0%A6%BE%E0%A6%A8%E0%A6%BF%E0%A6%95%20%E0%A6%8B%E0%A6%A3।
- **Supporting Evidence:** অপ্রাতিষ্ঠানিক ঋণ বলতে বুঝায় এমন ধরনের ঋণকে যা কোনো বিধিবদ্ধ ঋণদানকারী প্রতিষ্ঠানের পরিবর্তে অন্যান্য ক্ষেত্র, যেমন: বন্ধুবান্ধব, আত্মীয়স্বজন, প্রতিবেশী, ভূস্বামী, দোকানি, কৃষক, পেশাজীবী সম্প্রদায়, কাবুলি, ফেরিওয়ালা, মহাজন প্রভৃতি হাতে গৃহীত হয়। অপ্রাতিষ্ঠানিক ঋণ শহর এবং গ্রাম উভয় এলাকাতেই প্রচলন থাকলেও প্রাতিষ্ঠানিক ঋণের অপ্রতুলতা ও নানাবিধ শর্তের দরুন গ্রামাঞ্চলেই বেশি দেখা যায়।


ইতিহাস
সুপ্রাচীন কাল থেকেই পৃথিবীর বিভিন্ন স্থানে ঋণ দেওয়া-নেওয়া ও ঋণের জন্যে উপরি তথা সুদ পরিশোধের প্রথা...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%85%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%BE%E0%A6%A4%E0%A6%BF%E0%A6%B7%E0%A7%8D%E0%A6%A0%E0%A6%BE%E0%A6%A8%E0%A6%BF%E0%A6%95%20%E0%A6%8B%E0%A6%A3
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.43 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.43; evidence:no_evidence_match

---

### 21. QA-8f8af69bab04

- **Topic ID:** T10
- **Split:** train
- **Question:** ইউরোপীয় ঋণ সংকট একটি বহু-বছরের ঋণ সংকট সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ইউরোপীয় ঋণ সংকট একটি বহু-বছরের ঋণ সংকট, যা ২০০৯ সালের শেষ থেকে ইউরোপীয় ইউনিয়নে সংঘটিত হয়েছিল।
- **Supporting Evidence:** ইউরোপীয় ঋণ সংকট একটি বহু-বছরের ঋণ সংকট, যা ২০০৯ সালের শেষ থেকে ইউরোপীয় ইউনিয়নে সংঘটিত হয়েছিল।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%87%E0%A6%89%E0%A6%B0%E0%A7%8B%E0%A6%AA%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%8B%E0%A6%A3%20%E0%A6%B8%E0%A6%82%E0%A6%95%E0%A6%9F
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 22. QA-648a5ca42b8f

- **Topic ID:** T11
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%89%E0%A6%9C%E0%A7%8D%E0%A6%9C%E0%A6%AF%E0%A6%BC%E0%A6%BF%E0%A6%A8%E0%A7%80%20%E0%A6%B2%E0%A7%8B%E0%A6%95%E0%A6%B8%E0%A6%AD%E0%A6%BE%20%E0%A6%95%E0%A7%87%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8D%E0%A6%B0।
- **Supporting Evidence:** উজ্জয়িনী লোকসভা কেন্দ্রটি ভারতের মধ্যপ্রদেশ রাজ্যের ২৯টি লোকসভা কেন্দ্রের একটি এবং ১৯৫২ সালে লোকসভা কেন্দ্রটি প্রতিষ্ঠিত হয়। এটি তফসিলী জাতিদের জন্য সংরক্ষিত একটি আসন এবং মোট ৮ টি বিধানসভা কেন্দ্র নিয়ে গঠিত। লোকসভা কেন্দ্রের অন্তর্গত এলাকার সরকারি ভাষা হল হিন্দি। এই লোকসভা কেন্দ্রে ২০১৪ সালে মোট ভোটার সংখ্যা ছিলো ১৫,২৫,৪৮১ জন।
এই লোকসভা কেন্দ্র থেকে নির্বাচিত সদস্য ভারতীয় সংসদের লোকসভাতে প্রতিনিধিত্ব করেন। প্রতি ৫ বছর অন্তর কেন্দ্রটিতে নির্বাচন অনুষ্ঠিত হয়। বিশেষ করণে ৫ বছরের পূর্বেই নির্বা...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%89%E0%A6%9C%E0%A7%8D%E0%A6%9C%E0%A6%AF%E0%A6%BC%E0%A6%BF%E0%A6%A8%E0%A7%80%20%E0%A6%B2%E0%A7%8B%E0%A6%95%E0%A6%B8%E0%A6%AD%E0%A6%BE%20%E0%A6%95%E0%A7%87%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8D%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.37 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.37; evidence:no_evidence_match

---

### 23. QA-1d4a125e5e46

- **Topic ID:** T11
- **Split:** validation
- **Question:** জাতীয় নদী রক্ষা কমিশন কর্তৃক প্রকাশিত ''বাংলাদেশের নদ-নদী:  সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** জাতীয় নদী রক্ষা কমিশন কর্তৃক প্রকাশিত ''বাংলাদেশের নদ-নদী: সংজ্ঞা ও সংখ্যা'' শীর্ষক গ্রন্থের তথ্যমতে শাখা-প্রশাখাসহ প্রায়  ১,০০৮ টি নদ-নদী বিপুল জলরাশি নিয়ে ২২,১৫৫ কিলোমিটার জায়গা দখল করে দেশের মধ্য দিয়ে প্রবাহিত হয়েছে।
- **Supporting Evidence:** জাতীয় নদী রক্ষা কমিশন কর্তৃক প্রকাশিত ''বাংলাদেশের নদ-নদী: সংজ্ঞা ও সংখ্যা'' শীর্ষক গ্রন্থের তথ্যমতে শাখা-প্রশাখাসহ প্রায়  ১,০০৮ টি নদ-নদী বিপুল জলরাশি নিয়ে ২২,১৫৫ কিলোমিটার জায়গা দখল করে দেশের মধ্য দিয়ে প্রবাহিত হয়েছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%87%E0%A6%B0%20%E0%A6%A8%E0%A6%A6-%E0%A6%A8%E0%A6%A6%E0%A7%80%E0%A6%B0%20%E0%A6%A4%E0%A6%BE%E0%A6%B2%E0%A6%BF%E0%A6%95%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 24. QA-259353c0b66d

- **Topic ID:** T12
- **Split:** train
- **Question:** বাংলাদেশে প্রধান করগুলি হলো কাস্টমস শুল্ক সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বাংলাদেশে প্রধান করগুলি হলো কাস্টমস শুল্ক, রপ্তানি শুল্ক, মূল্য সংযোজন কর (ভ্যাট), সম্পূরক শুল্ক, আয়কর এবং কর্পোরেশন কর।
- **Supporting Evidence:** বাংলাদেশে প্রধান করগুলি হলো কাস্টমস শুল্ক, রপ্তানি শুল্ক, মূল্য সংযোজন কর (ভ্যাট), সম্পূরক শুল্ক, আয়কর এবং কর্পোরেশন কর।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%87%20%E0%A6%95%E0%A6%B0%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%AC%E0%A6%B8%E0%A7%8D%E0%A6%A5%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 25. QA-9c9395c963b0

- **Topic ID:** T12
- **Split:** validation
- **Question:** জাতীয় রাজস্ব বোর্ড (সংক্ষেপে এনবিআর) বাংলাদেশ সরকারের একটি  সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** জাতীয় রাজস্ব বোর্ড (সংক্ষেপে এনবিআর) বাংলাদেশ সরকারের একটি গুরুত্বপূর্ণ সংযুক্ত প্রতিষ্ঠান যার প্রধান দায়িত্ব শুল্ক-কর আরোপ করা ও তা আদায় করা এটি অর্থ মন্ত্রণালয়ের অভ্যন্তরীণ সম্পদ বিভাগের সাথে সংযুক্ত একটি বিধিসম্মত কর্তৃপক্ষ।
- **Supporting Evidence:** জাতীয় রাজস্ব বোর্ড (সংক্ষেপে এনবিআর) বাংলাদেশ সরকারের একটি গুরুত্বপূর্ণ সংযুক্ত প্রতিষ্ঠান যার প্রধান দায়িত্ব শুল্ক-কর আরোপ করা ও তা আদায় করা এটি অর্থ মন্ত্রণালয়ের অভ্যন্তরীণ সম্পদ বিভাগের সাথে সংযুক্ত একটি বিধিসম্মত কর্তৃপক্ষ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%BE%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%B0%E0%A6%BE%E0%A6%9C%E0%A6%B8%E0%A7%8D%E0%A6%AC%20%E0%A6%AC%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%A1
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 26. QA-84a0aa48a4fb

- **Topic ID:** T13
- **Split:** train
- **Question:** এটি ১৯৭৬ সালে যাত্রা শুরু করে। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এটি ১৯৭৬ সালে যাত্রা শুরু করে।
- **Supporting Evidence:** এটি ১৯৭৬ সালে যাত্রা শুরু করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%86%E0%A6%87%E0%A6%8F%E0%A6%AB%E0%A6%86%E0%A6%87%E0%A6%B8%E0%A6%BF%20%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%82%E0%A6%95
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 27. QA-800419be76d0

- **Topic ID:** T13
- **Split:** validation
- **Question:** প্রায়শই সংশ্লিষ্ট সরকারি সংস্থার কাছে বাণিজ্যিক নাম নিবন্ধন সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** প্রায়শই সংশ্লিষ্ট সরকারি সংস্থার কাছে বাণিজ্যিক নাম নিবন্ধন করা আইনগতভাবে বাধ্যতামূলক।
- **Supporting Evidence:** প্রায়শই সংশ্লিষ্ট সরকারি সংস্থার কাছে বাণিজ্যিক নাম নিবন্ধন করা আইনগতভাবে বাধ্যতামূলক।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%A3%E0%A6%BF%E0%A6%9C%E0%A7%8D%E0%A6%AF%E0%A6%BF%E0%A6%95%20%E0%A6%A8%E0%A6%BE%E0%A6%AE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 28. QA-2c0b054466cf

- **Topic ID:** T14
- **Split:** train
- **Question:** এখানেই.কম ছিল সম্পত্তি সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এখানেই.কম ছিল সম্পত্তি, গ্যাজেট, যানবাহন এবং ব্যক্তিগত আইটেম ক্রয় এবং বিক্রয় করার জন্য একটি মোবাইল-ভিত্তিক অনলাইন মার্কেটপ্লেস ও শ্রেণিবদ্ধ বিজ্ঞাপন-এর ওয়েবসাইট।
- **Supporting Evidence:** এখানেই.কম ছিল সম্পত্তি, গ্যাজেট, যানবাহন এবং ব্যক্তিগত আইটেম ক্রয় এবং বিক্রয় করার জন্য একটি মোবাইল-ভিত্তিক অনলাইন মার্কেটপ্লেস ও শ্রেণিবদ্ধ বিজ্ঞাপন-এর ওয়েবসাইট।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%8F%E0%A6%96%E0%A6%BE%E0%A6%A8%E0%A7%87%E0%A6%87.%E0%A6%95%E0%A6%AE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 29. QA-44f92e54f3f2

- **Topic ID:** T14
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%87%E0%A6%AD%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%E0%A6%BF।
- **Supporting Evidence:** ইভ্যালি একটি ই-বাণিজ্য মার্কেটপ্লেস, যেটি বাংলাদেশে তাদের কার্যক্রম পরিচালনা করে। ২০১৮ সালের ডিসেম্বরে মোহাম্মদ রাসেল এই কোম্পানি প্রতিষ্ঠা করেছিলেন। লোভনীয় অফার দিয়ে তাদের ক্রেতা টানার কৌশল মানুষের মাঝে উদ্দীপনা সৃষ্টি করার পাশাপাশি অনেক সমালোচনারও সৃষ্টি করে। ২০২১ সালে ইভ্যালির বিরুদ্ধে প্রতারণাসহ আর্থিক অনিয়মের অভিযোগ উঠে। বাংলাদেশে কার্যক্রম চালালেও ইভ্যালির ই-বাণিজ্যের ওয়েবসাইটটি শুধু ইংরেজি ভাষায় উপলব্ধ ছিল। ১৬ অক্টোবর ২০২১ সালে ইভ্যালি তাদের ওয়েবসাইট ও মোবাইল অ্যাপ বন্ধের ঘোষণা দেয়...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%87%E0%A6%AD%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%E0%A6%BF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** evidence:no_evidence_match

---

### 30. QA-6d2713a28b8a

- **Topic ID:** T15
- **Split:** train
- **Question:** গাজীপুর কৃষি বিশ্ববিদ্যালয় (গাকৃবি) হল বাংলাদেশের একটি সরকা সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** গাজীপুর কৃষি বিশ্ববিদ্যালয় (গাকৃবি) হল বাংলাদেশের একটি সরকারি কৃষি বিশ্ববিদ্যালয় যা ১৯৯৮ সালে প্রতিষ্ঠিত হয়।
- **Supporting Evidence:** গাজীপুর কৃষি বিশ্ববিদ্যালয় (গাকৃবি) হল বাংলাদেশের একটি সরকারি কৃষি বিশ্ববিদ্যালয় যা ১৯৯৮ সালে প্রতিষ্ঠিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%97%E0%A6%BE%E0%A6%9C%E0%A7%80%E0%A6%AA%E0%A7%81%E0%A6%B0%20%E0%A6%95%E0%A7%83%E0%A6%B7%E0%A6%BF%20%E0%A6%AC%E0%A6%BF%E0%A6%B6%E0%A7%8D%E0%A6%AC%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%E0%A6%AF%E0%A6%BC
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 31. QA-e22efe0688ed

- **Topic ID:** T15
- **Split:** train
- **Question:** এক্সিম ব্যাংক কৃষি বিশ্ববিদ্যালয় বাংলাদেশ বেসরকারি পর্যায়ে সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এক্সিম ব্যাংক কৃষি বিশ্ববিদ্যালয় বাংলাদেশ বেসরকারি পর্যায়ের একটি উচ্চ শিক্ষাপ্রতিষ্ঠান।
- **Supporting Evidence:** এক্সিম ব্যাংক কৃষি বিশ্ববিদ্যালয় বাংলাদেশ বেসরকারি পর্যায়ের একটি উচ্চ শিক্ষাপ্রতিষ্ঠান।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%8F%E0%A6%95%E0%A7%8D%E0%A6%B8%E0%A6%BF%E0%A6%AE%20%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%82%E0%A6%95%20%E0%A6%95%E0%A7%83%E0%A6%B7%E0%A6%BF%20%E0%A6%AC%E0%A6%BF%E0%A6%B6%E0%A7%8D%E0%A6%AC%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%E0%A6%AF%E0%A6%BC%20%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 32. QA-39929749a009

- **Topic ID:** T16
- **Split:** train
- **Question:** ২০০২ সাল থাইল্যান্ডের অনুকরণে বাংলাদেশ সেনাবাহিনী কর্তৃক প্র সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ২০০২ সাল থাইল্যান্ডের অনুকরণে বাংলাদেশ সেনাবাহিনী কর্তৃক প্রথম বাংলাদেশের চাঁদপুর জেলার ডাকাতিয়া নদীতে এ পদ্ধতিতে মাছ চাষ শুরু হয়।
- **Supporting Evidence:** ২০০২ সাল থাইল্যান্ডের অনুকরণে বাংলাদেশ সেনাবাহিনী কর্তৃক প্রথম বাংলাদেশের চাঁদপুর জেলার ডাকাতিয়া নদীতে এ পদ্ধতিতে মাছ চাষ শুরু হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%96%E0%A6%BE%E0%A6%81%E0%A6%9A%E0%A6%BE%E0%A6%AF%E0%A6%BC%20%E0%A6%AE%E0%A6%BE%E0%A6%9B%20%E0%A6%9A%E0%A6%BE%E0%A6%B7
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 33. QA-8cbfefe11a6c

- **Topic ID:** T16
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%BE%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%AE%E0%A7%8E%E0%A6%B8%E0%A7%8D%E0%A6%AF%20%E0%A6%9A%E0%A6%BE%E0%A6%B7%E0%A7%80%20%E0%A6%A6%E0%A6%BF%E0%A6%AC%E0%A6%B8%20%28%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%29।
- **Supporting Evidence:** জাতীয় মৎস্য চাষী দিবস প্রতি বছর ১০ জুলাই তারিখে ভারতে পালিত হয়। এই দিবসের উদ্দেশ্য হলো মৎস্য চাষের সাথে জড়িতদের, যেমন জেলে, মাছ চাষী, মৎস্য বিশেষজ্ঞ এবং অন্যান্য অংশীদারদের প্রতি সমর্থন প্রকাশ করা। ২০০১ সালে ভারত সরকার এই দিবসের স্বীকৃতি দেয়। ইন্ডিয়ান কাউন্সিল অফ এগ্রিকালচারাল রিসার্চ (আইসিএআর) অর্থাৎ ভারতীয় কৃষি গবেষণা পরিষদ ২০০১ সালের জাতীয় মৎস্য চাষী দিবস উদযাপনের তত্ত্বাবধান করেছিল, যা ছিল প্রথম। এই গুরুত্বপূর্ণ অনুষ্ঠানে, মৎস্য শিক্ষার ক্ষেত্রে অগ্রণী প্রতিষ্ঠান, সেন্ট্রাল ইনস্টিটিউট...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%BE%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%AE%E0%A7%8E%E0%A6%B8%E0%A7%8D%E0%A6%AF%20%E0%A6%9A%E0%A6%BE%E0%A6%B7%E0%A7%80%20%E0%A6%A6%E0%A6%BF%E0%A6%AC%E0%A6%B8%20%28%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%29
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.33 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.33; evidence:no_evidence_match

---

### 34. QA-d12d6ca26288

- **Topic ID:** T16
- **Split:** validation
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%E0%A7%87%20%E0%A6%AE%E0%A7%8E%E0%A6%B8%E0%A7%8D%E0%A6%AF%20%E0%A6%B6%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%B0।
- **Supporting Evidence:** ভারতে মৎস্য উৎপাদন এর খাতের সঙ্গে সংশ্লিষ্ট কর্মকাণ্ডে প্রায় ১৪৫ লাখ লোক  নিয়োজিত আছে এমন একটি বড় শিল্প। মৎস্য চাষ এবং উৎপাদনে সারা পৃথিবীতে ভারত তৃতীয় স্থানে আছে, চীন এবং ইন্দোনেশিয়ার পরেই।  ভারতের জিডিপি র  ১.০৭ % মৎস্য উদপাদন থেকে আসে।  মৎস্য রপ্তানি থেকে ৩৩৪.৪১ বিলিয়ন ভারতীয় টাকা আয় হয়।  শতকরা ৫৫% মাছ মিষ্টি জলাশয় থেকে আসে। 
মৎস্য, পশুপালন ও ডেয়ারি মন্ত্রকের মতে, ১৯৫০-১৯৫১ সালে মাছের উৎপাদন ৭.৫২  লক্ষ টন থেকে ২০১৮-২০১৯ সালে ১২৫.৯0 লক্ষ টন বেড়েছে, সতেরগুণ বেড়েছে। প্রতি বছর, ভারত ...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%E0%A7%87%20%E0%A6%AE%E0%A7%8E%E0%A6%B8%E0%A7%8D%E0%A6%AF%20%E0%A6%B6%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.44 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.44; evidence:no_evidence_match

---

### 35. QA-58f9e096073a

- **Topic ID:** T17
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%A6%E0%A7%81%E0%A6%A7।
- **Supporting Evidence:** দুধ হল স্তন্যপায়ী প্রাণীর স্তন্যগ্রন্থি থেকে উৎপন্ন অত্যন্ত পুষ্টিগুণ সমৃদ্ধ এক প্রকার সাদা তরল পদার্থ। দুধ মানুষের একটি গুরুত্বপূর্ণ খাদ্য। অন্যান্য খাদ্যগ্রহণে সক্ষম হয়ে ওঠার আগে এটিই হল স্তন্যপায়ী(মানুষসহ যারা   স্তন্যদুগ্ধপানকারী) শাবকদের পুষ্টির প্রধান উৎস। স্তন থেকে দুগ্ধ নিঃসরণের প্রাথমিক পর্যায়ে কোলোষ্ট্রাম সমৃদ্ধ শাল দুধ উৎপন্ন হয়, যাতে মায়ের দেহ হতে রোগ প্রতিরোধ ব্যবস্থা শাবকের দেহে নিয়ে যায় এবং রোগাক্রান্ত হবার ঝুঁকি কমায়। এতে আমিষ ও ল্যাক্টোজ সহ অন্যান্য অনেক পুষ্টি উপাদান আ...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A6%E0%A7%81%E0%A6%A7
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** evidence:no_evidence_match

---

### 36. QA-35934a221ae1

- **Topic ID:** T17
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%8B%E0%A6%B0%E0%A7%8B%20%E0%A6%B8%E0%A6%82%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A7%83%E0%A6%A4%E0%A6%BF।
- **Supporting Evidence:** বোরো সংস্কৃতি হল আসামের বোরো জনগণের সংস্কৃতি। দীর্ঘদিন ধরে বোরোরা কৃষিপ্রধান সমাজে বসবাস করে আসছে ।  মৎস্য, হাঁস-মুরগি, শূকর পালন, ধান ও পাট চাষ এবং সুপারি চাষ তাদের ঐতিহ্যের অংশ। তারা নিজেদের ঐতিহ্যবাহী পোশাক নিজেই তৈরি করে। সাম্প্রতিক সময়ে বোরোরা বোরো ব্রহ্ম ধর্ম  এবং খ্রিস্টধর্ম দ্বারা প্রভাবিত।


ধর্ম
বোরোরা বাথু ধর্ম, বোরো ব্রহ্ম ধর্ম এবং শৈব ধর্ম অনুসরণ করে। কিছু বোরো ইসলাম এবং খ্রিস্টধর্মও অনুসরণ করে।


সঙ্গীত এবং নৃত্য


বাগুরুম্বা

বোরোদের ঐতিহ্যগত নৃত্য হল বাগুরুম্বা। এই নৃত্যের সাথে ...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%8B%E0%A6%B0%E0%A7%8B%20%E0%A6%B8%E0%A6%82%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A7%83%E0%A6%A4%E0%A6%BF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** evidence:no_evidence_match

---

### 37. QA-22535dca9c1d

- **Topic ID:** T18
- **Split:** train
- **Question:** কোনও সাধারণ খাদ্য গ্রহণের পরে দুই বা তার অধিক ব্যক্তি একই ধর সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** কোনও সাধারণ খাদ্য গ্রহণের পরে দুই বা তার অধিক ব্যক্তি একই ধরনের অসুস্থতায় পতিত হলে সেই ঘটনাটিকে খাদ্যবাহিত অসুস্থতার প্রাদুর্ভাব হিসেবে বিবেচনা করা হয়।
- **Supporting Evidence:** কোনও সাধারণ খাদ্য গ্রহণের পরে দুই বা তার অধিক ব্যক্তি একই ধরনের অসুস্থতায় পতিত হলে সেই ঘটনাটিকে খাদ্যবাহিত অসুস্থতার প্রাদুর্ভাব হিসেবে বিবেচনা করা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A8%E0%A6%BF%E0%A6%B0%E0%A6%BE%E0%A6%AA%E0%A6%A6%20%E0%A6%96%E0%A6%BE%E0%A6%A6%E0%A7%8D%E0%A6%AF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 38. QA-85a5f869f282

- **Topic ID:** T18
- **Split:** train
- **Question:** খাদ্য থেকে পুষ্টি উপাদান গ্রহণের প্রয়োজনীয়তা প্রাণী সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** খাদ্য থেকে পুষ্টি উপাদান গ্রহণের প্রয়োজনীয়তা প্রাণী, উদ্ভিদ, ছত্রাক (ফাঙ্গি) এবং প্রোটিস্ট—সকলের ক্ষেত্রেই প্রযোজ্য।
- **Supporting Evidence:** খাদ্য থেকে পুষ্টি উপাদান গ্রহণের প্রয়োজনীয়তা প্রাণী, উদ্ভিদ, ছত্রাক (ফাঙ্গি) এবং প্রোটিস্ট—সকলের ক্ষেত্রেই প্রযোজ্য।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A7%81%E0%A6%B7%E0%A7%8D%E0%A6%9F%E0%A6%BF%20%E0%A6%89%E0%A6%AA%E0%A6%BE%E0%A6%A6%E0%A6%BE%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 39. QA-8430d56d7d49

- **Topic ID:** T19
- **Split:** train
- **Question:** অপরিশুদ্ধ পানি পান করার মাধ্যমে অথবা সেই পানি রন্ধন ইত্যাদি  সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** অপরিশুদ্ধ পানি পান করার মাধ্যমে অথবা সেই পানি রন্ধন ইত্যাদি কার্যে ব্যবহার করার ফলে যে ধরনের ব্যাধি সংক্রামিত হয়ে থাকে তাকেই বলা হয় পানিবাহিত রোগ বা জলবাহিত রোগ।
- **Supporting Evidence:** অপরিশুদ্ধ পানি পান করার মাধ্যমে অথবা সেই পানি রন্ধন ইত্যাদি কার্যে ব্যবহার করার ফলে যে ধরনের ব্যাধি সংক্রামিত হয়ে থাকে তাকেই বলা হয় পানিবাহিত রোগ বা জলবাহিত রোগ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A6%BE%E0%A6%A8%E0%A6%BF%E0%A6%AC%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A4%20%E0%A6%B0%E0%A7%8B%E0%A6%97
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 40. QA-ff7e8eb354d5

- **Topic ID:** T19
- **Split:** train
- **Question:** ‌


অবস্থান
বিশ্ববিদ্যালয়টি অস্থায়ীভাবে গুয়াহাটি চিকিৎসা  সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ‌


অবস্থান
বিশ্ববিদ্যালয়টি অস্থায়ীভাবে গুয়াহাটি চিকিৎসা মহাবিদ্যালয় থেকে সঞ্চালন করা হত।
- **Supporting Evidence:** ‌


অবস্থান
বিশ্ববিদ্যালয়টি অস্থায়ীভাবে গুয়াহাটি চিকিৎসা মহাবিদ্যালয় থেকে সঞ্চালন করা হত।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B6%E0%A7%8D%E0%A6%B0%E0%A7%80%E0%A6%AE%E0%A6%A8%E0%A7%8D%E0%A6%A4%20%E0%A6%B6%E0%A6%82%E0%A6%95%E0%A6%B0%E0%A6%A6%E0%A7%87%E0%A6%AC%20%E0%A6%B8%E0%A7%8D%E0%A6%AC%E0%A6%BE%E0%A6%B8%E0%A7%8D%E0%A6%A5%E0%A7%8D%E0%A6%AF%20%E0%A6%AC%E0%A6%BF%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%A8%20%E0%A6%AC%E0%A6%BF%E0%A6%B6%E0%A7%8D%E0%A6%AC%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%E0%A6%AF%E0%A6%BC
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 41. QA-7b2da4f5773f

- **Topic ID:** T20
- **Split:** test
- **Question:** আমেরিকান সোসাইটি অফ হেলথ-সিস্টেম ফার্মাসিস্টদের জন্য একটি পে সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** আমেরিকান সোসাইটি অফ হেলথ-সিস্টেম ফার্মাসিস্টদের জন্য একটি পেশাদার সংস্থা যা সেই সকল ফার্মাসিস্টদের প্রতিনিধিত্ব করে যারা তীব্র ও অতীব-জরুরি সেবা দিয়ে থাকে।
- **Supporting Evidence:** আমেরিকান সোসাইটি অফ হেলথ-সিস্টেম ফার্মাসিস্টদের জন্য একটি পেশাদার সংস্থা যা সেই সকল ফার্মাসিস্টদের প্রতিনিধিত্ব করে যারা তীব্র ও অতীব-জরুরি সেবা দিয়ে থাকে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%86%E0%A6%AE%E0%A7%87%E0%A6%B0%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%A8%20%E0%A6%B8%E0%A7%8B%E0%A6%B8%E0%A6%BE%E0%A6%87%E0%A6%9F%E0%A6%BF%20%E0%A6%85%E0%A6%AB%20%E0%A6%B9%E0%A7%87%E0%A6%B2%E0%A6%A5-%E0%A6%B8%E0%A6%BF%E0%A6%B8%E0%A7%8D%E0%A6%9F%E0%A7%87%E0%A6%AE%20%E0%A6%AB%E0%A6%BE%E0%A6%B0%E0%A7%8D%E0%A6%AE%E0%A6%BE%E0%A6%B8%E0%A6%BF%E0%A6%B8%E0%A7%8D%E0%A6%9F
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 42. QA-a5b96227dc2f

- **Topic ID:** T20
- **Split:** train
- **Question:** বেশিরভাগ ক্ষেত্রে সাধারণত সাধারণ জনগণ EMS-সেবা পেতে জরুরি ফো সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বেশিরভাগ ক্ষেত্রে সাধারণত সাধারণ জনগণ EMS-সেবা পেতে জরুরি ফোন নম্বরের সাহায্যে কল করে।
- **Supporting Evidence:** বেশিরভাগ ক্ষেত্রে সাধারণত সাধারণ জনগণ EMS-সেবা পেতে জরুরি ফোন নম্বরের সাহায্যে কল করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%B0%E0%A7%81%E0%A6%B0%E0%A6%BF%20%E0%A6%9A%E0%A6%BF%E0%A6%95%E0%A6%BF%E0%A7%8E%E0%A6%B8%E0%A6%BE%20%E0%A6%B8%E0%A7%87%E0%A6%AC%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 43. QA-18c931014bd0

- **Topic ID:** T21
- **Split:** train
- **Question:** এটি সাধারণত মার্চ বা মে মাসে বিশ্বের অনেক জায়গায় বিভিন্ন দ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এটি সাধারণত মার্চ বা মে মাসে বিশ্বের অনেক জায়গায় বিভিন্ন দিনে পালিত হয়।
- **Supporting Evidence:** এটি সাধারণত মার্চ বা মে মাসে বিশ্বের অনেক জায়গায় বিভিন্ন দিনে পালিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%A4%E0%A7%83%20%E0%A6%A6%E0%A6%BF%E0%A6%AC%E0%A6%B8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 44. QA-c1efe992ee98

- **Topic ID:** T21
- **Split:** train
- **Question:** তাঁরা যুদ্ধ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** তাঁরা যুদ্ধ, সৃষ্টি এবং মৃত্যুর মতো ধারণার সাথেও যুক্ত।
- **Supporting Evidence:** তাঁরা যুদ্ধ, সৃষ্টি এবং মৃত্যুর মতো ধারণার সাথেও যুক্ত।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A6%E0%A7%87%E0%A6%AC%E0%A7%80
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 45. QA-44ba9c6c7de1

- **Topic ID:** T22
- **Split:** test
- **Question:** মন রাজ্যের কিছু ক্ষুদ্র ক্ষুদ্র দ্বীপ রয়েছে সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** মন রাজ্যের কিছু ক্ষুদ্র ক্ষুদ্র দ্বীপ রয়েছে এর মধ্যে ওরা কাইন, কুংগাই দ্বীপ উল্লেখযোগ্য।
- **Supporting Evidence:** মন রাজ্যের কিছু ক্ষুদ্র ক্ষুদ্র দ্বীপ রয়েছে এর মধ্যে ওরা কাইন, কুংগাই দ্বীপ উল্লেখযোগ্য।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%A8%20%E0%A6%B0%E0%A6%BE%E0%A6%9C%E0%A7%8D%E0%A6%AF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 46. QA-18d3bfb84bb8

- **Topic ID:** T22
- **Split:** train
- **Question:** আমির খান সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** আমির খান, মনীষা কৈরালা মন-এ প্রেমিক-প্রেমিকার ভূমিকায় অভিনয় করেন, আরো ছিলেন অনিল কাপুর এবং রাণী মুখার্জীও একটি গানে আমিরের সঙ্গে নাচেন।
- **Supporting Evidence:** আমির খান, মনীষা কৈরালা মন-এ প্রেমিক-প্রেমিকার ভূমিকায় অভিনয় করেন, আরো ছিলেন অনিল কাপুর এবং রাণী মুখার্জীও একটি গানে আমিরের সঙ্গে নাচেন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%A8%20%28%E0%A6%9A%E0%A6%B2%E0%A6%9A%E0%A7%8D%E0%A6%9A%E0%A6%BF%E0%A6%A4%E0%A7%8D%E0%A6%B0%29
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 47. QA-9ab03ed7733c

- **Topic ID:** T23
- **Split:** train
- **Question:** বাংলাদেশ সেনাবাহিনী বাংলাদেশ সশস্ত্র বাহিনীর স্থল শাখা। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বাংলাদেশ সেনাবাহিনী বাংলাদেশ সশস্ত্র বাহিনীর স্থল শাখা।
- **Supporting Evidence:** বাংলাদেশ সেনাবাহিনী বাংলাদেশ সশস্ত্র বাহিনীর স্থল শাখা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%20%E0%A6%B8%E0%A7%87%E0%A6%A8%E0%A6%BE%E0%A6%AC%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A8%E0%A7%80
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 48. QA-28bdbb37fe1e

- **Topic ID:** T23
- **Split:** train
- **Question:** এই নিবন্ধটির লাইসেন্স কী?
- **Answer:** CC BY-SA 3.0।
- **Supporting Evidence:** https://creativecommons.org/licenses/by-sa/3.0/
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%A7%E0%A7%8D%E0%A6%AF%E0%A6%AE%E0%A6%BF%E0%A6%95%20%E0%A6%93%20%E0%A6%89%E0%A6%9A%E0%A7%8D%E0%A6%9A%20%E0%A6%AE%E0%A6%BE%E0%A6%A7%E0%A7%8D%E0%A6%AF%E0%A6%AE%E0%A6%BF%E0%A6%95%20%E0%A6%B6%E0%A6%BF%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A6%BE%20%E0%A6%AC%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%A1%2C%20%E0%A6%A2%E0%A6%BE%E0%A6%95%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ❌ | no_keyword_overlap |
| Natural Bengali | ❌ | low_bengali_ratio_0.00 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** FAIL
**Failures:** language:low_bengali_ratio_0.00; relevance:no_keyword_overlap; evidence:no_evidence_match

---

### 49. QA-73d290b2ae98

- **Topic ID:** T24
- **Split:** test
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%97%E0%A7%87%E0%A6%B0%E0%A6%B9%E0%A6%BE%E0%A6%9F%20%E0%A6%B8%E0%A6%A6%E0%A6%B0%20%E0%A6%89%E0%A6%AA%E0%A6%9C%E0%A7%87%E0%A6%B2%E0%A6%BE।
- **Supporting Evidence:** বাগেরহাট সদর উপজেলা বাংলাদেশের বাগেরহাট জেলার একটি প্রশাসনিক এলাকা।


অবস্থান ও আয়তন
এই উপজেলার উত্তরে চিতলমারী উপজেলা, পূর্বে কচুয়া উপজেলা, দক্ষিণে রামপাল উপজেলা ও মোড়েলগঞ্জ উপজেলা, পশ্চিমে ফকিরহাট উপজেলা ও মোল্লাহাট উপজেলা।


প্রশাসনিক এলাকা

এই উপজেলার ইউনিয়নগুলো হচ্ছে -

কাড়াপাড়া ইউনিয়ন
বেমরতা ইউনিয়ন
গোটাপাড়া ইউনিয়ন
বিষ্ণুপুর ইউনিয়ন
বারুইপাড়া ইউনিয়ন
যাত্রাপুর ইউনিয়ন
ষাটগুম্বজ ইউনিয়ন
খানপুর ইউনিয়ন
রাখালগাছি ইউনিয়ন
ডেমা ইউনিয়ন


শিক্ষা
চিরুলিয়া স্কুল এন্ড কলেজ।
বাগেরহাট কামি...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%97%E0%A7%87%E0%A6%B0%E0%A6%B9%E0%A6%BE%E0%A6%9F%20%E0%A6%B8%E0%A6%A6%E0%A6%B0%20%E0%A6%89%E0%A6%AA%E0%A6%9C%E0%A7%87%E0%A6%B2%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.42 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.42; evidence:no_evidence_match

---

### 50. QA-1eaf3bcb0604

- **Topic ID:** T24
- **Split:** train
- **Question:** ১৯০৭ সালে সর্বপ্রথম ব্রিটিশ সরকারের কলকাতা কনফারেন্সের মাধ্য সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ১৯০৭ সালে সর্বপ্রথম ব্রিটিশ সরকারের কলকাতা কনফারেন্সের মাধ্যমে কলকাতা আলিয়া মাদ্রাসাকে তিন বছরের মেয়াদী তৎকালীন টাইটেল ক্লাস (স্নাতকোত্তর) খোলার অনুমতি দেয়।
- **Supporting Evidence:** ১৯০৭ সালে সর্বপ্রথম ব্রিটিশ সরকারের কলকাতা কনফারেন্সের মাধ্যমে কলকাতা আলিয়া মাদ্রাসাকে তিন বছরের মেয়াদী তৎকালীন টাইটেল ক্লাস (স্নাতকোত্তর) খোলার অনুমতি দেয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A6%BE%E0%A6%AE%E0%A6%BF%E0%A6%B2%20%E0%A6%AA%E0%A6%B0%E0%A7%80%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 51. QA-a4f6e74804e4

- **Topic ID:** T24
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%AC%E0%A6%B8%E0%A6%BE%E0%A6%AF%E0%A6%BC%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%B6%E0%A6%BE%E0%A6%B8%E0%A6%A8%E0%A7%87%20%E0%A6%B8%E0%A7%8D%E0%A6%A8%E0%A6%BE%E0%A6%A4%E0%A6%95।
- **Supporting Evidence:** ব্যবসায় প্রশাসনে স্নাতক হল বাণিজ্য বিভাগ এবং ব্যবসায় অনুষদে প্রদত্ত স্নাতক উপাধি। ইংরেজি ভাষাতে একে  ব্যাচেলর অফ বিজনেস অ্যাডমিনিস্ট্রেশন বা সংক্ষেপে বি.বি.এ. বলা হয়। অধিকাংশ বিশ্ববিদ্যালয়ে এই উপাধি তখনই দেওয়া হয়, যখন কোনও শিক্ষার্থী চার বছর যাবৎ ব্যবসায়ের সাথে জড়িত এক বা একাধিক বিষয়ে পূর্ণকালীন অধ্যয়ন সম্পন্ন করে। ব্যবসায় প্রশাসনে স্নাতক শিক্ষাক্রম সাধারণত সাধারণ ব্যবসায় পাঠক্রম ও বিশেষ ব্যবসায় পাঠক্রম (একাডেমিক মেজর) এই দুইটি পাঠক্রম দ্বারা গঠিত।


শিক্ষাক্রমের উপাদান
এই উপাধি কোন...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%AC%E0%A6%B8%E0%A6%BE%E0%A6%AF%E0%A6%BC%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%B6%E0%A6%BE%E0%A6%B8%E0%A6%A8%E0%A7%87%20%E0%A6%B8%E0%A7%8D%E0%A6%A8%E0%A6%BE%E0%A6%A4%E0%A6%95
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.34 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.34; evidence:no_evidence_match

---

### 52. QA-a606633f0352

- **Topic ID:** T25
- **Split:** test
- **Question:** দুই বছর বয়স হওয়ার মধ্যে প্রায় সব শিশুই উঠে দাঁড়ান সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** দুই বছর বয়স হওয়ার মধ্যে প্রায় সব শিশুই উঠে দাঁড়ান, হাঁটা এবং দৌড়ানো, সিঁড়ি দিয়ে উপরে উঠা ইত্যাদি করতে সক্ষম হয়।
- **Supporting Evidence:** দুই বছর বয়স হওয়ার মধ্যে প্রায় সব শিশুই উঠে দাঁড়ান, হাঁটা এবং দৌড়ানো, সিঁড়ি দিয়ে উপরে উঠা ইত্যাদি করতে সক্ষম হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%83%E0%A6%B9%E0%A7%8E%20%E0%A6%B8%E0%A6%9E%E0%A7%8D%E0%A6%9A%E0%A6%BE%E0%A6%B2%E0%A6%A8%20%E0%A6%A6%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A6%A4%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 53. QA-073cf6f613d7

- **Topic ID:** T25
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%97%E0%A7%81%E0%A6%B0%E0%A6%BE%20%E0%A6%B8%E0%A6%B0%E0%A6%95%E0%A6%BE%E0%A6%B0%E0%A6%BF%20%E0%A6%9F%E0%A7%87%E0%A6%95%E0%A6%A8%E0%A6%BF%E0%A6%95%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%20%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A7%81%E0%A6%B2%20%E0%A6%93%20%E0%A6%95%E0%A6%B2%E0%A7%87%E0%A6%9C।
- **Supporting Evidence:** মাগুরা সরকারি টেকনিক্যাল স্কুল ও কলেজ (ইংরেজি: Magura Govt. Technical School & College) ১৯৬৫ সালে ভোকেশনাল ট্রেনিং ইনস্টিটিউট (ভিটিআই) নামে প্রতিষ্ঠিত।


ইতিহাস
প্রতিষ্ঠানটি ২৯ ডিসেম্বর ২০০৩ সালে সরকারী ঘোষণা অনুসারে মাগুরা টেকনিক্যাল স্কুল ও কলেজ, মাগুরা নামকরণ করা হয়।


অবস্থান
প্রতিষ্ঠানটি মাগুরা জেলা শহরের প্রাণকেন্দ্রে জেলা প্রশাসকের কার্যালয়ের অনতি দূরে জেলা সদর হাসপাতাল এবং পি.টি.আই এর মাঝখানে ঢাকা-যশোর-কুষ্টিয়া মহাসড়কের দক্ষিণ পার্শ্বে সবুজ গাছপালায় সমৃদ্ধ মনোরম পরিবেশে অবস্থিত।


প...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%97%E0%A7%81%E0%A6%B0%E0%A6%BE%20%E0%A6%B8%E0%A6%B0%E0%A6%95%E0%A6%BE%E0%A6%B0%E0%A6%BF%20%E0%A6%9F%E0%A7%87%E0%A6%95%E0%A6%A8%E0%A6%BF%E0%A6%95%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B2%20%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A7%81%E0%A6%B2%20%E0%A6%93%20%E0%A6%95%E0%A6%B2%E0%A7%87%E0%A6%9C
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.29 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.29; evidence:no_evidence_match

---

### 54. QA-68181d9ec20c

- **Topic ID:** T26
- **Split:** test
- **Question:** প্রেমচাঁদ-রায়চাঁদ বৃত্তি একটি ছাত্র বৃত্তি যা কলকাতা বিশ্বব সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** প্রেমচাঁদ-রায়চাঁদ বৃত্তি একটি ছাত্র বৃত্তি যা কলকাতা বিশ্ববিদ্যালয় প্রদান করতেন।
- **Supporting Evidence:** প্রেমচাঁদ-রায়চাঁদ বৃত্তি একটি ছাত্র বৃত্তি যা কলকাতা বিশ্ববিদ্যালয় প্রদান করতেন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A7%87%E0%A6%AE%E0%A6%9A%E0%A6%BE%E0%A6%81%E0%A6%A6-%E0%A6%B0%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A6%9A%E0%A6%BE%E0%A6%81%E0%A6%A6%20%E0%A6%AC%E0%A7%83%E0%A6%A4%E0%A7%8D%E0%A6%A4%E0%A6%BF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 55. QA-ba719346f52b

- **Topic ID:** T26
- **Split:** train
- **Question:** কোন ত্রিভুজের তিনটি বাহুর মধ্যবিন্দুত্রয়, শীর্ষবিন্দুগুলো থ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** কোন ত্রিভুজের তিনটি বাহুর মধ্যবিন্দুত্রয়, শীর্ষবিন্দুগুলো থেকে বিপরীত বাহুর উপর অঙ্কিত লম্ব তিনটির পাদবিন্দুত্রয় এবং ত্রিভুজটির লম্বকেন্দ্র থেকে এর প্রতিটি শীর্ষের মধ্যবর্তী রেখাংশের মধ্যবিন্দুত্রয় মোট এই নয়টি বিশেষ সমবৃত্তীয় বিন্দু দিয়ে যে বৃত্তটি অতিক্রম করে তাকে জ্যামিতির ভাষায় নববিন্দু বৃত্ত বলা হয়।
- **Supporting Evidence:** কোন ত্রিভুজের তিনটি বাহুর মধ্যবিন্দুত্রয়, শীর্ষবিন্দুগুলো থেকে বিপরীত বাহুর উপর অঙ্কিত লম্ব তিনটির পাদবিন্দুত্রয় এবং ত্রিভুজটির লম্বকেন্দ্র থেকে এর প্রতিটি শীর্ষের মধ্যবর্তী রেখাংশের মধ্যবিন্দুত্রয় মোট এই নয়টি বিশেষ সমবৃত্তীয় বিন্দু দিয়ে যে বৃত্তটি অতিক্রম করে তাকে জ্যামিতির ভাষায় নববিন্দু বৃত্ত বলা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A8%E0%A6%AC%E0%A6%AC%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%81%20%E0%A6%AC%E0%A7%83%E0%A6%A4%E0%A7%8D%E0%A6%A4
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 56. QA-6625650738e9

- **Topic ID:** T27
- **Split:** train
- **Question:** ২০০০ সালে প্রায় ৭৮% শ্রমশক্তি সরকারী খাতে নিযুক্ত ছিল। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ২০০০ সালে প্রায় ৭৮% শ্রমশক্তি সরকারী খাতে নিযুক্ত ছিল।
- **Supporting Evidence:** ২০০০ সালে প্রায় ৭৮% শ্রমশক্তি সরকারী খাতে নিযুক্ত ছিল।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A6%BF%E0%A6%89%E0%A6%AC%E0%A6%BE%E0%A6%B0%20%E0%A6%85%E0%A6%B0%E0%A7%8D%E0%A6%A5%E0%A6%A8%E0%A7%80%E0%A6%A4%E0%A6%BF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 57. QA-58f4b5b883f2

- **Topic ID:** T27
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%80%E0%A6%B0%E0%A7%87%E0%A6%A8%20%E0%A6%9A%E0%A6%9F%E0%A7%8D%E0%A6%9F%E0%A7%8B%E0%A6%AA%E0%A6%BE%E0%A6%A7%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%AF%E0%A6%BC।
- **Supporting Evidence:** বীরেন্দ্রনাথ চট্টোপাধ্যায় (৩১ অক্টোবর, ১৮৮০―৬ এপ্রিল ১৯৩৭) একজন আন্তর্জাতিক খ্যাতিসম্পন্ন কমিউনিস্ট বিপ্লবী। চট্টো নামে বিপ্লবী মহলে পরিচিত ছিলেন।


বংশ পরিচয়
পিতা শিক্ষাবিদ ও ব্রাহ্ম সমাজ সংস্কারক অঘোরনাথ চট্টোপাধ্যায়। প্রথম ভারতীয় ডি এস সি। তার পৈতৃক বাড়ি ছিল অধুনা বাংলাদেশ রাষ্ট্রের মুন্সীগঞ্জ জেলার লৌহজং উপজেলার ব্রাক্ষণগাঁও গ্রামে (বর্তমানে গ্রামটি পদ্মা নদীতে বিলীন), থানা লৌহজং, বর্তমানে জেলা মুন্সিগঞ্জ। দিদি সরোজিনী নায়ডু দেশনেত্রী, ছোট বোন সুহাসিনী বোম্বাই ট্রেড ইউনিয়নের সংগঠক। অপ...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%80%E0%A6%B0%E0%A7%87%E0%A6%A8%20%E0%A6%9A%E0%A6%9F%E0%A7%8D%E0%A6%9F%E0%A7%8B%E0%A6%AA%E0%A6%BE%E0%A6%A7%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%AF%E0%A6%BC
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.39 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.39; evidence:no_evidence_match

---

### 58. QA-e584b90e3422

- **Topic ID:** T28
- **Split:** train
- **Question:** এ আইন দ্বারা চৌদ্দ বছরের কম বয়সী শিশুদের কারখানায় কাজ করা সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এ আইন দ্বারা চৌদ্দ বছরের কম বয়সী শিশুদের কারখানায় কাজ করা, খনিতে ষোল বছরের কম বযসী শিশুদের নিযুক্ত করাকে নিষিদ্ধ করা হয়।
- **Supporting Evidence:** এ আইন দ্বারা চৌদ্দ বছরের কম বয়সী শিশুদের কারখানায় কাজ করা, খনিতে ষোল বছরের কম বযসী শিশুদের নিযুক্ত করাকে নিষিদ্ধ করা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A6%BF%E0%A6%9F%E0%A6%BF%E0%A6%82-%E0%A6%93%E0%A6%AF%E0%A6%BC%E0%A7%87%E0%A6%A8%20%E0%A6%86%E0%A6%87%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 59. QA-ff639a8b84f1

- **Topic ID:** T28
- **Split:** validation
- **Question:** ২০১৫ সালে তিনি সমাজ বিষয়ক ও শ্রম মন্ত্রী হয়েছিলেন এবং ২০১৬ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ২০১৫ সালে তিনি সমাজ বিষয়ক ও শ্রম মন্ত্রী হয়েছিলেন এবং ২০১৬ সালের মন্ত্রিসভা রদবদলে তাকে অর্থনৈতিক বিষয়ক মন্ত্রী হিসেবেও দায়িত্ব দেয়া হয়।
- **Supporting Evidence:** ২০১৫ সালে তিনি সমাজ বিষয়ক ও শ্রম মন্ত্রী হয়েছিলেন এবং ২০১৬ সালের মন্ত্রিসভা রদবদলে তাকে অর্থনৈতিক বিষয়ক মন্ত্রী হিসেবেও দায়িত্ব দেয়া হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B9%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%A6%20%E0%A6%B8%E0%A6%BE%E0%A6%AC%E0%A7%87%E0%A6%B9%20%E0%A6%AC%E0%A6%BE%E0%A6%B0%E0%A6%BE%E0%A6%95%20%E0%A6%86%E0%A6%B2-%E0%A6%B8%E0%A6%BE%E0%A6%AC%E0%A7%87%E0%A6%B9
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 60. QA-8cb0aecfaa3b

- **Topic ID:** T29
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%8D%E0%A6%B0%E0%A7%81%E0%A6%A8%E0%A6%BE%E0%A6%87%E0%A6%AF%E0%A6%BC%E0%A7%87%E0%A6%B0%20%E0%A6%AA%E0%A6%BE%E0%A6%B8%E0%A6%AA%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%9F।
- **Supporting Evidence:** ব্রুনাইয়ের পাসপোর্ট আন্তর্জাতিক ভ্রমণের উদ্দেশ্যে ব্রুনাইয়ের নাগরিকদের প্রদান করা হয়।
ব্রুনাই হচ্ছে একমাত্র দেশ যার নাগরিকরা ভিসা ছাড়া চীন, রাশিয়া, সেনজেন এলাকা এবং  যুক্তরাষ্ট্রে ভ্রমণ করতে পারে।


ভাষা
উপাত্ত পাতা/তথ্য পাতা মালয় এবং ইংরেজি ভাষায় প্রিন্ট করা থাকে।


বৈধতা
ব্রুনাইয়ের পাসপোর্টের ৫ বছর সময়সীমা পর‍্যন্ত বৈধতা থাকে। বিদেশে ভ্রমণের ক্ষেত্রে পাসপোর্টের মেয়াদ কমপক্ষে ছয়মাস থাকতে হবে।


বায়োমেট্রিক পাসপোর্ট
২০০৮ সাল থেকে, ব্রুনাইয়ের প্রতিটি পাসপোর্টে বায়োমেট্রিক বৈশিষ্ট্য ...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%8D%E0%A6%B0%E0%A7%81%E0%A6%A8%E0%A6%BE%E0%A6%87%E0%A6%AF%E0%A6%BC%E0%A7%87%E0%A6%B0%20%E0%A6%AA%E0%A6%BE%E0%A6%B8%E0%A6%AA%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%9F
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.38 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.38; evidence:no_evidence_match

---

### 61. QA-3c1951851277

- **Topic ID:** T29
- **Split:** validation
- **Question:** বহির্বিশ্বে একটি সার্বভৌম রাষ্ট্রসত্ত্বার যে-প্রকাশ ও ভাবমূর সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বহির্বিশ্বে একটি সার্বভৌম রাষ্ট্রসত্ত্বার যে-প্রকাশ ও ভাবমূর্তি, তার মূল ভিত্তিপ্রস্তর হলো রাষ্ট্রের পররাষ্ট্রনীতি।
- **Supporting Evidence:** বহির্বিশ্বে একটি সার্বভৌম রাষ্ট্রসত্ত্বার যে-প্রকাশ ও ভাবমূর্তি, তার মূল ভিত্তিপ্রস্তর হলো রাষ্ট্রের পররাষ্ট্রনীতি।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%87%E0%A6%B6%20%E0%A6%AE%E0%A6%A8%E0%A7%8D%E0%A6%A4%E0%A7%8D%E0%A6%B0%E0%A6%95%20%28%E0%A6%AD%E0%A6%BE%E0%A6%B0%E0%A6%A4%29
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 62. QA-1b9ce841c087

- **Topic ID:** T30
- **Split:** train
- **Question:** ৠ (নাম: দীর্ঘ ঋ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ৠ (নাম: দীর্ঘ ঋ, আধ্বব: /d̪irɡʱo ri/) বাংলা-অসমীয় বর্ণমালার একটি স্বরবর্ণ।
- **Supporting Evidence:** ৠ (নাম: দীর্ঘ ঋ, আধ্বব: /d̪irɡʱo ri/) বাংলা-অসমীয় বর্ণমালার একটি স্বরবর্ণ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A7%A0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 63. QA-5384e674567c

- **Topic ID:** T30
- **Split:** validation
- **Question:** তিনি নেপাল ভাষায় সর্বপ্রথম দৈনিক সংবাদপত্র চালু করেন। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** তিনি নেপাল ভাষায় সর্বপ্রথম দৈনিক সংবাদপত্র চালু করেন।
- **Supporting Evidence:** তিনি নেপাল ভাষায় সর্বপ্রথম দৈনিক সংবাদপত্র চালু করেন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AB%E0%A6%A4%E0%A7%8D%E0%A6%A4%E0%A7%87%E0%A6%AC%E0%A6%BE%E0%A6%B9%E0%A6%BE%E0%A6%A6%E0%A7%81%E0%A6%B0%20%E0%A6%B8%E0%A6%BF%E0%A6%82%E0%A6%B9
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 64. QA-f78f0d980669

- **Topic ID:** T31
- **Split:** train
- **Question:** banglaacademy.org.bd। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** banglaacademy.org.bd।
- **Supporting Evidence:** banglaacademy.org.bd।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%20%E0%A6%8F%E0%A6%95%E0%A6%BE%E0%A6%A1%E0%A7%87%E0%A6%AE%E0%A6%BF%20%E0%A6%B8%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A4%E0%A7%8D%E0%A6%AF%20%E0%A6%AA%E0%A7%81%E0%A6%B0%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A6%BE%E0%A6%B0%20%E0%A6%AC%E0%A6%BF%E0%A6%9C%E0%A6%AF%E0%A6%BC%E0%A7%80%E0%A6%A6%E0%A7%87%E0%A6%B0%20%E0%A6%A4%E0%A6%BE%E0%A6%B2%E0%A6%BF%E0%A6%95%E0%A6%BE%20%28%E0%A7%A7%E0%A7%AF%E0%A7%AD%E0%A7%A6-%E0%A7%AD%E0%A7%AF%29
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ❌ | no_keyword_overlap |
| Natural Bengali | ❌ | low_bengali_ratio_0.00 |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.00; relevance:no_keyword_overlap

---

### 65. QA-e02561bf55a4

- **Topic ID:** T31
- **Split:** train
- **Question:** বাংলা একাডেমি সাহিত্য পুরস্কার ১৯৬০ সালে প্রবর্তিত একটি বাৎস সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বাংলা একাডেমি সাহিত্য পুরস্কার ১৯৬০ সালে প্রবর্তিত একটি বাৎসরিক সাহিত্য পুরস্কার।
- **Supporting Evidence:** বাংলা একাডেমি সাহিত্য পুরস্কার ১৯৬০ সালে প্রবর্তিত একটি বাৎসরিক সাহিত্য পুরস্কার।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%20%E0%A6%8F%E0%A6%95%E0%A6%BE%E0%A6%A1%E0%A7%87%E0%A6%AE%E0%A6%BF%20%E0%A6%B8%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A4%E0%A7%8D%E0%A6%AF%20%E0%A6%AA%E0%A7%81%E0%A6%B0%E0%A6%B8%E0%A7%8D%E0%A6%95%E0%A6%BE%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 66. QA-7ae33c01d0cb

- **Topic ID:** T32
- **Split:** train
- **Question:** পণ্ডিতমহলে "বেংলিশ ক্রিয়া" বলতে ইংরেজি শব্দ ও বাংলা ক্রিয়া সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** পণ্ডিতমহলে "বেংলিশ ক্রিয়া" বলতে ইংরেজি শব্দ ও বাংলা ক্রিয়া নিয়ে গঠিত কোনো যৌগিক ক্রিয়াকে বোঝায়, যেমন: "অ্যাক্সি‌ডেন্ট করা" (অর্থ "দুর্ঘটনায় শামিল হওয়া"), "ইন করা" (অর্থ "প্রবেশ করা") বা "কনফিউজ করা" (অর্থ "বিভ্রান্তি সৃষ্টি করা")।
- **Supporting Evidence:** পণ্ডিতমহলে "বেংলিশ ক্রিয়া" বলতে ইংরেজি শব্দ ও বাংলা ক্রিয়া নিয়ে গঠিত কোনো যৌগিক ক্রিয়াকে বোঝায়, যেমন: "অ্যাক্সি‌ডেন্ট করা" (অর্থ "দুর্ঘটনায় শামিল হওয়া"), "ইন করা" (অর্থ "প্রবেশ করা") বা "কনফিউজ করা" (অর্থ "বিভ্রান্তি সৃষ্টি করা")।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B0%E0%A7%87%E0%A6%9C%E0%A6%BF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 67. QA-f33b246b1335

- **Topic ID:** T32
- **Split:** train
- **Question:** ঊনবিংশ শতাব্দীতে আরবী থেকে বাংলায় পবিত্র কুরআন শরীফের অনুবা সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ঊনবিংশ শতাব্দীতে আরবী থেকে বাংলায় পবিত্র কুরআন শরীফের অনুবাদ শুরু হয়।
- **Supporting Evidence:** ঊনবিংশ শতাব্দীতে আরবী থেকে বাংলায় পবিত্র কুরআন শরীফের অনুবাদ শুরু হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%20%E0%A6%AD%E0%A6%BE%E0%A6%B7%E0%A6%BE%E0%A6%AF%E0%A6%BC%20%E0%A6%95%E0%A7%81%E0%A6%B0%E0%A6%86%E0%A6%A8%E0%A7%87%E0%A6%B0%20%E0%A6%85%E0%A6%A8%E0%A7%81%E0%A6%AC%E0%A6%BE%E0%A6%A6
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 68. QA-52e771111de7

- **Topic ID:** T33
- **Split:** train
- **Question:** ‌বৈশাখী মেলা বা বৈশাখের মেলা হচ্ছে এক‌টি বাঙা‌লি উৎসব মেলা সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ‌বৈশাখী মেলা বা বৈশাখের মেলা হচ্ছে এক‌টি বাঙা‌লি উৎসব মেলা, যা বাংলাদেশ এবং বাংলাদেশের বাইরে আয়োজিত হয়।
- **Supporting Evidence:** ‌বৈশাখী মেলা বা বৈশাখের মেলা হচ্ছে এক‌টি বাঙা‌লি উৎসব মেলা, যা বাংলাদেশ এবং বাংলাদেশের বাইরে আয়োজিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A7%88%E0%A6%B6%E0%A6%BE%E0%A6%96%E0%A7%80%20%E0%A6%AE%E0%A7%87%E0%A6%B2%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 69. QA-0d3b751781e1

- **Topic ID:** T33
- **Split:** validation
- **Question:** বিংশ শতাব্দীর শেষভাগে এটি প্রবর্তিত হয়। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বিংশ শতাব্দীর শেষভাগে এটি প্রবর্তিত হয়।
- **Supporting Evidence:** বিংশ শতাব্দীর শেষভাগে এটি প্রবর্তিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%99%E0%A7%8D%E0%A6%97%E0%A6%B2%20%E0%A6%B6%E0%A7%8B%E0%A6%AD%E0%A6%BE%E0%A6%AF%E0%A6%BE%E0%A6%A4%E0%A7%8D%E0%A6%B0%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 70. QA-b0380694ea51

- **Topic ID:** T34
- **Split:** train
- **Question:** এছাড়াও হিন্দুদের একটি বৃহৎ জনসংখ্যা রয়েছে সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এছাড়াও হিন্দুদের একটি বৃহৎ জনসংখ্যা রয়েছে, যার মধ্যে মিয়ানমারের তামিল ও বাঙালি হিন্দুরা সবচেয়ে বেশি জনসংখ্যার অংশিদারিত্ব করে।
- **Supporting Evidence:** এছাড়াও হিন্দুদের একটি বৃহৎ জনসংখ্যা রয়েছে, যার মধ্যে মিয়ানমারের তামিল ও বাঙালি হিন্দুরা সবচেয়ে বেশি জনসংখ্যার অংশিদারিত্ব করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%A8%E0%A6%AE%E0%A6%BE%E0%A6%B0%E0%A7%87%20%E0%A6%B9%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%81%E0%A6%A7%E0%A6%B0%E0%A7%8D%E0%A6%AE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 71. QA-289fc201336e

- **Topic ID:** T34
- **Split:** train
- **Question:** নেদারল্যান্ডসে হিন্দু সম্প্রদায়ের অর্থায়নে পাঁচটি হিন্দু স সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** নেদারল্যান্ডসে হিন্দু সম্প্রদায়ের অর্থায়নে পাঁচটি হিন্দু স্কুল রয়েছে, যেগুলোকে জাতীয় স্কুল হিসেবে গণ্য করা হয়।
- **Supporting Evidence:** নেদারল্যান্ডসে হিন্দু সম্প্রদায়ের অর্থায়নে পাঁচটি হিন্দু স্কুল রয়েছে, যেগুলোকে জাতীয় স্কুল হিসেবে গণ্য করা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A8%E0%A7%87%E0%A6%A6%E0%A6%BE%E0%A6%B0%E0%A6%B2%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%A8%E0%A7%8D%E0%A6%A1%E0%A6%B8%E0%A7%87%20%E0%A6%B9%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%81%E0%A6%A7%E0%A6%B0%E0%A7%8D%E0%A6%AE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 72. QA-428d93d3fce6

- **Topic ID:** T35
- **Split:** test
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%B0%E0%A6%BE%E0%A6%87%E0%A6%9F%20%E0%A6%B8%E0%A6%BE%E0%A6%87%E0%A6%A1%20%E0%A6%8F%E0%A6%A8%E0%A6%9C%E0%A6%BF%E0%A6%93।
- **Supporting Evidence:** ডান পাশের এনজিও ( আর্মেনীয়: Իրավունքի Կողմ     ) আর্মেনিয়ার প্রথম ট্রান্সজেন্ডার অধিকার সংগঠন এবং দক্ষিণ ককেশাস অঞ্চলের প্রথম ট্রান্স-নেতৃত্বাধীন সংগঠন।  রাইট সাইড এনজিও ২০১৬ সালে একটি বেসরকারি সংস্থা হিসেবে প্রতিষ্ঠিত হয়েছিল এবং এর সদর দপ্তর ইয়েরেভানে অবস্থিত। এর লক্ষ্য হল আর্মেনিয়ায় ট্রান্সজেন্ডার ব্যক্তি এবং যৌনকর্মীদের চাহিদা পূরণ এবং সমর্থন করা, তাদের মানবাধিকার সুরক্ষা প্রচার করা এবং ট্রান্সজেন্ডার এবং যৌনকর্ম সম্পর্কিত জননীতির পরিবর্তনের পক্ষে সমর্থন করা। 


সংগঠন
রাইট সাইড এনজিওটি ...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B0%E0%A6%BE%E0%A6%87%E0%A6%9F%20%E0%A6%B8%E0%A6%BE%E0%A6%87%E0%A6%A1%20%E0%A6%8F%E0%A6%A8%E0%A6%9C%E0%A6%BF%E0%A6%93
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.49 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.49; evidence:no_evidence_match

---

### 73. QA-13822701354e

- **Topic ID:** T35
- **Split:** train
- **Question:** এটি সমুদ্রপৃষ্ঠ থেকে প্রায় ৭৬০ মি (২ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এটি সমুদ্রপৃষ্ঠ থেকে প্রায় ৭৬০ মি (২,৪৯০ ফু) উচ্চতায় অবস্থিত।
- **Supporting Evidence:** এটি সমুদ্রপৃষ্ঠ থেকে প্রায় ৭৬০ মি (২,৪৯০ ফু) উচ্চতায় অবস্থিত।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%97%E0%A7%8B%E0%A6%AC%E0%A7%87%E0%A6%95%E0%A6%B2%E0%A6%BF%20%E0%A6%A4%E0%A7%87%E0%A6%AA%E0%A7%87
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 74. QA-956159484607

- **Topic ID:** T36
- **Split:** train
- **Question:** প্রতিবন্ধী জনগোষ্ঠীকে সমাজের মূল স্রোতধারায় সম্পৃক্ত করার জ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** প্রতিবন্ধী জনগোষ্ঠীকে সমাজের মূল স্রোতধারায় সম্পৃক্ত করার জন্য সামাজিক সচেতনতা ও আইনের শাসন প্রতিষ্ঠার মাধ্যমে দেশের সার্বিক উন্নয়ন সাধনের জন্য ফাউন্ডেশন নিরলসভাবে কাজ করছে।
- **Supporting Evidence:** প্রতিবন্ধী জনগোষ্ঠীকে সমাজের মূল স্রোতধারায় সম্পৃক্ত করার জন্য সামাজিক সচেতনতা ও আইনের শাসন প্রতিষ্ঠার মাধ্যমে দেশের সার্বিক উন্নয়ন সাধনের জন্য ফাউন্ডেশন নিরলসভাবে কাজ করছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9C%E0%A6%BE%E0%A6%A4%E0%A7%80%E0%A6%AF%E0%A6%BC%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%A4%E0%A6%BF%E0%A6%AC%E0%A6%A8%E0%A7%8D%E0%A6%A7%E0%A7%80%20%E0%A6%89%E0%A6%A8%E0%A7%8D%E0%A6%A8%E0%A6%AF%E0%A6%BC%E0%A6%A8%20%E0%A6%AB%E0%A6%BE%E0%A6%89%E0%A6%A8%E0%A7%8D%E0%A6%A1%E0%A7%87%E0%A6%B6%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 75. QA-9ea829a9acba

- **Topic ID:** T36
- **Split:** train
- **Question:** তিনি জাতিসংঘের নারী নির্বাহী পরিচালকের উপদেষ্টা গোষ্ঠীতে নিয সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** তিনি জাতিসংঘের নারী নির্বাহী পরিচালকের উপদেষ্টা গোষ্ঠীতে নিযুক্ত হয়েছেন।
- **Supporting Evidence:** তিনি জাতিসংঘের নারী নির্বাহী পরিচালকের উপদেষ্টা গোষ্ঠীতে নিযুক্ত হয়েছেন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A8%E0%A6%BF%E0%A6%A7%E0%A6%BF%20%E0%A6%97%E0%A7%8B%E0%A6%AF%E0%A6%BC%E0%A7%87%E0%A6%B2
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 76. QA-7047cf42a35b

- **Topic ID:** T37
- **Split:** train
- **Question:** পদ্মা সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** পদ্মা, মেঘনা ও ব্রহ্মপুত্র নদীত্রয়ের অববাহিকার বদ্বীপ এলাকায় অবস্থিত এই অপরূপ বনভূমি বাংলাদেশের খুলনা, সাতক্ষীরা ও বাগেরহাট জেলার কিছু অংশ এবং ভারতের পশ্চিমবঙ্গ রাজ্যের দুই জেলা উত্তর চব্বিশ পরগনা ও দক্ষিণ চব্বিশ পরগনা জুড়ে বিস্তৃত।
- **Supporting Evidence:** পদ্মা, মেঘনা ও ব্রহ্মপুত্র নদীত্রয়ের অববাহিকার বদ্বীপ এলাকায় অবস্থিত এই অপরূপ বনভূমি বাংলাদেশের খুলনা, সাতক্ষীরা ও বাগেরহাট জেলার কিছু অংশ এবং ভারতের পশ্চিমবঙ্গ রাজ্যের দুই জেলা উত্তর চব্বিশ পরগনা ও দক্ষিণ চব্বিশ পরগনা জুড়ে বিস্তৃত।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%81%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A6%B0%E0%A6%AC%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 77. QA-8abd147a2a2c

- **Topic ID:** T37
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%B8%E0%A6%BE%E0%A6%9C%E0%A7%87%E0%A6%95%20%28%E0%A6%A6%E0%A7%8D%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%B0%E0%A7%8D%E0%A6%A5%E0%A6%A4%E0%A6%BE%20%E0%A6%A8%E0%A6%BF%E0%A6%B0%E0%A6%B8%E0%A6%A8%29।
- **Supporting Evidence:** সাজেক বাংলাদেশের একটি দর্শনীয় স্থান। সাজেক  নিয়ে পাতাগুলো নিম্নরূপঃ

সাজেক উপত্যকা, রাঙ্গামাটি জেলার একটি উপত্যকা
সাজেক থানা, রাঙ্গামাটি জেলার একটি থানা
সাজেক ইউনিয়ন, রাঙ্গামাটি জেলার একটি ইউনিয়ন
সাজেক নদী, কাচালং নদীর অপর নাম
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A6%BE%E0%A6%9C%E0%A7%87%E0%A6%95%20%28%E0%A6%A6%E0%A7%8D%E0%A6%AC%E0%A7%8D%E0%A6%AF%E0%A6%B0%E0%A7%8D%E0%A6%A5%E0%A6%A4%E0%A6%BE%20%E0%A6%A8%E0%A6%BF%E0%A6%B0%E0%A6%B8%E0%A6%A8%29
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.38 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.38; evidence:no_evidence_match

---

### 78. QA-28c495651815

- **Topic ID:** T38
- **Split:** train
- **Question:** ইতিহাস
পদ্মা যমুনার মিলন মোহনায় গড়ে ওঠা বাংলাদেশের প্রাচীন সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ইতিহাস
পদ্মা যমুনার মিলন মোহনায় গড়ে ওঠা বাংলাদেশের প্রাচীন সমৃদ্ধ জনপদ পাবনা।
- **Supporting Evidence:** ইতিহাস
পদ্মা যমুনার মিলন মোহনায় গড়ে ওঠা বাংলাদেশের প্রাচীন সমৃদ্ধ জনপদ পাবনা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A6%BE%E0%A6%AC%E0%A6%A8%E0%A6%BE%20%E0%A6%B8%E0%A6%A6%E0%A6%B0%20%E0%A6%AA%E0%A7%8C%E0%A6%B0%E0%A6%B8%E0%A6%AD%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 79. QA-252168b0a8bc

- **Topic ID:** T38
- **Split:** validation
- **Question:** ২০১৭ সালের মাঝা মাঝি সময়ে বিমানবন্দরটির নির্মাণ সম্পূর্ণ হয সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ২০১৭ সালের মাঝা মাঝি সময়ে বিমানবন্দরটির নির্মাণ সম্পূর্ণ হয়।
- **Supporting Evidence:** ২০১৭ সালের মাঝা মাঝি সময়ে বিমানবন্দরটির নির্মাণ সম্পূর্ণ হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A6%BE%E0%A6%95%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%82%20%E0%A6%AC%E0%A6%BF%E0%A6%AE%E0%A6%BE%E0%A6%A8%E0%A6%AC%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 80. QA-fad6980c5055

- **Topic ID:** T39
- **Split:** train
- **Question:** এ বিষয়টি নিয়ে কুরআনে বিশেষভাবে আলোচনা করা হয়েছে। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এ বিষয়টি নিয়ে কুরআনে বিশেষভাবে আলোচনা করা হয়েছে।
- **Supporting Evidence:** এ বিষয়টি নিয়ে কুরআনে বিশেষভাবে আলোচনা করা হয়েছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%87%E0%A6%B8%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%80%20%E0%A6%89%E0%A6%A4%E0%A7%8D%E0%A6%A4%E0%A6%B0%E0%A6%BE%E0%A6%A7%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%B0%20%E0%A6%86%E0%A6%87%E0%A6%A8%E0%A6%B6%E0%A6%BE%E0%A6%B8%E0%A7%8D%E0%A6%A4%E0%A7%8D%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 81. QA-6ae9e9f52578

- **Topic ID:** T39
- **Split:** train
- **Question:** দাখিল পরীক্ষা হল বাংলাদেশের দাখিল মাদ্রাসার একটি সরকারি পরীক সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** দাখিল পরীক্ষা হল বাংলাদেশের দাখিল মাদ্রাসার একটি সরকারি পরীক্ষা, এটি বাংলাদেশ মাদ্রাসা শিক্ষাবোর্ডের অধীনে গ্রহণ করা হয়।
- **Supporting Evidence:** দাখিল পরীক্ষা হল বাংলাদেশের দাখিল মাদ্রাসার একটি সরকারি পরীক্ষা, এটি বাংলাদেশ মাদ্রাসা শিক্ষাবোর্ডের অধীনে গ্রহণ করা হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%A6%E0%A6%BE%E0%A6%96%E0%A6%BF%E0%A6%B2%20%E0%A6%AA%E0%A6%B0%E0%A7%80%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 82. QA-b3c14d792efc

- **Topic ID:** T40
- **Split:** train
- **Question:** হলদিয়া এনার্জি বিদ্যুৎ কেন্দ্রটি পশ্চিমবঙ্গ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** হলদিয়া এনার্জি বিদ্যুৎ কেন্দ্রটি পশ্চিমবঙ্গ এর পূর্ব মেদিনীপুর জেলার হলদিয়ার ঝিকুরখালি গ্রামে গড়ে উঠেছে।
- **Supporting Evidence:** হলদিয়া এনার্জি বিদ্যুৎ কেন্দ্রটি পশ্চিমবঙ্গ এর পূর্ব মেদিনীপুর জেলার হলদিয়ার ঝিকুরখালি গ্রামে গড়ে উঠেছে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B9%E0%A6%B2%E0%A6%A6%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%BE%20%E0%A6%8F%E0%A6%A8%E0%A6%BE%E0%A6%B0%E0%A7%8D%E0%A6%9C%E0%A6%BF%20%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%8D%E0%A6%AF%E0%A7%81%E0%A7%8E%20%E0%A6%95%E0%A7%87%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8D%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 83. QA-1f3d0b5b7432

- **Topic ID:** T40
- **Split:** train
- **Question:** এর জন্য তৈরি হয় কৃ্ত্রিম কাপ্তাই হ্রদ। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এর জন্য তৈরি হয় কৃ্ত্রিম কাপ্তাই হ্রদ।
- **Supporting Evidence:** এর জন্য তৈরি হয় কৃ্ত্রিম কাপ্তাই হ্রদ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A6%B0%E0%A7%8D%E0%A6%A3%E0%A6%AB%E0%A7%81%E0%A6%B2%E0%A7%80%20%E0%A6%AA%E0%A6%BE%E0%A6%A8%E0%A6%BF%20%E0%A6%AC%E0%A6%BF%E0%A6%A6%E0%A7%8D%E0%A6%AF%E0%A7%81%E0%A7%8E%20%E0%A6%95%E0%A7%87%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8D%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 84. QA-bb3666db637b

- **Topic ID:** T41
- **Split:** test
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%A8%E0%A6%BF%E0%A6%9F%E0%A6%BE%E0%A6%B0%E0%A6%BF%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%95%E0%A7%8C%E0%A6%B6%E0%A6%B2।
- **Supporting Evidence:** স্যানিটারি ইঞ্জিনিয়ারিং ,যা জনস্বাস্থ্য প্রকৌশল বা বর্জ্য জল প্রকৌশল নামেও পরিচিত, দ্বারা প্রধানত মানুষের বর্জ্য অপসারণ ও নিষ্পত্তির মাধ্যমে  নিরাপদ পানীয় জল সরবরাহ করার পাশাপাশি মানব সম্প্রদায়ের স্যানিটেশন উন্নয়নের জন্য ইঞ্জিনিয়ারিং পদ্ধতির প্রয়োগ করা বোঝায়। সাধারণত এটি সিভিল ইঞ্জিনিয়ারিংয়ের একটি শাখা এবং বর্তমানে পরিবেশগত প্রকৌশলের একটি উপশাখা , যা ১৯ শতকের মাঝামাঝি সময়ে ধারণা করা মায়াসমা  রোগ হ্রাসের দিকে গুরুত্ব আরোপ করে। এটি মূলত  গ্রেট ব্রিটেন  এবং বিশেষত লন্ডনের নিকাশী প্রবাহের...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%A8%E0%A6%BF%E0%A6%9F%E0%A6%BE%E0%A6%B0%E0%A6%BF%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%95%E0%A7%8C%E0%A6%B6%E0%A6%B2
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ❌ | low_bengali_ratio_0.40 |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** language:low_bengali_ratio_0.40; evidence:no_evidence_match

---

### 85. QA-3f01d75eee48

- **Topic ID:** T41
- **Split:** train
- **Question:** ঐতিহাসিকভাবে বাংলাদেশের পানির উৎসগুলি ছিল ভূপৃষ্ঠস্থিত সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ঐতিহাসিকভাবে বাংলাদেশের পানির উৎসগুলি ছিল ভূপৃষ্ঠস্থিত, ফলে এগুলি ব্যাকটেরিয়া ও অন্যান্য অণুজীব দ্বারা সংক্রমিত ছিল।
- **Supporting Evidence:** ঐতিহাসিকভাবে বাংলাদেশের পানির উৎসগুলি ছিল ভূপৃষ্ঠস্থিত, ফলে এগুলি ব্যাকটেরিয়া ও অন্যান্য অণুজীব দ্বারা সংক্রমিত ছিল।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%E0%A7%87%E0%A6%B0%20%E0%A6%AA%E0%A6%BE%E0%A6%A8%E0%A6%BF%20%E0%A6%B8%E0%A6%B0%E0%A6%AC%E0%A6%B0%E0%A6%BE%E0%A6%B9%20%E0%A6%93%20%E0%A6%AA%E0%A6%AF%E0%A6%BC%E0%A6%83%E0%A6%A8%E0%A6%BF%E0%A6%B7%E0%A7%8D%E0%A6%95%E0%A6%BE%E0%A6%B6%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 86. QA-d46051794cea

- **Topic ID:** T42
- **Split:** test
- **Question:** ক্লেশ উদ্বেগ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ক্লেশ উদ্বেগ, ভয়, রাগ, ঈর্ষা, ইচ্ছা, বিষণ্নতা ইত্যাদি মনের অবস্থাগুলোকে অন্তর্ভুক্ত করে।
- **Supporting Evidence:** ক্লেশ উদ্বেগ, ভয়, রাগ, ঈর্ষা, ইচ্ছা, বিষণ্নতা ইত্যাদি মনের অবস্থাগুলোকে অন্তর্ভুক্ত করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A7%8D%E0%A6%B2%E0%A7%87%E0%A6%B6%20%28%E0%A6%AC%E0%A7%8C%E0%A6%A6%E0%A7%8D%E0%A6%A7%E0%A6%A7%E0%A6%B0%E0%A7%8D%E0%A6%AE%29
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 87. QA-581782ecf77d

- **Topic ID:** T42
- **Split:** train
- **Question:** চর কুকরি-মুকরি বন্যপ্রাণী অভয়ারণ্য বাংলাদেশের দক্ষিণাঞ্চলের সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** চর কুকরি-মুকরি বন্যপ্রাণী অভয়ারণ্য বাংলাদেশের দক্ষিণাঞ্চলের ভোলা জেলার চরফ্যাশন উপজেলায় অবস্থিত একটি সংরক্ষিত বনাঞ্চল ও বন্যপ্রাণের অভয়ারণ্য।
- **Supporting Evidence:** চর কুকরি-মুকরি বন্যপ্রাণী অভয়ারণ্য বাংলাদেশের দক্ষিণাঞ্চলের ভোলা জেলার চরফ্যাশন উপজেলায় অবস্থিত একটি সংরক্ষিত বনাঞ্চল ও বন্যপ্রাণের অভয়ারণ্য।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%9A%E0%A6%B0%20%E0%A6%95%E0%A7%81%E0%A6%95%E0%A6%B0%E0%A6%BF-%E0%A6%AE%E0%A7%81%E0%A6%95%E0%A6%B0%E0%A6%BF%20%E0%A6%AC%E0%A6%A8%E0%A7%8D%E0%A6%AF%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%BE%E0%A6%A3%E0%A7%80%20%E0%A6%85%E0%A6%AD%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%B0%E0%A6%A3%E0%A7%8D%E0%A6%AF
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 88. QA-f20f0419dabe

- **Topic ID:** T43
- **Split:** train
- **Question:** ঝাল ও টক দুইয়ের সমাহার থাকায় এই পদটিকে অনেক সময় টক-ঝালও ব সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** ঝাল ও টক দুইয়ের সমাহার থাকায় এই পদটিকে অনেক সময় টক-ঝালও বলে।
- **Supporting Evidence:** ঝাল ও টক দুইয়ের সমাহার থাকায় এই পদটিকে অনেক সময় টক-ঝালও বলে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B9%E0%A6%B0%E0%A6%97%E0%A7%8C%E0%A6%B0%E0%A7%80
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 89. QA-35f0706878e0

- **Topic ID:** T43
- **Split:** train
- **Question:** রূপসা নদীর বাঁকে (ইংরেজি: Quiet Flows The River Rupsa) ২০২০  সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** রূপসা নদীর বাঁকে (ইংরেজি: Quiet Flows The River Rupsa) ২০২০ সালের একটি ঐতিহাসিক প্রেক্ষাপটসংশ্লিষ্ট জীবন কাহিনি ভিত্তিক বাংলাদেশি পূর্ণদৈর্ঘ্য চলচ্চিত্র।
- **Supporting Evidence:** রূপসা নদীর বাঁকে (ইংরেজি: Quiet Flows The River Rupsa) ২০২০ সালের একটি ঐতিহাসিক প্রেক্ষাপটসংশ্লিষ্ট জীবন কাহিনি ভিত্তিক বাংলাদেশি পূর্ণদৈর্ঘ্য চলচ্চিত্র।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B0%E0%A7%82%E0%A6%AA%E0%A6%B8%E0%A6%BE%20%E0%A6%A8%E0%A6%A6%E0%A7%80%E0%A6%B0%20%E0%A6%AC%E0%A6%BE%E0%A6%81%E0%A6%95%E0%A7%87
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 90. QA-c0e87934ec18

- **Topic ID:** T44
- **Split:** test
- **Question:** বিসিসি ১৯৮৩ সালে জাতীয় কম্পিউটার কমিটি (NCC) নামে পরিচিত ছি সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বিসিসি ১৯৮৩ সালে জাতীয় কম্পিউটার কমিটি (NCC) নামে পরিচিত ছিল এবং ১৯৯০ সালে জাতীয় সংসদের ৯নং আইন মাধ্যমে বাংলাদেশ কম্পিউটার কাউন্সিলে রূপান্তরিত হয়।
- **Supporting Evidence:** বিসিসি ১৯৮৩ সালে জাতীয় কম্পিউটার কমিটি (NCC) নামে পরিচিত ছিল এবং ১৯৯০ সালে জাতীয় সংসদের ৯নং আইন মাধ্যমে বাংলাদেশ কম্পিউটার কাউন্সিলে রূপান্তরিত হয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B6%20%E0%A6%95%E0%A6%AE%E0%A7%8D%E0%A6%AA%E0%A6%BF%E0%A6%89%E0%A6%9F%E0%A6%BE%E0%A6%B0%20%E0%A6%95%E0%A6%BE%E0%A6%89%E0%A6%A8%E0%A7%8D%E0%A6%B8%E0%A6%BF%E0%A6%B2
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 91. QA-cdc8d167b4ae

- **Topic ID:** T44
- **Split:** train
- **Question:** সংবাদপত্রের অনলাইন সংস্করণে ব্রেকিং নিউজ প্রচারের সুবিধা সম্ সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** সংবাদপত্রের অনলাইন সংস্করণে ব্রেকিং নিউজ প্রচারের সুবিধা সম্প্রচার সাংবাদিকতার সাথে সংবাদপত্রের প্রতিদ্বন্দ্বিতামূলক অবস্থান নিশ্চিত করে।
- **Supporting Evidence:** সংবাদপত্রের অনলাইন সংস্করণে ব্রেকিং নিউজ প্রচারের সুবিধা সম্প্রচার সাংবাদিকতার সাথে সংবাদপত্রের প্রতিদ্বন্দ্বিতামূলক অবস্থান নিশ্চিত করে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%85%E0%A6%A8%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%A8%20%E0%A6%B8%E0%A6%82%E0%A6%AC%E0%A6%BE%E0%A6%A6%E0%A6%AA%E0%A6%A4%E0%A7%8D%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 92. QA-59cffee3bb5a

- **Topic ID:** T45
- **Split:** train
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%97%E0%A7%8B%E0%A6%AA%E0%A6%A8%E0%A7%80%E0%A6%AF%E0%A6%BC%E0%A6%A4%E0%A6%BE।
- **Supporting Evidence:** গোপনীয়তা হলো কোনও ব্যক্তি বা গোষ্ঠীর নিজেকে অন্যদের থেকে বিচ্ছিন্ন করার অধিকার, নিজের সম্পর্কে তথ্য গোপন করার অধিকার এবং প্রয়োজনে ইচ্ছামতো নিজের সম্পর্কে তথ্য প্রকাশ করার অধিকার। গোপনীয়তার আওতা বা বিষয়বস্তু ভিন্ন সংস্কৃতিক পরিমন্ডলে বা ব্যক্তির বিবেচনায় ভিন্ন হতে পারে।
একজন ব্যক্তির কাছে যখন কোন কিছু গোপনীয় হয়, এটার অর্থ হলো ওই বিষয় বা বস্তুটি তার নিকট খুবই বিশেষ এবং সংবেদনশীল। গোপনীয়তার ক্ষেত্রটি অনেক সময় আংশিকভাবে নিরাপত্তার সাথে সাংঘর্ষিক, যেখানে তথ্যের যথাযথ ব্যবহারের উপায় এবং সুর...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%97%E0%A7%8B%E0%A6%AA%E0%A6%A8%E0%A7%80%E0%A6%AF%E0%A6%BC%E0%A6%A4%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** evidence:no_evidence_match

---

### 93. QA-df0a305916c8

- **Topic ID:** T45
- **Split:** train
- **Question:** একজন ব্যক্তির কাছে যখন কোন কিছু গোপনীয় হয় সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** একজন ব্যক্তির কাছে যখন কোন কিছু গোপনীয় হয়, এটার অর্থ হলো ওই বিষয় বা বস্তুটি তার নিকট খুবই বিশেষ এবং সংবেদনশীল।
- **Supporting Evidence:** একজন ব্যক্তির কাছে যখন কোন কিছু গোপনীয় হয়, এটার অর্থ হলো ওই বিষয় বা বস্তুটি তার নিকট খুবই বিশেষ এবং সংবেদনশীল।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%97%E0%A7%8B%E0%A6%AA%E0%A6%A8%E0%A7%80%E0%A6%AF%E0%A6%BC%E0%A6%A4%E0%A6%BE
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 94. QA-e8910b77dd01

- **Topic ID:** T46
- **Split:** test
- **Question:** লেখক-ডেভেলপারগণ বড় বা বিদেশী বাজারে পৌঁছানোর জন্য প্রকাশকদে সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** লেখক-ডেভেলপারগণ বড় বা বিদেশী বাজারে পৌঁছানোর জন্য প্রকাশকদের ব্যবহার করতে পারেন।
- **Supporting Evidence:** লেখক-ডেভেলপারগণ বড় বা বিদেশী বাজারে পৌঁছানোর জন্য প্রকাশকদের ব্যবহার করতে পারেন।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A6%AB%E0%A6%9F%E0%A6%93%E0%A6%AF%E0%A6%BC%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B0%20%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%95%E0%A6%BE%E0%A6%B6%E0%A6%95
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 95. QA-e1210378ab2b

- **Topic ID:** T46
- **Split:** validation
- **Question:** বাণিজ্যিক সফটওয়্যার মালিকানা সফটওয়্যার বা মুক্ত এবং উন্মুক সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বাণিজ্যিক সফটওয়্যার মালিকানা সফটওয়্যার বা মুক্ত এবং উন্মুক্ত উৎসের সফটওয়্যার হতে পারে৷


পটভূমি এবং চ্যালেঞ্জ
যদিও প্রোগ্রামিং দ্বারা সফটওয়্যার তৈরি সময় আর শ্রম-নিবিড় প্রক্রিয়া, যা ভৌত পণ্য তৈরির সাথে তুলনীয়।
- **Supporting Evidence:** বাণিজ্যিক সফটওয়্যার মালিকানা সফটওয়্যার বা মুক্ত এবং উন্মুক্ত উৎসের সফটওয়্যার হতে পারে৷


পটভূমি এবং চ্যালেঞ্জ
যদিও প্রোগ্রামিং দ্বারা সফটওয়্যার তৈরি সময় আর শ্রম-নিবিড় প্রক্রিয়া, যা ভৌত পণ্য তৈরির সাথে তুলনীয়।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BE%E0%A6%A3%E0%A6%BF%E0%A6%9C%E0%A7%8D%E0%A6%AF%E0%A6%BF%E0%A6%95%20%E0%A6%B8%E0%A6%AB%E0%A6%9F%E0%A6%93%E0%A6%AF%E0%A6%BC%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%B0
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 96. QA-450d9218f9d0

- **Topic ID:** T48
- **Split:** train
- **Question:** বিজ্ঞান হলো একটি পদ্ধতিগত শৃঙ্খলা সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** বিজ্ঞান হলো একটি পদ্ধতিগত শৃঙ্খলা, যা পরীক্ষাযোগ্য অনুমান ও ভবিষ্যদ্বাণীর মাধ্যমে জগত সম্পর্কে জ্ঞান গঠন ও সংগঠিত করে ।
- **Supporting Evidence:** বিজ্ঞান হলো একটি পদ্ধতিগত শৃঙ্খলা, যা পরীক্ষাযোগ্য অনুমান ও ভবিষ্যদ্বাণীর মাধ্যমে জগত সম্পর্কে জ্ঞান গঠন ও সংগঠিত করে ।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AC%E0%A6%BF%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 97. QA-e690328b807b

- **Topic ID:** T48
- **Split:** validation
- **Question:** সংজ্ঞানাত্মক বিজ্ঞান (ইংরেজি: Cognitive science) হচ্ছে মন সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** সংজ্ঞানাত্মক বিজ্ঞান (ইংরেজি: Cognitive science) হচ্ছে মন, মস্তিষ্ক ও বুদ্ধি (intelligence) সংক্রান্ত বৈজ্ঞানিক গবেষণা।
- **Supporting Evidence:** সংজ্ঞানাত্মক বিজ্ঞান (ইংরেজি: Cognitive science) হচ্ছে মন, মস্তিষ্ক ও বুদ্ধি (intelligence) সংক্রান্ত বৈজ্ঞানিক গবেষণা।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%B8%E0%A6%82%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%A8%E0%A6%BE%E0%A6%A4%E0%A7%8D%E0%A6%AE%E0%A6%95%20%E0%A6%AC%E0%A6%BF%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%A8
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

### 98. QA-1f9d69a78548

- **Topic ID:** T49
- **Split:** test
- **Question:** এই তথ্যগুলি কোথ থেকে নেওয়া হয়েছে?
- **Answer:** উইকিপিডিয়া বাংলা থেকে নেওয়া হয়েছে। নিবন্ধ: bn.wikipedia.org/wiki/%E0%A6%95%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%95%E0%A7%87%E0%A6%9F।
- **Supporting Evidence:** ক্রিকেট হচ্ছে ব্যাট ও বলের একটি দলীয় খেলা যাতে এগারোজন খেলোয়াড়বিশিষ্ট দুইটি দল অংশ নেয়। এই খেলাটির উদ্ভব হয় ইংল্যান্ডে। পরবর্তীতে ব্রিটিশ উপনিবেশগুলোসহ অন্যান্য দেশগুলোতে এই খেলা ব্যাপকভাবে প্রভাব বিস্তার লাভ করে চলছে। বর্তমানে ইংল্যান্ড, অস্ট্রেলিয়া, নিউজিল্যান্ড, দক্ষিণ আফ্রিকা, ভারত, পাকিস্তান, বাংলাদেশ, শ্রীলঙ্কা, ওয়েস্ট ইন্ডিজ, জিম্বাবুয়ে, আফগানিস্তান ও আয়ারল্যান্ড আন্তর্জাতিক অঙ্গনে ৫ দিনের টেস্ট ক্রিকেট ম্যাচ খেলে থাকে। ২০০৫ সাল থেকে জিম্বাবুয়ে স্বেচ্ছায় টেস্ট ক্রিকেট থেকে নিজে...
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%95%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%95%E0%A7%87%E0%A6%9F
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ❌ | no_evidence_match |

**Overall Status:** UNCERTAIN
**Failures:** evidence:no_evidence_match

---

### 99. QA-ec30392dc9c8

- **Topic ID:** T49
- **Split:** train
- **Question:** এ খেলায় উভয় দলেই এগারোজন খেলোয়াড় থাকে। সম্পর্কে এই নিবন্ধটি কী বলে?
- **Answer:** এ খেলায় উভয় দলেই এগারোজন খেলোয়াড় থাকে।
- **Supporting Evidence:** এ খেলায় উভয় দলেই এগারোজন খেলোয়াড় থাকে।
- **Source URL:** https://bn.wikipedia.org/wiki/%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%A5%E0%A6%AE-%E0%A6%B6%E0%A7%8D%E0%A6%B0%E0%A7%87%E0%A6%A3%E0%A7%80%E0%A6%B0%20%E0%A6%95%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%95%E0%A7%87%E0%A6%9F
- **License Evidence URL:** https://creativecommons.org/licenses/by-sa/3.0/

| Criterion | Result | Detail |
|-----------|--------|--------|
| Relevance | ✅ | ok |
| Natural Bengali | ✅ | ok |
| Completeness | ✅ | ok |
| Evidence Support | ✅ | ok |

**Overall Status:** PASS

---

