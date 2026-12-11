# CGRC practice tests (built 2026-12-11)

## Exam
ISC2 outline effective 2024-06-15: 125 items, 3 hours, 700/1000 to pass, multiple choice plus advanced item types.

| # | Domain | Weight | Bank | Per full test |
|---|---|---:|---:|---:|
| 1 | Security and Privacy Governance, Risk Management, and Compliance Program | 16% | 80 | 20 |
| 2 | Scope of the System | 10% | 48 | 12 |
| 3 | Selection and Approval of Framework, Security, and Privacy Controls | 14% | 72 | 18 |
| 4 | Implementation of Security and Privacy Controls | 17% | 84 | 21 |
| 5 | Assessment/Audit of Security and Privacy Controls | 16% | 80 | 20 |
| 6 | System Compliance | 14% | 72 | 18 |
| 7 | Compliance Maintenance | 13% | 64 | 16 |
| | Total | 100% | 500 | 125 |

Full tests 1-4 reuse the 500 domain questions, each exactly once.

## Rebuild
Edit `bank/d1..d7.txt` (`task|question|correct|wrong|wrong|wrong|explanation`), then
`python3 -I scripts/build.py . && python3 -I scripts/validate.py .`

## Where the questions come from
All 500 were AI-written from the outline and the source standards; none are copied, recalled or leaked exam items.

Revision 2 (2026-12-11): 422 of 500 questions rewritten as harder, mostly scenario items; 78 kept, with weak wrong options replaced.
RMF roles, tasks, authorization, tailoring and categorization facts were spot-checked against SP 800-37r2, 800-53A, 800-53B, 800-137, 800-88r2 and FIPS 199.
Non-NIST check (2026-12-11): read against official text: GDPR, HIPAA 164.402/404, PCI DSS 4.0.1, FISMA, 32 CFR 170 and 2002, OMB A-130, IIA Three Lines, CNSSI 1253 (2014 edition), and a DOJ summary of E-Government Act s.208.
Secondary sources only (paid or blocked text): ISO/IEC 27001, COBIT, SOC 2. Volatile, recheck before each update: FedRAMP, CMMC, GDPR Digital Omnibus (72 hours still applies). A CGRC holder should review the bank before sale.

## Free CGRC questions found online (study only, do not import)
| Source | Free questions seen | Reuse |
|---|---|---|
| https://open-exam-prep.com/practice/isc2-cgrc | 10 (203+ claimed) | Personal, non-commercial only |
| https://www.certcrush.app/courses/isc2-cgrc/sample | 5 seen of 10 claimed | Personal, non-commercial only |
| https://certland.net/exams/cgrc-isc2-governance-risk-and-compliance/practice-questions/ | 8 (347 claimed) | Personal, non-commercial only |
| https://www.edusum.com/isc2/cap-certification-sample-questions | about 10 | No reproduction without permission |
| https://techexamlexicon-com.pages.dev/isc2/cgrc/sample-questions/ | 4 | All rights reserved |
| https://www.theserverside.com/blog/Coffee-Talk-Java-News-Stories-and-Opinions/ISC-CGRC-Exam-Questions-and-Answers | 75+ | No licence seen; from a rival Udemy course |

GitHub search: no openly licensed CGRC question bank found.

Full read-through (2026-12-11): all 500 questions reread by the AI author for second defensible answers, wrong terms and duplicates; RMF tasks, roles and key definitions checked against SP 800-37r2, 800-53B, 800-53Ar5, 800-34, 800-39, 800-137, FIPS 199 and CSF 2.0. Not yet reviewed by a CGRC-certified person.
