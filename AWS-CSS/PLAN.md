# AWS Certified Security – Specialty (SCS-C03): research and plan

Researched 2026-12-14. Items marked **(own estimate)** are planning choices, not official figures.

## 1. Which exam to target

**SCS-C03 only.** SCS-C02 was used until 2025-12-01; SCS-C03 has been the exam since 2025-12-02
([exam guide, appendix][guide]). Any SCS-C01/C02 question must be checked against the C03 guide
before use: C03 removed ASFF from Task 1.1 and S3 static website hosting from Task 5.2, and added
topics such as GenAI guardrails (Skill 3.2.7), RCPs and declarative policies, and centralized root access.

## 2. The exam

| Item | Value | Status |
|---|---|---|
| Questions | 65: 50 scored + 15 unscored (not identified) | Official |
| Pass mark | 750 on a 100–1,000 scale, compensatory (no per-domain pass) | Official |
| Question types | Multiple choice (1 of 4), multiple response (2+ of 5+), ordering (3–5 items), matching (3–7 prompts) | Official |
| Guessing | Unanswered = wrong, no penalty for guessing | Official |
| Time | 170 minutes | Third-party, consistent across sources |
| Cost | 300 USD | Third-party, consistent across sources |
| Validity | 3 years | Third-party |
| Target candidate | 3–5 years securing cloud solutions | Official |

**Udemy limit:** Udemy practice tests support only multiple choice and multiple select. Ordering
and matching items will be written as multiple choice ("Which sequence…", "Which mapping…").

## 3. Domains and weights (official)

| # | Domain | Weight | Per 65-question test **(own estimate)** |
|---|---|---:|---:|
| 1 | Detection | 16% | 10 |
| 2 | Incident Response | 14% | 9 |
| 3 | Infrastructure Security | 18% | 12 |
| 4 | Identity and Access Management | 20% | 13 |
| 5 | Data Protection | 18% | 12 |
| 6 | Security Foundations and Governance | 14% | 9 |
| | **Total** | 100% | **65** |

## 4. Task statements and what to test

Task and skill names follow the official guide; the "cover" column lists the services and features
the guide names, plus **(own estimate)** items that commonly sit behind them.

### Domain 1: Detection (16%)
| Task | Skills | Cover |
|---|---|---|
| 1.1 Monitoring and alerting for an account or organization | 1.1.1–1.1.5 | GuardDuty (incl. org setup, protection plans), Security Hub CSPM (central configuration, aggregation), Security Lake, Macie, CloudWatch metrics/alarms/dashboards, EventBridge routing, Config conformance packs, SSM State Manager |
| 1.2 Logging solutions | 1.2.1–1.2.6 | Organization CloudTrail trail, CloudTrail Lake, central log-archive account, CloudWatch agent, Logs Insights, Athena, OpenSearch, Managed Grafana, VPC/TGW flow logs, Route 53 Resolver query logs, OCSF |
| 1.3 Troubleshoot monitoring and logging | 1.3.1–1.3.2 | Missing logs (bucket policy, KMS key policy, IAM), Lambda/API Gateway/CloudFront logging, CloudWatch agent config |

### Domain 2: Incident Response (14%)
| Task | Skills | Cover |
|---|---|---|
| 2.1 Design and test an IR plan | 2.1.1–2.1.4 | Runbooks, SSM OpsCenter/Automation/Incident Manager, pre-provisioned break-glass and forensic access, Shield Advanced (SRT, proactive engagement), FIS, Resilience Hub, Automated Forensics Orchestrator for EC2, Step Functions, Application Recovery Controller |
| 2.2 Respond to security events | 2.2.1–2.2.5 | EBS snapshots and memory capture, isolation SGs, revoking role sessions, compromised access keys, Detective for root cause, scoping GuardDuty/Security Hub findings, restore from backup |

### Domain 3: Infrastructure Security (18%)
| Task | Skills | Cover |
|---|---|---|
| 3.1 Network edge controls | 3.1.1–3.1.4 | AWS WAF (managed rules, rate-based, geo-match, JA3/JA4 fingerprint, Bot Control), CloudFront (OAC, headers, signed URLs), Shield Advanced, S3 CORS, IoT Core policies, third-party WAF rules |
| 3.2 Compute workload controls | 3.2.1–3.2.7 | EC2 Image Builder, hardened AMIs/containers, instance profiles vs execution roles, Inspector (EC2, ECR, Lambda), GuardDuty Runtime Monitoring, Patch Manager, Session Manager, EC2 Instance Connect (endpoint), CodeGuru Security, Q Developer, Bedrock Guardrails and OWASP Top 10 for LLMs |
| 3.3 Network security controls | 3.3.1–3.3.5 | SGs vs NACLs, Network Firewall (stateful/stateless, TLS inspection), Route 53 Resolver DNS Firewall, Site-to-Site VPN, Direct Connect + MACsec, Verified Access, segmentation, Network Access Analyzer, Inspector reachability |

