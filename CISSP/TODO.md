# TODO — CISSP practice tests for Udemy

Read `STATUS.md` first for file conventions, page offsets, and the Udemy CSV format.

**Extraction, answers, and the Udemy build are all complete.**
1,286 questions transcribed and answered → **1,353 import-ready rows** across 12 CSVs.

---

## Remaining

- [ ] **Import Ch 2–12 to Udemy** — `udemy_json/chapterN_udemy_import.csv`.
      Ch 1 is already imported; Ch 8 was verified but not yet uploaded.
      Re-importing Ch 1 is *not* needed — if you do, it would duplicate the existing
      questions, since the regenerated file differs only cosmetically (6 scenario
      questions no longer repeat a redundant `(X scenario)` tag).
- [ ] Optional: decide whether to reinstate the 6 excluded **ordering** questions.
      They would need per-position rewrites ("Which is OSI layer 1?"), which reads
      weaker than the original: ch2 Q20, ch4 Q86, ch5 Q8, ch6 Q71, ch10 Q25, ch12 Q109.
- [ ] Optional: the 35 image-only questions could be revisited if the figures are
      redrawn or described; they are listed at the end of each chapter markdown.

## Regenerating

```
python3 scripts/build_udemy.py       # markdown -> udemy_json/*.json + *.csv
python3 scripts/validate_udemy.py    # 17 columns, option counts, index range, dupes
```

`build_udemy.py` is idempotent and holds the per-question stem templates for the 22
matching questions. Ch1's two templates match the wording already live on Udemy — do
not change them.

## Done

- [x] Questions transcribed for all 12 chapters (1,286)
- [x] Answers pass — all 1,089 remaining answers filled from the appendix and verified
- [x] Scenario inlining — all 134 shared-stem questions
- [x] Matching questions split into per-item multiple choice (+73 rows)
- [x] JSON + CSV generated and validated for all 12 chapters

## Not included in the CSVs

- 35 image-dependent questions whose answer depends on reading positions off an
  unlabeled figure.
- 6 ordering questions (listed above).
