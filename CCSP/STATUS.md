# CCSP extraction — status

- 231 page images in `png/`; 1,000 questions extracted from the PDF text layer (8 chapters, none missing).
- `chapterN_questions_only.md` / `chapterN_questions_answers.md`: same format as ../CISSP.
- **No official answer key:** book pages 201–338 are missing from the PDF. All answers and child-level explanations were independently written. Not checked against the book's key.
- `REVIEW_FLAGGED.md`: 63 answers with the weakest support (incl. dated privacy-law questions).
- Incidental company/person names replaced in 7 questions; names that are the tested fact were kept.
- Rebuild: `python3 scripts/extract_questions.py`, then `python3 scripts/build_study.py`.
- Udemy CSV and JSON files built. Six scored tests contain 937 questions after individual review of 73 flagged items. Needs Wiley's permission, or originally written questions.