### Domain 4: Identity and Access Management (20%)
| Task | Skills | Cover |
|---|---|---|
| 4.1 Authentication | 4.1.1–4.1.3 | IAM Identity Center (permission sets, external IdP, SCIM), Cognito user/identity pools, MFA, SAML/OIDC federation, STS (AssumeRole, session duration, external ID), S3 presigned URLs, Directory Service |
| 4.2 Authorization | 4.2.1–4.2.5 | Policy evaluation logic, identity vs resource policies, cross-account access, trust policies, permission boundaries, session policies, ABAC with tags, Verified Permissions (Cedar), IAM Roles Anywhere, Policy Simulator, IAM Access Analyzer (external, unused, internal access; policy generation and checks) |

### Domain 5: Data Protection (18%)
| Task | Skills | Cover |
|---|---|---|
| 5.1 Data in transit | 5.1.1–5.1.3 | ELB TLS policies, aws:SecureTransport, ACM, PrivateLink, gateway vs interface endpoints and endpoint policies, Client VPN, Verified Access, EMR/EKS/SageMaker inter-node encryption, Nitro encryption |
| 5.2 Data at rest | 5.2.1–5.2.4 | KMS vs CloudHSM, SSE-S3/SSE-KMS/DSSE-KMS/SSE-C, client-side encryption, S3 Bucket Keys, Object Lock (governance/compliance, legal hold), Glacier Vault Lock, lifecycle, AWS Backup (Vault Lock, logically air-gapped vaults), DLM, DataSync |
| 5.3 Secrets and keys | 5.3.1–5.3.5 | Secrets Manager rotation, imported key material (BYOK, expiry, rotation), external key store (XKS), AWS-generated vs imported material, multi-Region keys, key policies and grants, CloudWatch Logs and SNS data protection (masking), Private CA |

### Domain 6: Security Foundations and Governance (14%)
| Task | Skills | Cover |
|---|---|---|
| 6.1 Central account management | 6.1.1–6.1.5 | Organizations and OU design, Control Tower (landing zone, controls, Account Factory), SCPs, RCPs, AI opt-out and declarative policies, delegated administrators, centralized root access, root MFA, break-glass |
| 6.2 Secure, consistent deployment | 6.2.1–6.2.4 | CloudFormation StackSets, CloudFormation Guard, cfn-lint, tagging strategy and tag policies, Firewall Manager, Service Catalog, RAM |
| 6.3 Compliance evaluation | 6.3.1–6.3.3 | Config rules, aggregators and auto-remediation, Security Hub standards, Audit Manager, Artifact, Well-Architected Tool |

**Out of scope (official):** Amazon MWAA, AWS Payment Cryptography; also designing crypto
algorithms, packet-level analysis, overall architecture, end-user compute, training ML models.

## 5. Test structure: 6 tests x 65 = 390 questions (superseded: now 4 tests, see section 9) **(own estimate)**

Each test mirrors the real exam: 65 questions, 170 minutes, 75% pass mark (49 of 65).
About 20% of each test is multiple response ("Choose TWO/THREE").

| Test | D1 | D2 | D3 | D4 | D5 | D6 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1–6, each | 10 | 9 | 12 | 13 | 12 | 9 | 65 |
| **Total** | **60** | **54** | **72** | **78** | **72** | **54** | **390** |
| Share of bank | 15.4% | 13.8% | 18.5% | 20.0% | 18.5% | 13.8% | |

No question repeats between tests. Test 6 is the hardest (long multi-account scenarios).

## 6. Competition (Udemy)

The market is far bigger than for CAPA. Web search found about 20 SCS-C03 practice-test courses:

- Largest: "Practice Exams | AWS Certified Security Specialty | SCS-C03", about 19,200 students, 230 questions, rated 4.4 (about 1,000 ratings).
- Several have 6 tests and 300–400 questions, for example a 390-question course by Certiq Academy and a 350+-question course by Daniel Greg.
- Small entrants (130 questions, 4.7 rating from 54 ratings) still get ratings, so a well-made new course has room.

Udemy blocks direct page reads, so these figures come from search snippets.
**Possible edge:** C03-only content (RCPs, declarative policies, centralized root access, Security
Hub CSPM central configuration, GuardDuty Runtime Monitoring, Bedrock guardrails) and an
explanation for every wrong option.

## 7. Free questions found online

| Source | Questions | Version | Reuse |
|---|---|---|---|
| [savemycert/scs-c03-study-guide][smc] (GitHub) | 20, explanation per option | C03 | **CC-BY-4.0**: commercial use allowed with attribution. Best open source found. |
| [khanmaster/aws-scs-c03-quiz][khan] (GitHub) | 71 | Labelled C03 | MIT label, but questions match well-known SCS-C01 dump items (ELB Classic, "Security Engineer" wording). **Do not import.** |
| [9QIX/AdrianCantrill-SCS-C03][cant] (GitHub) | Hundreds | C03 | Labelled MIT, but appears to be a scrape of a paid course. **Do not use.** |
| [SrishtiSaurav22/aws-scs-c03-prep-repo][sri] (GitHub) | Notes, no question bank seen | C03 | CC-BY-SA-4.0 (share-alike; unsuitable for a paid course) |
| [Tutorials Dojo sample][td] + [free sampler][tds] | 10 + 20 | C03 | Study only, all rights reserved |
| [CertSafari][cs] | 35 free of 349+ | C03 | Study only |
| [Certland][cl] | 8 free of 340 | C03 | Study only |
| [Open Exam Prep][oep] | 100+ claimed | C03 | Study only |
| [Whizlabs free test][wz] | Free test | C03 | Study only |
| [TheServerSide][tss] | Sample set | Older | No licence seen |
| AWS official practice material (AWS Skill Builder) | Not checked | C03 | Reference only (AWS copyright) |

