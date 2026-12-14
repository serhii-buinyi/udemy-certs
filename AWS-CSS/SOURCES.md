# Sources used for the question bank (read 2026-12-14)

## Imported questions (CC BY 4.0)
17 questions in d2–d6 are adapted from the **SaveMyCert SCS-C03 Study Guide**
(https://github.com/savemycert/scs-c03-study-guide, https://www.savemycert.com/), licensed
CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: options reordered, per-option
explanations merged into one explanation. Each imported question's explanation ends with the
attribution. **Put this attribution in the Udemy course description too.**

Not imported (copyrighted or scraped from paid courses): Tutorials Dojo, CertSafari, Certland,
Open Exam Prep, Whizlabs, khanmaster, 9QIX/AdrianCantrill. Reselling them on Udemy would infringe.

## Service availability changes that affect questions (verified in AWS docs)
| Feature | Status | Source |
|---|---|---|
| CloudTrail Lake | Closed to new customers from 2026-05-31 | https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html |
| SSM Incident Manager | Closed to new customers from 2025-11-07 | https://docs.aws.amazon.com/incident-manager/latest/userguide/incident-manager-availability-change.html |
| AWS Audit Manager | Closed to new customers | https://docs.aws.amazon.com/audit-manager/latest/userguide/what-is.html |
| SNS message data protection | Closed to new customers from 2026-04-30 | https://docs.aws.amazon.com/sns/latest/dg/sns-message-data-protection-availability-change.html |
| S3 Glacier (vault-based) and Vault Lock | Closed to new customers | https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock.html |
| Security Hub CSPM central configuration | Legacy; declarative policies recommended, cannot coexist | https://docs.aws.amazon.com/securityhub/latest/userguide/central-configuration-intro.html |
| SSE-C | Disabled by default on new buckets since April 2026 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html |

The bank does not use these as the correct answer for a new design. d1-25 was rewritten (it used CloudTrail Lake).

## AWS documentation pages used per domain
- **D2:** IAM revoke sessions (id_roles_use_revoke-sessions), OpsCenter, Shield SRT / proactive engagement (ddos-srt-*), FIS, Resilience Hub, ARC, GuardDuty Malware Protection, S3 Object Lock, AWSCompromisedKeyQuarantine.
- **D3:** WAF managed rule groups, CAPTCHA/Challenge, WAF logging; CloudFront OAC, signed URLs/cookies, field-level encryption, custom headers; S3 CORS; IoT policy variables; IMDS; Image Builder; ECS task roles; Inspector EC2/ECR/Lambda; Session Manager logging; EC2 Instance Connect Endpoint; Bedrock Guardrails; OWASP LLM Top 10 (genai.owasp.org); NACLs; DNS Firewall; Site-to-Site VPN; Verified Access; GuardDuty Runtime Monitoring.
- **D4:** Identity Center permission sets, ABAC, IdP, MFA; Cognito identity pools, RBAC, tokens, threat protection; STS AssumeRole, role chaining, external ID, regional endpoints; S3 presigned URLs; policy evaluation logic; KMS default key policy; condition keys; Verified Permissions; Roles Anywhere; Access Analyzer custom checks, findings, policy generation; Managed Microsoft AD troubleshooting.
- **D5:** ELB SSL policies, ALB mTLS, S3 security best practices, ACM DNS validation and renewal; S3/DynamoDB gateway endpoints; Client VPN auth; EMR and SageMaker in-transit encryption; KMS concepts, imported keys, rotation, XKS, CloudHSM key store, condition keys; S3 encryption, Bucket Keys, DSSE-KMS, Object Lock, MFA Delete; EFS lifecycle; FSx Lustre backups; Backup Vault Lock; DLM; DataSync; Secrets Manager rotation, replication, resource policies; CloudWatch Logs masking; Private CA; Signer; CloudTrail log validation.
- **D6:** Organizations SCPs, RCPs, declarative policies (EC2 attributes), tag, AI opt-out and backup policies, delegated-admin service list; Control Tower controls and Account Factory; root user / centralized root access; StackSets; Firewall Manager prerequisites; Service Catalog sharing; RAM sharing; Config conformance packs and remediation; Security Hub standards; Audit Manager; Artifact; Well-Architected lenses.

Full URLs are under https://docs.aws.amazon.com/ with the page names above.

## AWS Security Specialty Study Guide (Radu Lupan), MIT License

740 questions in bank/extra/ (the best, hand-reviewed subset; the full 1201-question pool is kept in bank/extra_pool/) (used only in the per-domain sets, not in the 4 mock tests) are adapted from
https://github.com/RaduLupan/aws-security-specialty-study-guide (README states all questions are original, written from AWS docs).
Adaptations: HTML removed, option-letter references replaced with option text, filtered (no deprecated services, no code blocks,
no near-duplicates of our bank). 669 of them originally had the correct answer as the longest option and were rebalanced by hand (correct answer shortened without changing its meaning, or wrong options lengthened); about 100 low-value or doubtful ones were dropped). Each explanation carries attribution and its AWS doc link.
The MIT license requires keeping this notice: put the copyright line in the course description too.

```
MIT License

Copyright (c) 2020-2026 Radu Lupan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