**Conclusion:** no large openly licensed C03 bank exists. As with CGRC, write the bank from the
official guide and AWS documentation. Use the CC-BY savemycert set only as a style and difficulty
benchmark, or import it with attribution.

## 8. Next steps

1. Write the bank by domain (`bank/d1..d6.txt`, one task per line as in CGRC), each answer checked against AWS docs.
2. Reuse `CGRC/scripts/build.py` and `validate.py`, adjusted for 6 domains and multiple-select.
3. Build the Udemy CSVs for 6 tests and run a full read-through for second defensible answers and outdated features.

[guide]: https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03.html
[smc]: https://github.com/savemycert/scs-c03-study-guide
[khan]: https://github.com/khanmaster/aws-scs-c03-quiz
[cant]: https://github.com/9QIX/AdrianCantrill-SCS-C03
[sri]: https://github.com/SrishtiSaurav22/aws-scs-c03-prep-repo
[td]: https://tutorialsdojo.com/aws-certified-security-specialty-scs-c03-sample-exam-questions/
[tds]: https://portal.tutorialsdojo.com/courses/free-aws-certified-security-specialty-practice-exams-sampler/
[cs]: https://www.certsafari.com/aws/scs-c03
[cl]: https://certland.net/exams/aws-certified-security-specialty-scs-c03/practice-questions/
[oep]: https://open-exam-prep.com/practice/aws-security-specialty-c03
[wz]: https://www.whizlabs.com/aws-certified-security-specialty/free-test/
[tss]: https://www.theserverside.com/blog/Coffee-Talk-Java-News-Stories-and-Opinions/AWS-Security-Specialty-Practice-Exams

## 9. Status (2026-12-14)

- Bank compacted to 260 questions (4 tests × 65; 55 multiple-select), built into `udemy/test1..4_udemy_import.csv` and per-domain `udemy/domain1..6_udemy_import.csv`. The 130 easiest, duplicate or least-verified questions are kept in `bank/reserve/` (not built).
- 17 questions in d2–d6 are adapted from SaveMyCert (CC BY 4.0); attribution is in each explanation and must also go in the course description. See `SOURCES.md`.
- Facts were checked against AWS documentation fetched on 2026-12-14 (see `SOURCES.md`), including features closed to new customers (CloudTrail Lake, Incident Manager, Audit Manager, SNS message data protection, Glacier Vault Lock).
- `scripts/check_bank.py`: 0 format errors; correct answer is uniquely the longest option in 15 of 320 single-answer questions.
- **Still to do:** a full read-through by a person, focused on second defensible answers and on facts the docs fetch could not confirm (Network Firewall details, Detective, Direct Connect MACsec, Control Tower control types, Q Developer scans).

### Update (2026-12-14): per-domain sets at 100 each
Per-domain Udemy files now have 100 questions each: the curated bank, plus bank/reserve, plus bank/extra.
bank/extra holds 210 MIT-licensed questions from RaduLupan/aws-security-specialty-study-guide (see SOURCES.md).
The 4 mock tests are unchanged (test1 md5 1bc3d139...). About 330 more filtered questions are still available from that repo if more are wanted.
Later the same day: bank/extra was expanded to every question that passed the filters (532 in total). Domain sets are now 160/137/186/153/179/107 = 922 questions. The mock tests are unchanged.
Rebalanced the "easy" questions (where the correct answer was the longest option) by hand and added them. bank/extra now holds 1201 questions. Domain sets are 298/200/338/282/275/198 = 1591 questions. The correct answer is uniquely the longest option in 15 of them (under 1%).

Update: quality cut and 6 tiered mock tests
- Domain sets were cut to the best questions only, at most 135 per domain: 132/93/133/135/134/113 = 740.
  - Selection favoured the source's exam-style scenario questions.
  - Near-duplicates were removed, along with about 110 trivia items (limits, version numbers, console details) and doubtful items (App Mesh, SNS data protection, unverifiable figures).
  - The full pool is kept in bank/extra_pool/. Domain sets no longer repeat mock-test questions.
- Mock tests: 6 tests of 65, built from bank + reserve (390), in exam domain proportions.
  - Within each domain, questions are ranked by difficulty: multi-answer count, stem and option length, MOST/BEST qualifiers, and the reserve pool counted as easier.
  - Tests 1-2 are the easiest third, 3-4 the middle (mixed), 5-6 the hardest. Test 5 has 28 multi-select questions and test 6 has 34.
