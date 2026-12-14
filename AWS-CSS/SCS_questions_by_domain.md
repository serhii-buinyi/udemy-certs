# AWS Certified Security - Specialty (SCS-C03): question bank by domain


## Domain 1: Detection

**1.** A payments workload runs on Amazon EC2 behind an Application Load Balancer and stores cardholder data in Amazon S3. The security team must detect credential exfiltration from the instances, crypto-mining and unusual S3 data access, with the least operational effort. Which service meets all three needs? _(skill 1.1.1)_

- A. Amazon GuardDuty with S3 Protection enabled
- B. Amazon Macie with automated sensitive data discovery
- C. Amazon Inspector with EC2 and Lambda scanning enabled
- D. AWS Config with managed rules for EC2 and S3

**Answer: A.** GuardDuty analyzes CloudTrail, VPC Flow Logs and DNS logs to find credential exfiltration and crypto-mining, and S3 Protection adds threat detection on S3 data events. Inspector finds vulnerabilities, not active threats. Macie classifies sensitive data. Config evaluates configuration, not behavior.

**2.** A company must know within minutes whenever any S3 bucket in its organization becomes publicly readable, and it must also find which buckets contain passport numbers. Which combination of services meets both requirements? _(skill 1.1.1)_

- A. Amazon Inspector for public access and AWS Config for passport numbers
- B. Amazon GuardDuty for public access and Amazon Inspector for passport numbers
- C. IAM Access Analyzer for public access and Amazon Macie for passport numbers
- D. AWS Trusted Advisor for public access and Amazon Detective for passport numbers

**Answer: C.** IAM Access Analyzer reports buckets shared publicly or outside the zone of trust, and Macie inspects object contents for sensitive data such as passport numbers. GuardDuty and Detective find threats and investigate them; neither classifies data. Inspector scans software vulnerabilities, and Config cannot read object contents.

**3.** A team runs containers on Amazon EKS with EC2 nodes. They want to detect a container that spawns a reverse shell or runs a crypto miner. Which capability provides this detection? _(skill 1.1.1)_

- A. GuardDuty EKS Protection with Kubernetes audit log monitoring alone
- B. GuardDuty Runtime Monitoring with the GuardDuty security agent on the nodes
- C. VPC Flow Logs delivered to CloudWatch Logs with a metric filter on outbound connections
- D. Amazon Inspector scanning of container images in Amazon ECR on push and continuously

**Answer: B.** Reverse shells and miners are process-level behavior, which only Runtime Monitoring sees through its agent. EKS audit log monitoring sees Kubernetes API calls, not processes inside containers. Inspector finds known CVEs in images before they run. Flow logs show connections but cannot identify the process or behavior.

**4.** A security engineer is defining monitoring requirements for a new serverless application built on Amazon API Gateway, AWS Lambda and Amazon DynamoDB. Which TWO data sources should be enabled so the team can investigate which client invoked which function and with what result? (Choose TWO) _(skill 1.1.1)_

- A. VPC Flow Logs for the Lambda function subnets
- B. Amazon Route 53 Resolver query logging
- C. API Gateway access logging to CloudWatch Logs
- D. S3 server access logging on the deployment bucket
- E. AWS CloudTrail data events for Lambda Invoke

**Answer: C, E.** API Gateway access logs record the caller, request and response status for each request, and CloudTrail Lambda data events record each Invoke call with the identity that made it. Lambda functions not attached to a VPC produce no flow logs, and flow logs carry no identity anyway. Resolver query logs show DNS lookups only. The deployment bucket's access logs do not cover runtime calls.

**5.** A company runs a fleet of EC2 instances that must keep a host-based intrusion detection agent running. The security team must detect within minutes when the agent process stops on any instance. Which TWO steps together meet this requirement? (Choose TWO) _(skill 1.1.2)_

- A. Enable EC2 detailed monitoring on every instance
- B. Create an AWS Config managed rule for the EC2 instance profile
- C. Configure the CloudWatch agent procstat plugin to publish a metric for the agent process
- D. Enable VPC Flow Logs and alert when the agent stops sending traffic
- E. Create a CloudWatch alarm that fires when the process count metric drops below 1

**Answer: C, E.** The procstat plugin of the CloudWatch agent reports metrics for named processes, and an alarm on that metric alerts when the process disappears. Detailed monitoring only shortens the interval of hypervisor metrics and cannot see processes. A Config rule checks configuration, not running processes. Flow logs are indirect and slow, and they do not show that a process stopped.

**6.** A company has 60 accounts in AWS Organizations across three Regions. The security team wants one place to see AWS Security Hub CSPM findings from all accounts and Regions, and one set of EventBridge rules to route them. What should they do? _(skill 1.1.3)_

- A. Use a delegated administrator with cross-Region aggregation, and create the rules in its home Region
- B. Export findings from every account and Region into Amazon S3 and query them on a schedule with Athena
- C. Create EventBridge rules in every member account and Region that forward findings to a central SNS topic
- D. Enable Security Hub CSPM in the management account only and invite each member account manually

**Answer: A.** With a delegated administrator, member findings flow to the administrator account, and cross-Region aggregation replicates findings from linked Regions into the home Region. One set of rules there then sees everything. Rules in every account and Region work, but they are much more effort. The management account should not be the administrator. An S3 export with Athena is not near real time.

**7.** An organization uses Amazon GuardDuty in all accounts. Findings must reach a single SIEM in the security account. GuardDuty is enabled in eight Regions. What must the team account for when designing the event routing? _(skill 1.1.3)_

- A. GuardDuty findings can only be exported through the console, so a scheduled script is required
- B. GuardDuty findings reach EventBridge only in the member account that produced them, never in the administrator account
- C. GuardDuty sends every finding to us-east-1 in the administrator account, so one rule there is enough
- D. Findings are Regional, so the administrator account needs a rule in each Region or Regional aggregation

**Answer: D.** GuardDuty is a Regional service, and findings are published to EventBridge in the Region where they are generated, including in the delegated administrator account for member findings. They are not centralized to us-east-1. Findings can be exported automatically to EventBridge and S3, so no scripts are needed.

**8.** A company wants to centralize security findings from Amazon GuardDuty, Amazon Inspector, Amazon Macie and a third-party vulnerability scanner in a normalized format. Which TWO actions meet this goal with the least custom code? (Choose TWO) _(skill 1.1.3)_

- A. Use AWS Config aggregators to collect the findings
- B. Enable AWS Security Hub CSPM, which ingests findings from the AWS services automatically
- C. Use the third-party product's Security Hub integration to send its findings
- D. Configure each service to write findings to its own CloudWatch Logs group
- E. Write a Lambda function per service that converts findings to JSON and stores them in DynamoDB

**Answer: B, C.** Security Hub CSPM automatically receives findings from GuardDuty, Inspector and Macie, and many third-party products have built-in integrations that send findings in the normalized format. Custom Lambda functions and separate log groups add code and do not normalize. Config aggregators collect configuration and compliance data, not findings from these services.

**9.** A security account is the delegated administrator for Amazon Detective. The team notices that new accounts that join the organization are not part of the behavior graph. What should they change? _(skill 1.1.3)_

- A. Create a new behavior graph for each new account
- B. Enable GuardDuty in each new account, because Detective membership always follows GuardDuty membership
- C. Move the new accounts into the same OU as the security account
- D. Turn on automatic enablement of new organization accounts in the Detective administrator account

**Answer: D.** Detective's organization configuration has a setting to enable new accounts automatically as member accounts. GuardDuty is a prerequisite for useful data but does not add accounts to the graph. A behavior graph is per administrator and Region, not per account. OU placement does not control Detective membership.

**10.** The security team must be notified whenever the root user of any account signs in to the console. CloudTrail already sends an organization trail to a CloudWatch Logs log group. What is the simplest solution? _(skill 1.1.4)_

- A. Enable GuardDuty in every account and wait for a Policy:IAMUser/RootCredentialUsage finding
- B. Create an AWS Config rule that checks whether the root user has active access keys
- C. Add a metric filter for root ConsoleLogin events and an alarm that notifies an SNS topic
- D. Run a daily Athena query on the CloudTrail bucket

**Answer: C.** A metric filter that matches userIdentity.type Root with eventName ConsoleLogin, plus an alarm, alerts within minutes; it is the CIS benchmark pattern. GuardDuty can report root usage, but it does not reliably alert on every root sign-in. The Config rule checks access keys, not sign-ins. A daily query is too slow.

**11.** A company wants to detect when the volume of data downloaded from a sensitive S3 bucket is far outside the normal pattern for that time of day, without choosing a fixed threshold. What should the engineer configure? _(skill 1.1.4)_

- A. An Amazon Macie custom data identifier for the bucket
- B. A CloudWatch anomaly detection alarm on the bucket's BytesDownloaded metric
- C. An S3 Lifecycle rule that transitions objects after one day
- D. A CloudWatch static threshold alarm on the bucket's NumberOfObjects storage metric

**Answer: B.** Anomaly detection learns the expected band for a metric, including daily patterns, and alarms when the value leaves the band. S3 request metrics such as BytesDownloaded must be enabled on the bucket. A static threshold is what the team wants to avoid, and NumberOfObjects does not measure downloads. Lifecycle rules manage storage. Macie classifies content.

**12.** A security engineer needs a dashboard that shows the trend of high-severity GuardDuty findings, Macie sensitive-data findings and failed Security Hub CSPM controls across the organization. Which TWO actions together provide this view? (Choose TWO) _(skill 1.1.4)_

- A. Use Amazon Inspector to aggregate the Macie findings
- B. Create a CloudWatch dashboard that reads the GuardDuty findings table in DynamoDB
- C. Send all three services' findings to Security Hub in the delegated administrator account
- D. Enable AWS Trusted Advisor organizational view
- E. Use the Security Hub summary dashboard and custom insights to group findings by severity and product

**Answer: C, E.** Security Hub receives GuardDuty and Macie findings along with its own control results, and its dashboard and insights group them by product, severity and account. GuardDuty does not store findings in DynamoDB. Trusted Advisor covers best-practice checks, not these findings. Inspector does not aggregate Macie findings.

**13.** Macie runs automated sensitive data discovery across 400 buckets. The data protection officer wants an alert only when Macie finds credit card numbers in a bucket that is publicly accessible. What is the most efficient design? _(skill 1.1.4)_

- A. A daily Macie classification job export to CSV for manual review
- B. An EventBridge rule that matches Macie financial findings on publicly accessible buckets and notifies SNS
- C. An AWS Config rule that checks bucket public access and emails the officer through Amazon SES
- D. A Lambda function that scans every object in every bucket daily with regular expressions for card numbers

**Answer: B.** Macie publishes findings to EventBridge, and sensitive data findings include the bucket's public access details, so an event pattern can match both conditions. A custom scanner duplicates Macie. A Config rule sees public access but not content. A manual review is slow and error-prone.

**14.** An organization wants to suppress GuardDuty findings caused by an approved internal vulnerability scanner that runs from a known set of EC2 instances. The findings must still be stored but must not generate alerts. What should the security team do? _(skill 1.1.4)_

- A. Create a GuardDuty suppression rule that matches the finding type and the scanner instance IDs
- B. Add the scanner IP addresses to a GuardDuty trusted IP list in every member account and Region
- C. Delete the findings with a scheduled Lambda function
- D. Disable GuardDuty in the subnets where the scanner runs

**Answer: A.** Suppression rules archive matching findings automatically: they are kept, but they are not sent to EventBridge or Security Hub. Trusted IP lists stop findings for traffic to those IPs entirely, and they are managed by the administrator account. GuardDuty cannot be disabled per subnet. Deleting findings removes evidence.

**15.** A company must check continuously that all accounts in its organization meet a set of 30 security configuration rules, with the same rules deployed and updated centrally. What is the most efficient approach? _(skill 1.1.5)_

- A. Deploy an organization conformance pack from the AWS Config delegated administrator account
- B. Deploy the same individual Config rules in each account with a CloudFormation template per account
- C. Enable AWS Trusted Advisor in every account
- D. Run a monthly script that calls the Config API in every account

**Answer: A.** Organization conformance packs deploy a set of Config rules and remediations to all member accounts from the management or delegated administrator account, and changes are made in one place. Per-account templates and scripts work, but they need more effort to keep in step. Trusted Advisor does not evaluate custom rule sets.

**16.** An engineer must automatically run a forensic investigation workflow each time GuardDuty raises a high-severity finding about an EC2 instance. Which TWO components are needed? (Choose TWO) _(skill 1.1.5)_

- A. An Amazon EventBridge rule that matches GuardDuty findings with severity of 7 or higher
- B. An AWS Step Functions state machine or Systems Manager Automation runbook as the rule target
- C. A CloudTrail Insights trail
- D. An AWS Config managed rule that checks GuardDuty is enabled
- E. An Amazon Macie classification job

**Answer: A, B.** EventBridge receives GuardDuty findings and filters on severity, then starts the workflow defined in Step Functions or SSM Automation. A Config rule only confirms that GuardDuty is on. CloudTrail Insights detects unusual API rates. Macie classifies S3 data and is unrelated to this workflow.

**17.** The security team wants AWS Security Hub CSPM to set the workflow status to SUPPRESSED for every finding from a specific control in the sandbox accounts, as soon as each finding is created. What is the most efficient way? _(skill 1.1.5)_

- A. Write a Lambda function that runs every hour and calls BatchUpdateFindings to set the matching findings to SUPPRESSED
- B. Create a Security Hub automation rule that matches the control ID and sandbox accounts and suppresses the findings
- C. Disable the control in the delegated administrator account for every account in the organization
- D. Use an AWS Config remediation action for the control

**Answer: B.** Automation rules update matching findings as Security Hub receives them, with no code. Disabling the control would remove it for production accounts too. A scheduled Lambda works, but it is late and adds code. Config remediation fixes the resource; it does not change finding status.

**18.** Regulators require that all API activity in every account be retained for seven years in a form that no one can alter or delete, and that it can be queried with SQL. Which solution meets the requirement with the least management? _(skill 1.2.1)_

- A. An organization trail to an S3 bucket with Object Lock in governance mode and MFA disabled
- B. An organization trail to an S3 bucket with Object Lock in compliance mode, queried with Athena
- C. A trail per account delivered to CloudWatch Logs log groups with a seven-year retention setting
- D. An organization trail delivered to an S3 bucket with an S3 Lifecycle rule that deletes objects after seven years

**Answer: B.** One organization trail covers every account, and S3 Object Lock in compliance mode stops anyone, including the root user, from deleting or overwriting the log objects before the retention date; Athena queries them with SQL. Per-account trails to CloudWatch Logs need far more management and the log groups can be deleted. A Lifecycle rule controls deletion but does not stop someone from deleting objects early. Governance mode can be bypassed by users with s3:BypassGovernanceRetention, so the logs are not immutable.

**19.** An organization trail delivers logs to an S3 bucket in the log archive account. The security team wants to be able to prove later that no log file was modified or deleted after delivery. Which feature should be enabled? _(skill 1.2.2)_

- A. CloudTrail Insights events
- B. CloudTrail log file integrity validation
- C. S3 Intelligent-Tiering on the log bucket
- D. S3 Transfer Acceleration on the log bucket

**Answer: B.** Log file validation creates signed digest files with SHA-256 hashes that can be validated with the AWS CLI to detect modified, deleted or unchanged files. Transfer Acceleration speeds up uploads. Insights detects unusual API activity. Intelligent-Tiering optimizes storage cost.

**20.** A security team wants all CloudWatch Logs from 40 workload accounts to be readable in a central monitoring account without copying the data, including running Logs Insights queries across accounts. What should they configure? _(skill 1.2.2)_

- A. A CloudWatch Logs subscription filter in each workload account that sends logs to an Amazon SQS queue
- B. CloudWatch cross-account observability linking the workload accounts to the monitoring account
- C. AWS RAM resource shares of the log groups with the monitoring account
- D. An S3 replication rule from each workload account's log bucket to the monitoring account

**Answer: B.** Cross-account observability links source accounts to a monitoring account so that logs, metrics and traces can be viewed and queried there without copying them. SQS is not a log destination for subscription filters. S3 replication copies data and does not cover log groups. Log groups cannot be shared through AWS RAM.

**21.** A company wants to stream CloudWatch Logs from all workload accounts into a central account in near real time for processing by a SIEM. Which TWO components are required? (Choose TWO) _(skill 1.2.2)_

- A. A CloudWatch Logs destination in the central account backed by Kinesis Data Streams or Amazon Data Firehose
- B. An AWS Config aggregator in the central account
- C. A subscription filter on each source log group that points to that destination
- D. An S3 export task scheduled every hour
- E. CloudTrail data events for CloudWatch Logs

**Answer: A, C.** Cross-account log streaming uses a logs destination in the receiving account, whose access policy allows the source accounts, and a subscription filter on each source log group. Export tasks are batch, not near real time. Config aggregators collect configuration data. CloudTrail data events do not move log contents.

**22.** A company has an organization trail. It now also needs to log data events only for S3 buckets tagged as containing sensitive data, to control cost. What is the best approach? _(skill 1.2.2)_

- A. Use advanced event selectors to log S3 data events only for the specific bucket ARNs
- B. Enable CloudTrail Insights on the trail
- C. Create a separate trail in each account that logs all data events for every S3 bucket
- D. Enable S3 data events for all buckets in the organization and filter them later with Athena

**Answer: A.** Advanced event selectors can include or exclude data events by fields such as the resource ARN, which limits cost to the buckets that matter. Logging all data events and filtering later costs more. Insights does not log data events. Per-account trails that log all data events are costly and harder to manage.

**23.** A company uses Amazon Security Lake. A third-party SIEM must read new security data as it arrives, directly from the S3 objects in the lake. What should the team create? _(skill 1.2.3)_

- A. A Security Lake subscriber with data access, notified of new objects
- B. An Athena workgroup set up for the SIEM vendor's AWS account
- C. A CloudTrail Lake federation for the SIEM
- D. A Security Lake custom source that the SIEM registers for its own account

**Answer: A.** A subscriber with data access receives notifications of new objects and can read them directly from S3. A subscriber with query access would instead use Lake Formation and Athena. A custom source sends data into the lake, not out. CloudTrail Lake federation applies to CloudTrail Lake, not Security Lake.

**24.** An on-premises intrusion detection system must send its alerts into Amazon Security Lake. What format must the data be in? _(skill 1.2.3)_

- A. Raw syslog text files
- B. ASFF JSON findings in the Security Hub format
- C. OCSF records stored as Apache Parquet
- D. CEF records in gzip-compressed CSV files

**Answer: C.** Custom sources in Security Lake must write data that follows the Open Cybersecurity Schema Framework, in Apache Parquet. Raw syslog and CEF would first need conversion. ASFF is the Security Hub CSPM findings format, not the Security Lake storage format.

**25.** A company runs Security Lake in five Regions. Analysts want to query all data from a single Region, and the company wants to keep detailed data for 90 days in standard storage and then move it to a cheaper class. Which TWO settings should be configured? (Choose TWO) _(skill 1.2.3)_

- A. Rollup Regions that contribute data to one aggregation Region
- B. Cross-account observability for each Region
- C. A CloudTrail Lake event data store in each Region
- D. Lifecycle settings with a storage class transition and expiration
- E. Amazon Detective behavior graphs in each Region

**Answer: A, D.** Rollup Regions consolidate data from contributing Regions into one Region, and Security Lake lifecycle settings move data to other storage classes and expire it. Cross-account observability is a CloudWatch feature. CloudTrail Lake and Detective do not control Security Lake storage.

**26.** A CloudTrail organization trail writes to S3, and the security team queries it with Athena. Queries over three years of data are slow and expensive. What is the most effective improvement? _(skill 1.2.4)_

- A. Convert the log objects to the S3 One Zone-IA storage class
- B. Enable S3 Transfer Acceleration on the bucket that holds the logs
- C. Use partition projection on account, Region and date, and filter on them
- D. Increase the Athena workgroup's per-query data usage control limit

**Answer: C.** Partitioning by account, Region and date, with projection so that partitions need no manual loading, lets Athena scan only the relevant objects. The storage class does not reduce scanning. A higher usage limit raises cost without making queries faster. Transfer Acceleration affects uploads, not queries.

**27.** A security analyst needs to find which IAM principal deleted a security group and what other actions the same principal took in the next hour. Logs are in CloudWatch Logs from an organization trail. Which TWO steps help? (Choose TWO) _(skill 1.2.4)_

- A. Run a CloudWatch Logs Insights query that filters eventName DeleteSecurityGroup and shows userIdentity.arn
- B. Check Trusted Advisor for deleted resources
- C. Open the AWS Config timeline of the security group to see the deleting principal
- D. Run a second Logs Insights query filtered by that principal ARN over the next hour, sorted by eventTime
- E. Query VPC Flow Logs for the security group ID

**Answer: A, D.** Logs Insights can query CloudTrail JSON fields directly: first to find the principal, then to list its later actions. Flow logs contain no API calls. The Config timeline links to the CloudTrail event, but it shows configuration and not the principal's other actions. Trusted Advisor does not track deletions.

**28.** A company receives a report that an EC2 instance contacted a command-and-control domain three weeks ago. Route 53 Resolver query logs are in S3. Which query approach finds the instance most quickly? _(skill 1.2.4)_

- A. Search CloudTrail Event history for API calls that include the domain name
- B. Search the VPC Flow Logs with Athena for records that contain the domain name
- C. Query the resolver logs with Athena for the domain and return the srcids.instance field
- D. Run an Inspector network reachability assessment on all instances in the VPC

**Answer: C.** Resolver query logs record each DNS query with the source instance ID, and Athena can filter them by domain. CloudTrail does not log DNS queries. Flow logs contain IP addresses, not domain names. Inspector shows potential exposure, not past queries.

**29.** A company sends logs from AWS services, applications and on-premises firewalls to Amazon OpenSearch Service. The logs use different field names for the source IP. What is the most scalable way to normalize them before indexing? _(skill 1.2.5)_

- A. Use a Data Firehose stream with a Lambda transformation that maps fields to a common schema
- B. Create a separate OpenSearch domain for each log type and query them with cross-cluster search
- C. Use AWS Config advanced queries to rename fields
- D. Ask each application team to rename their log fields manually before they ship the logs

**Answer: A.** Firehose can call a Lambda function to transform each record, for example mapping fields to OCSF or ECS, before delivery to OpenSearch. Manual renaming does not scale. Separate domains make correlation harder. Config advanced queries query resource configuration and cannot transform logs.

**30.** A security team suspects data exfiltration through DNS tunneling from instances in a VPC that uses the Route 53 Resolver. Which log source shows the queried domain names? _(skill 1.2.6)_

- A. Route 53 Resolver query logs
- B. VPC Flow Logs
- C. CloudTrail management events
- D. Elastic Load Balancing access logs

**Answer: A.** Resolver query logs record each DNS query made by resources in the VPC. Flow logs do not record traffic to the Amazon-provided DNS server, and they do not contain domain names. CloudTrail does not log DNS queries. ELB logs cover requests to the load balancer.

**31.** A company uses VPC Flow Logs to investigate traffic to a NAT gateway. The default format shows only the NAT gateway's IP address as the source, not the private instance. What should they change? _(skill 1.2.6)_

- A. Switch the flow log destination from Amazon S3 to CloudWatch Logs for richer fields
- B. Enable flow logs on the internet gateway
- C. Enable DNS query logging on the NAT gateway
- D. Use a custom flow log format that includes pkt-srcaddr and pkt-dstaddr

**Answer: D.** The pkt-srcaddr and pkt-dstaddr fields show the original packet addresses for traffic through intermediate devices such as NAT gateways. Flow logs cannot be enabled on internet gateways. The destination does not change the fields. NAT gateways have no DNS query logging.

**32.** A company is concerned about DDoS and web attacks on its public API behind Amazon CloudFront and AWS WAF. Which TWO log sources should be enabled to investigate attacks? (Choose TWO) _(skill 1.2.6)_

- A. IAM Access Analyzer findings for the API
- B. AWS WAF logs showing which rule matched each request
- C. S3 server access logs for the application code bucket
- D. CloudFront standard or real-time logs showing client IPs and responses
- E. AWS Config history for the CloudFront distribution

**Answer: B, D.** WAF logs show each inspected request and the action taken, and CloudFront logs show every request served at the edge with client details. Config history tracks configuration changes, not traffic. Access Analyzer reports resource sharing. Server access logs of the code bucket are not related to API traffic.

**33.** A Lambda function runs successfully, but no log group or log streams appear in CloudWatch Logs. What is the most likely cause? _(skill 1.3.1)_

- A. The execution role is missing CloudWatch Logs permissions such as logs:PutLogEvents
- B. CloudTrail data events for Lambda are not enabled for the function
- C. The function has no reserved concurrency configured, so its logs are throttled
- D. The function is not attached to a VPC with a CloudWatch Logs endpoint

**Answer: A.** Lambda writes logs with its execution role, and the permissions in AWSLambdaBasicExecutionRole are required. Concurrency settings do not affect logging. Functions outside a VPC can still reach CloudWatch Logs. CloudTrail data events record Invoke calls and are unrelated to function logs.

**34.** An engineer enables execution logging on a REST API stage in Amazon API Gateway, but no execution logs appear. Other settings look correct. What should be checked first? _(skill 1.3.1)_

- A. Whether the API has a resource policy that allows CloudWatch Logs to write to it
- B. Whether the stage uses a custom domain name with a Regional endpoint
- C. Whether the API Gateway account settings in the Region have a CloudWatch Logs IAM role
- D. Whether AWS WAF is attached to the stage with logging enabled

**Answer: C.** For REST APIs, API Gateway writes execution logs with a Regional account-level CloudWatch role, which must be set in the API Gateway settings. A resource policy, WAF or a custom domain does not affect log delivery.

**35.** A team enables Application Load Balancer access logs to an S3 bucket encrypted with an AWS KMS customer managed key. No logs are delivered. What is the cause? _(skill 1.3.1)_

- A. ALB access logs can only be sent to CloudWatch Logs
- B. The destination bucket must be in a different Region from the load balancer
- C. The bucket must have S3 Versioning disabled
- D. ALB access logs support only SSE-S3 encryption on the destination bucket

**Answer: D.** ELB access log delivery requires the bucket to use SSE-S3 (Amazon S3 managed keys); SSE-KMS is not supported. The bucket must be in the same Region as the load balancer. Access logs go to S3. Versioning does not block delivery.

**36.** CloudTrail stopped delivering logs to an S3 bucket after the security team added SSE-KMS default encryption with a customer managed key. Which TWO causes are likely? (Choose TWO) _(skill 1.3.1)_

- A. The KMS key policy does not allow cloudtrail.amazonaws.com to use kms:GenerateDataKey*
- B. The bucket has S3 Versioning enabled
- C. The trail is not configured with the KMS key ARN
- D. The bucket uses the S3 Standard storage class
- E. The trail has log file validation enabled

**Answer: A, C.** To deliver encrypted logs, the trail must be configured with the key, and the key policy must allow CloudTrail to generate data keys, usually with conditions on the trail ARN. Versioning, log file validation and the storage class do not prevent delivery.

**37.** Logs from an application on EC2 appear in CloudWatch Logs, but the security team's metric filter for failed logins never increments, even when failed logins happen. What is the most likely cause? _(skill 1.3.2)_

- A. The log group has a retention period set
- B. The metric filter was created in the monitoring account instead of the source account
- C. The metric filter pattern does not match the exact format of the log lines
- D. The CloudWatch agent is not running

**Answer: C.** If logs arrive but the metric does not change, the pattern is the problem, for example a mismatched case or a JSON field name. Retention does not affect filtering. A stopped agent would mean no logs at all. The filter is shown on the source log group, so it is not in another account.

**38.** An organization trail shows events from all accounts, but a newly created member account has no CloudTrail data in the log archive bucket. Which TWO issues should be checked? (Choose TWO) _(skill 1.3.2)_

- A. Whether the account actually joined the organization rather than only receiving an invitation
- B. Whether the S3 bucket policy allows the organization trail to write under the organization ID prefix for all accounts
- C. Whether the new account has created its own trail
- D. Whether the new account has GuardDuty enabled
- E. Whether the account has an IAM user for CloudTrail

**Answer: A, B.** An organization trail logs only accounts that are members, and the bucket policy must allow writes under the organization's path. A member's own trail is not needed for the organization trail. GuardDuty and IAM users do not affect CloudTrail delivery.

**39.** A security team created an EventBridge rule in us-east-1 to catch GuardDuty findings, but it never fires for findings in eu-west-1. What should they do? _(skill 1.3.2)_

- A. Create a matching rule in eu-west-1, or send the events to us-east-1 cross-Region
- B. Change the rule to use the default event bus in the organization's management account
- C. Change the rule's event pattern to match source aws.securityhub instead
- D. Enable GuardDuty S3 Protection in us-east-1

**Answer: A.** GuardDuty findings are delivered to EventBridge in the Region where they occur, so the rule must exist in that Region, or events must be sent across Regions to a central bus. Changing accounts or enabling S3 Protection does not help. Switching to Security Hub could work only if cross-Region aggregation were set up, which the question does not say.

**40.** VPC Flow Logs delivered to CloudWatch Logs stopped after a log group was recreated. The flow log status shows an error about permissions. What is the most likely fix? _(skill 1.3.2)_

- A. Add a resource policy to the VPC that allows the flow log service to publish
- B. Restore the flow log's IAM role and its trust policy for vpc-flow-logs.amazonaws.com
- C. Enable S3 Versioning on the log bucket and restore the deleted log objects
- D. Recreate the VPC and its subnets from the CloudFormation template

**Answer: B.** Flow logs to CloudWatch Logs need an IAM role that the flow logs service can assume, with permissions to create log streams and put events. S3 versioning applies to S3 destinations. VPCs have no resource policies, and recreating the VPC is unnecessary.

**41.** A company exposes a public web application through Route 53 with failover routing to a secondary Region. The security team wants an alarm when the primary endpoint stops answering HTTPS correctly, even if the instances still pass EC2 status checks. What should they configure? _(skill 1.1.2)_

- A. A Route 53 health check on the HTTPS endpoint and a CloudWatch alarm on HealthCheckStatus
- B. An AWS Config rule that checks whether the instances are running
- C. An Amazon Inspector network reachability assessment of the instances behind the endpoint
- D. A CloudWatch alarm on the EC2 StatusCheckFailed metric with an automatic recover action

**Answer: A.** A Route 53 health check tests the endpoint as clients see it and publishes HealthCheckStatus to CloudWatch, where it can raise an alarm. EC2 status checks only test the host and the operating system. Config records configuration state, not availability. Inspector network reachability findings describe exposure, not health.

**42.** An application team wants to verify every five minutes that its login page loads, the TLS certificate is valid and the login flow completes. Failures must raise an alarm. Which solution requires the least custom infrastructure? _(skill 1.1.2)_

- A. Amazon CloudWatch Synthetics canaries with CloudWatch alarms on their success metric
- B. AWS Trusted Advisor checks on the load balancer
- C. A scheduled AWS Lambda function that runs curl against the page and writes the results to Amazon S3
- D. An Amazon EventBridge rule that triggers AWS Config to evaluate the endpoint

**Answer: A.** Synthetics canaries are managed scripts that run on a schedule, run real browser flows, check certificates and publish metrics that alarms can use. A custom Lambda with curl needs more code and cannot easily run a browser flow. Config does not test endpoints. Trusted Advisor checks configuration best practices, not page behavior.

**43.** A security team wants to be alerted when an AWS service issue affects resources in its accounts, for example a scheduled retirement of an EC2 host that runs a security appliance. What is the most direct way to receive these events? _(skill 1.1.2)_

- A. Create an AWS Config rule that checks the EC2 instance state
- B. Create an EventBridge rule that matches AWS Health events and targets an SNS topic
- C. Enable GuardDuty and filter for findings about hardware issues
- D. Create a CloudTrail trail and an alarm that searches it for EC2 host retirement API calls

**Answer: B.** AWS Health publishes account-specific events, including scheduled maintenance and retirements, to EventBridge. These are not API calls, so CloudTrail will not show them. GuardDuty reports threats, not hardware events. A Config rule would detect only the result, after the instance has stopped.

**44.** A company stores security events from AWS services and from on-premises firewalls. The analytics team wants them in one data lake in a standard open schema, partitioned by Region and account, without building ETL pipelines for the AWS sources. Which service should they use? _(skill 1.1.3)_

- A. Amazon Detective
- B. Amazon Security Lake
- C. AWS CloudTrail Lake
- D. AWS Audit Manager

**Answer: B.** Security Lake collects logs from AWS sources automatically, converts them to OCSF in Apache Parquet, and stores them in S3, partitioned by Region and account. Custom sources such as on-premises firewalls can also be added in OCSF. Detective is for investigation, not a data lake. CloudTrail Lake stores CloudTrail and some other audit events, not a general lake. Audit Manager collects audit evidence.

**45.** A GuardDuty finding of type UnauthorizedAccess:IAMUser/InstanceCredentialExfiltration.OutsideAWS appears. What does this finding indicate? _(skill 1.1.4)_

- A. An IAM user has signed in to the console from a country it has never used before
- B. Instance role credentials are being used from an IP address outside AWS
- C. An EC2 instance is making DNS queries to a known malicious domain
- D. An S3 bucket policy allows anonymous access from outside AWS

**Answer: B.** This finding means credentials created for an instance through its instance profile are being used from an external IP address, which suggests they were stolen, for example through SSRF. Unusual sign-in locations, malicious DNS queries and public bucket policies produce different finding types.

**46.** A security team wants every EC2 instance to collect software inventory every 30 minutes and to report whether the endpoint protection agent is installed, with no manual steps on new instances. Which Systems Manager capability should they use? _(skill 1.1.5)_

- A. State Manager associations that run Inventory and a compliance check on all managed instances
- B. Parameter Store parameters that hold the agent version
- C. Patch Manager patch baselines that list the agent package as an approved patch for every instance
- D. Session Manager sessions opened by an operator on a schedule

**Answer: A.** State Manager associations apply a configuration on a schedule to targets, including new instances that match the targets, and Inventory gathers installed software. Session Manager is interactive. Parameter Store stores values but does not check instances. Patch Manager patches operating systems and does not verify that an agent is present.

**47.** Every week an auditor needs evidence that all EBS volumes are encrypted. The company wants this assessment to run automatically and keep a history of results. Which solution is best? _(skill 1.1.5)_

- A. Run a weekly Inspector assessment on all instances
- B. Enable the AWS Config managed rule encrypted-volumes and keep the Config history
- C. Use Trusted Advisor's security checks in each account and save a screenshot of the results every week
- D. Enable CloudTrail data events for EBS

**Answer: B.** The encrypted-volumes managed rule evaluates each volume when it changes, and Config keeps the compliance history as evidence. Inspector scans software vulnerabilities, not volume encryption. CloudTrail data events for EBS direct APIs log snapshot access, not volume encryption state. Screenshots are manual and weak evidence.

**48.** A security team designs where to store different log types. Which TWO choices are appropriate? (Choose TWO) _(skill 1.2.1)_

- A. Store CloudTrail logs in a dedicated log archive account with S3 Object Lock
- B. Keep CloudTrail logs in the same account as the workloads with full admin access for developers
- C. Store VPC Flow Logs only on the EC2 instances that generated them
- D. Send application logs that need interactive search within seconds to CloudWatch Logs
- E. Send all logs to an SQS queue for long-term retention

**Answer: A, D.** A separate log archive account with Object Lock protects logs from tampering by workload administrators, and CloudWatch Logs gives fast interactive search for application logs. Flow logs are not stored on instances. Logs in the workload account with broad admin access can be deleted by an attacker. SQS keeps messages for at most 14 days.

**49.** An application on EC2 writes authentication logs to /var/log/secure. The security team needs these logs centralized and searchable, and to alert on repeated failed logins. Where should the logs be sent first? _(skill 1.2.1)_

- A. To VPC Flow Logs through the instance's elastic network interface
- B. To AWS Config as a custom configuration item
- C. To CloudWatch Logs through the CloudWatch agent
- D. To CloudTrail through the AWS CLI

**Answer: C.** Operating system log files are sent to CloudWatch Logs by the CloudWatch agent, where metric filters can count failed logins. CloudTrail records AWS API calls, not OS log files. Flow logs only capture IP traffic metadata. Config records resource configuration.

**50.** A team must record every read of objects in a bucket that contains medical images, including the identity of the caller, for a compliance audit. What should they enable? _(skill 1.2.1)_

- A. CloudTrail management events only
- B. AWS Config recording for S3 bucket resources
- C. CloudTrail data events for the bucket
- D. S3 Storage Lens

**Answer: C.** Object-level actions such as GetObject are data events, which a trail does not log by default and which identify the caller. Management events cover bucket-level operations such as PutBucketPolicy. Storage Lens gives aggregated usage metrics. Config records bucket configuration, not reads.

**51.** A company wants one CloudTrail trail that logs all accounts in AWS Organizations, including accounts created later, and that member accounts cannot stop or delete. What should the team create? _(skill 1.2.2)_

- A. An organization trail in the management account or a delegated administrator account
- B. An EventBridge rule in each account that forwards API calls to a central bus
- C. A trail in the log archive account with cross-account access to each member
- D. A multi-Region trail in each member account, protected by an SCP that denies StopLogging

**Answer: A.** An organization trail automatically applies to all current and future member accounts, and members can see it but cannot modify or delete it. Per-account trails protected by SCPs can work, but they are harder to manage. A trail in a member account cannot log other accounts. EventBridge forwarding is not a durable audit log.

**52.** The CloudWatch agent configuration must be identical on 2,000 EC2 instances and must be changed centrally. Where should the configuration be stored? _(skill 1.2.2)_

- A. In an S3 bucket from which each instance owner downloads the file manually after launch
- B. In the user data of each launch template, copied by hand into every new template version
- C. In a CloudFormation output value
- D. In Systems Manager Parameter Store, loaded with the AmazonCloudWatch-ManageAgent document

**Answer: D.** The agent can load its configuration from a Parameter Store parameter, and Systems Manager can push the change to the whole fleet. User data runs only at launch. Manual downloads do not scale. CloudFormation outputs are not read by the agent.

**53.** A security team must keep AWS WAF logs for 400 days at low cost but must also be able to query recent logs interactively. Which destination meets both needs? _(skill 1.2.3)_

- A. An Amazon SQS queue with the maximum retention period
- B. Amazon CloudWatch Logs with a 400-day retention period and no other storage
- C. AWS CloudTrail Lake
- D. Amazon Data Firehose delivering to Amazon S3, queried with Athena

**Answer: D.** Firehose to S3 is low-cost storage that can be kept for 400 days or more with Lifecycle rules, and Athena queries it on demand. CloudWatch Logs can keep the data, but ingestion and storage cost more at high WAF volumes. SQS keeps messages for at most 14 days. WAF traffic logs are not CloudTrail events.

**54.** An investigator needs to find all API calls made by a particular access key across the last 90 days in a single account, as fast as possible, with no setup. What should they use? _(skill 1.2.4)_

- A. A CloudWatch Logs Insights query on VPC Flow Logs
- B. An Athena table over the CloudTrail bucket with partition projection
- C. CloudTrail Event history filtered by access key
- D. Amazon Detective after enabling it today

**Answer: C.** Event history shows the last 90 days of management events in the Region with no setup, and it can be filtered by access key. Athena needs a table to be created first. Detective enabled today has no history to analyze. Flow logs do not record API calls.

**55.** A security team wants a summary of findings that groups failed controls by account and resource type across the organization. Where should they build it? _(skill 1.2.4)_

- A. The AWS Health Dashboard organizational view
- B. CloudTrail Event history in the management account
- C. Amazon Inspector dashboards opened separately in each member account
- D. Security Hub CSPM custom insights in the administrator account

**Answer: D.** Insights in Security Hub CSPM are saved groupings of findings, for example by account, resource type or control, and they cover all members in the administrator account. Inspector dashboards show vulnerability findings in one place, not control failures. Health and Event history do not hold control results.

**56.** An analyst wants to correlate VPC Flow Logs, CloudTrail and GuardDuty findings in one set of visualizations that the SOC can share, while data stays in its existing sources such as Athena and OpenSearch. Which service fits best? _(skill 1.2.5)_

- A. AWS Trusted Advisor dashboards
- B. Amazon QuickSight with all data copied into SPICE every minute
- C. AWS Systems Manager Explorer
- D. Amazon Managed Grafana with Athena and OpenSearch data sources

**Answer: D.** Managed Grafana queries data in place through data source plugins such as Athena, OpenSearch and CloudWatch, and builds shared dashboards. Copying all data into SPICE every minute does not keep it in place, and QuickSight cannot refresh that often. Trusted Advisor and Systems Manager Explorer do not show security logs.

**57.** A security team builds a Lambda-based pipeline that correlates IAM Identity Center sign-in events with later API calls by the same user. Which TWO practices make the correlation reliable? (Choose TWO) _(skill 1.2.5)_

- A. Join on a stable identifier such as the user's identity store ID or session principal rather than on display names
- B. Use the source IP address as the only join key
- C. Normalize all timestamps to UTC before comparing them
- D. Compare only the eventName field across log types
- E. Drop events that do not contain an access key ID

**Answer: A, C.** Stable identifiers and consistent UTC timestamps are the basis of correct correlation. Source IPs change and are shared behind NAT. Many events, such as console sign-ins, carry no access key. Event names differ between sources, so they cannot be the join key.

**58.** Traffic between 50 VPCs passes through AWS Transit Gateway. The network security team wants to see which VPC attachments exchange traffic, without enabling logs in every VPC. What should they enable? _(skill 1.2.6)_

- A. Traffic Mirroring on the transit gateway
- B. Route 53 Resolver query logging
- C. Transit gateway flow logs
- D. VPC Flow Logs on every subnet in each VPC

**Answer: C.** Transit gateway flow logs capture traffic metadata for the transit gateway and its attachments, configured in one place. Enabling flow logs in all 50 VPCs is the effort the team wants to avoid. Resolver logs show DNS only. Traffic Mirroring works on ENIs, not on transit gateways, and it copies packets, which is much heavier.

**59.** A Route 53 health check reports an HTTPS endpoint as unhealthy, but the application works for users. The instances sit behind security groups that allow only the corporate IP range. What is the most likely cause? _(skill 1.3.1)_

- A. The security group blocks the Route 53 health checker IP address ranges
- B. The endpoint needs a public SSL/TLS certificate issued by AWS Certificate Manager
- C. The health check must be created in the same Region as the monitored endpoint
- D. Route 53 health checks support only HTTP and TCP, not HTTPS endpoints

**Answer: A.** Route 53 health checkers connect from published IP ranges, which must be allowed to reach the endpoint. Health checks support HTTPS. They run from several global locations, not one Region. Any valid certificate works, and the check can skip certificate validation.

**60.** The CloudWatch agent on instances in a private subnet with no NAT gateway shows no metrics or logs in CloudWatch. The IAM role is correct. What is the best fix? _(skill 1.3.2)_

- A. Enable detailed monitoring on the instances in the private subnets
- B. Attach an Elastic IP address to each instance in the private subnets
- C. Install the SSM Agent on each instance
- D. Create interface VPC endpoints for CloudWatch Logs and CloudWatch

**Answer: D.** Without a NAT gateway, the agent needs interface endpoints (com.amazonaws.region.logs and com.amazonaws.region.monitoring) to reach the services. Elastic IPs do not help in a private subnet without an internet gateway route. Detailed monitoring does not affect the agent. The SSM Agent does not send CloudWatch agent data.


## Domain 2: Incident Response

**1.** A security team wants every GuardDuty finding of high severity to open a tracked operational work item that lists the affected resources and the runbooks that were run against it. The team already uses AWS Systems Manager. What should they use? _(skill 2.1.1)_

- A. Systems Manager Distributor, with a package that deploys the runbooks to all managed nodes
- B. Systems Manager Inventory, with a custom inventory type that records each finding
- C. Systems Manager OpsCenter, with EventBridge rules that create OpsItems from the findings
- D. Systems Manager Parameter Store, with one parameter per finding that stores its status and the owner

**Answer: C.** OpsCenter stores OpsItems that EventBridge rules and CloudWatch alarms can create automatically; each OpsItem lists related resources and keeps a record of the Automation runbooks run from it. Parameter Store holds configuration values, not work items. Inventory collects software and configuration data from nodes. Distributor packages software.

**2.** An organization has written runbooks as AWS Systems Manager Automation documents. Responders must be able to start them from an OpsItem with one click and see the results in the same place. What should they configure? _(skill 2.1.1)_

- A. Run the associated Automation runbooks directly from the OpsItem
- B. Create a Lambda function that polls OpsCenter every minute and starts the runbooks
- C. Export the runbooks to an S3 bucket and link the objects from each OpsItem
- D. Store the runbook steps in the OpsItem description so that responders paste them into AWS CloudShell

**Answer: A.** OpsCenter lets responders run Automation runbooks directly from an OpsItem and records the run results with it. Copying steps manually defeats automation. A polling Lambda adds code and delay. Links to S3 objects do not run anything.

**3.** A security architect is documenting an incident response plan aligned with the AWS Security Incident Response Guide. During which phase should the team create scoped responder IAM roles, stand up a dedicated forensics account, and register security contacts on every account? _(skill 2.1.1)_

- A. Post-incident activity
- B. Detection and analysis
- C. Containment, eradication, and recovery
- D. Preparation

**Answer: D.** Provisioning responder access, staging a forensics account, and registering contacts are all preparation activities — they must be in place before any event so responders are not building access mid-incident. Why the others are wrong: "Post-incident activity": Post-incident work is root-cause analysis and control iteration after the event; the forensics account and responder roles were needed long before this point. "Containment, eradication, and recovery": This phase executes the response using pre-staged roles and accounts. Creating IAM permissions or a forensics account here is slow and, if IAM itself is compromised, potentially dangerous. "Detection and analysis": This phase validates the signal and reconstructs who did what; it consumes the access and tooling prepared earlier rather than building it. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**4.** A company subscribes to AWS Shield Advanced and has Business Support. It wants the Shield Response Team (SRT) to be able to view its AWS WAF logs and update web ACLs during an attack. What must the company do? _(skill 2.1.2)_

- A. Create a role with the AWSShieldDRTAccessPolicy policy that trusts the SRT service
- B. Create IAM users for SRT engineers with AdministratorAccess and send them the credentials
- C. Share the AWS WAF web ACLs with the SRT account through AWS Resource Access Manager
- D. Enable CloudWatch cross-account observability so that the SRT can read the WAF logs from CloudWatch

**Answer: A.** SRT access is granted by a role that uses the AWSShieldDRTAccessPolicy managed policy and trusts drt.shield.amazonaws.com; the console can create it, or you can attach the policy to an existing role. Web ACLs are not shared through RAM for SRT. Long-term IAM users for outsiders break least privilege. Cross-account observability is not how SRT access works.

**5.** A company uses Shield Advanced to protect an Application Load Balancer and a CloudFront distribution. It wants the SRT to contact its team proactively when an event is detected. What must be in place for proactive engagement? _(skill 2.1.2)_

- A. AWS Firewall Manager policies for every account and an Enterprise On-Ramp support plan only
- B. A CloudWatch alarm on every protected resource that publishes to an SNS topic owned by the SRT
- C. An AWS WAF rate-based rule on every web ACL, and a support plan of Developer or higher
- D. A Route 53 health check for each protected resource, and at least one contact

**Answer: D.** Proactive engagement requires Business or Enterprise Support, a Route 53 health check associated with each protected resource so the SRT can judge the impact, and at least one contact (up to 10). Rate-based rules are good practice but are not the prerequisite, and Developer support is not enough. The SRT does not use customer SNS topics. Firewall Manager is optional.

**6.** A security team is building a break-glass process for an AWS Organizations environment where IAM Identity Center is the normal sign-in method. Identity Center or the external IdP might be unavailable during an incident. What is the recommended preparation? _(skill 2.1.2)_

- A. Disabling CloudTrail on the emergency accounts so that responders are not slowed down
- B. An Identity Center permission set with AdministratorAccess assigned to every engineer as a standing backup
- C. Root user access keys for each member account stored in a shared password manager
- D. A few emergency IAM users with MFA, alarms on any use and regular tests

**Answer: D.** Break-glass access should be limited, protected by MFA, monitored with alarms whenever it is used, and tested on a schedule. Root access keys should not exist. Broad standing administrator access defeats the purpose. Disabling logging removes accountability.

**7.** A company runs 40 accounts in AWS Organizations. In the last incident, responders waited three hours while an administrator wrote IAM permissions in the affected account. Responders work from a security tooling account and must now be able to investigate and contain in a member account within minutes, with no long-term credentials and no standing administrator rights. What should the security team do? _(skill 2.1.2)_

- A. Use a StackSet to create an IAM user per responder in each account, with investigation and containment permissions attached.
- B. Create an IAM Identity Center permission set that an administrator assigns to responders for the affected account when an incident opens.
- C. Use a StackSet to deploy a role with the AdministratorAccess policy to each account, trusting the security tooling account.
- D. Use a StackSet to deploy a role with investigation and containment permissions to each account, trusting the security tooling account.

**Answer: D.** Correct. The role exists before the incident, so responders assume it in minutes; it carries only investigation reads and targeted containment actions; it issues temporary credentials; and each AssumeRole call is recorded in CloudTrail, so every responder action is attributable. Why the others are wrong: "Create an IAM Identity Center permission set that an administrator assigns to responders for the affected account when an incident opens.": Identity Center gives temporary credentials, but the assignment is made by an administrator after the incident opens, which is the delay the team is trying to remove. The permission set would need to be assigned in advance. "Use a StackSet to create an IAM user per responder in each account, with investigation and containment permissions attached.": Pre-provisioned and scoped, but IAM users authenticate with passwords or long-term access keys, and 40 copies of every responder identity multiply the credentials an attacker can steal. The requirement rules out long-term credentials. "Use a StackSet to deploy a role with the AdministratorAccess policy to each account, trusting the security tooling account.": Fast and cross-account, but it is standing administrator access in every account: whoever compromises a responder identity can do anything anywhere. The requirement rules out standing administrator rights. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**8.** A company wants to test whether its automated containment runbook isolates an EC2 instance correctly when an instance is impaired, and wants the test to stop automatically if application latency rises too much. Which service should they use? _(skill 2.1.3)_

- A. Amazon Inspector with a network reachability scan of the instances in the target VPC
- B. AWS Resilience Hub with a resiliency policy that runs the containment runbook every night in production
- C. AWS Config with a rule that changes the security group of the instance on a schedule
- D. An AWS Fault Injection Service experiment with a CloudWatch alarm as its stop condition

**Answer: D.** FIS runs experiments with actions and targets on real resources, and a stop condition (a CloudWatch alarm) halts the experiment when breached. Resilience Hub assesses resilience against goals and can run FIS experiments, but a policy does not run runbooks. Inspector and Config do not inject faults.

**9.** A security engineer wants to check that EventBridge rules and the automated response for GuardDuty findings work, without waiting for a real attack. What is the simplest way? _(skill 2.1.3)_

- A. Ask a penetration tester to compromise a production instance during business hours
- B. Generate GuardDuty sample findings and confirm that the rules and the response run
- C. Create a CloudTrail trail that records only GuardDuty API calls and replay them
- D. Disable GuardDuty and enable it again to replay the findings of the last 90 days

**Answer: B.** GuardDuty can generate sample findings that flow through EventBridge like real ones, so the whole path can be tested safely. An uncontrolled attack on production is risky. Re-enabling GuardDuty does not replay findings. Replaying API calls is not how GuardDuty findings are produced.

**10.** When GuardDuty reports that an EC2 instance is communicating with a known command-and-control server, the company wants to isolate the instance automatically and keep it running for forensics. Which design meets this need? _(skill 2.1.4)_

- A. An EventBridge rule for the finding that runs a Lambda function to terminate the instance immediately
- B. An AWS Config rule that deletes instances that have no tags in the account
- C. An EventBridge rule that starts a runbook to apply an isolation security group
- D. A CloudWatch alarm on CPU utilization that stops the instance when usage is high

**Answer: C.** EventBridge can match the finding type and start an Automation runbook (or Lambda function) that swaps the instance's security groups for an isolation group, keeping the instance and its memory for analysis. Terminating or stopping it destroys volatile evidence. A Config rule on tags is unrelated to the finding.

**11.** A company wants a ready-made AWS solution that, when a GuardDuty finding about an EC2 instance occurs, automatically isolates the instance, captures memory and disk evidence and stores it for analysis. Which option is designed for this? _(skill 2.1.4)_

- A. Automated Forensics Orchestrator for Amazon EC2
- B. AWS Backup with a backup plan for EC2 that runs every hour
- C. AWS Resilience Hub with a resiliency policy for the instance
- D. Amazon Inspector with agentless scanning of the EC2 instance

**Answer: A.** Automated Forensics Orchestrator for Amazon EC2 is an AWS solution that orchestrates isolation and the capture of memory and disk artifacts in response to findings, using Step Functions and Lambda. Resilience Hub assesses resilience. Inspector scans for vulnerabilities. Backups do not isolate instances or capture memory.

**12.** An Availability Zone has impaired networking, and an application with a load balancer in three Availability Zones is seeing errors. The team wants to move traffic away from the impaired zone quickly and temporarily. Which feature should they use? _(skill 2.1.4)_

- A. An Auto Scaling group lifecycle hook that stops the instances in that zone
- B. A Route 53 weighted record that sends traffic to another Region
- C. A zonal shift in Amazon Application Recovery Controller
- D. An AWS WAF rule that blocks requests from the impaired Availability Zone

**Answer: C.** A zonal shift in ARC moves traffic for a supported resource away from an impaired zone to healthy zones in the same Region; it is temporary and can be extended. A cross-Region failover is a much bigger change. WAF cannot block an Availability Zone. Lifecycle hooks do not move traffic.

**13.** A company wants to remediate the exposure of an S3 bucket automatically when AWS Config reports that its public access block was turned off. Which TWO components are required? (Choose TWO) _(skill 2.1.4)_

- A. A GuardDuty suppression rule for S3 findings
- B. An Amazon Inspector scan of the bucket every 12 hours
- C. An S3 Lifecycle rule that deletes public objects
- D. An AWS Config rule that detects the noncompliant bucket setting
- E. A remediation action that runs a Systems Manager Automation document

**Answer: D, E.** Config rules detect the noncompliant setting, and Config remediation runs an Automation document, automatically if configured, to fix it. Inspector does not scan bucket settings. Suppression rules hide findings. Lifecycle rules do not change public access.

**14.** A team must keep log files collected during an investigation so that nobody, including administrators, can delete or change them for three years. What should they use? _(skill 2.2.1)_

- A. An S3 bucket with versioning enabled and a bucket policy that denies s3:DeleteObject
- B. An S3 bucket with Object Lock in governance mode and a three-year retention period
- C. An EBS volume attached to a forensic instance with daily snapshots
- D. An S3 bucket with Object Lock in compliance mode and a three-year retention period

**Answer: D.** In compliance mode nobody, including the root user, can delete or overwrite a locked version before its retention date. Governance mode can be bypassed by users with s3:BypassGovernanceRetention. A bucket policy can be changed by administrators. EBS snapshots can be deleted.

**15.** Forensic evidence must be retained until a legal case is closed, but the end date is not known. Which S3 feature fits this requirement? _(skill 2.2.1)_

- A. An Object Lock retention period of 99 years in compliance mode
- B. An S3 Lifecycle rule that transitions the objects to Glacier Deep Archive
- C. An Object Lock legal hold on the objects
- D. S3 Replication to a second bucket in another Region

**Answer: C.** A legal hold has no expiry and stays until someone with s3:PutObjectLegalHold removes it, which fits an unknown end date. A 99-year compliance retention cannot be shortened later. Lifecycle and replication do not prevent deletion.

**16.** A security team is collecting evidence from a compromised EC2 instance. Which TWO steps help prove later that the evidence was not changed? (Choose TWO) _(skill 2.2.1)_

- A. Give all developers write access to the evidence bucket to speed up analysis
- B. Calculate hashes of the collected artifacts and record them with the chain-of-custody details
- C. Store the artifacts in a bucket in a separate forensics account with Object Lock
- D. Compress the artifacts with a password and email them to the team
- E. Copy the artifacts to the compromised instance's own volume for safekeeping

**Answer: B, C.** Hashes prove integrity, and a separate account with Object Lock prevents changes and limits who can reach the evidence. Storing evidence on the compromised host, wide write access and email all put the evidence at risk.

**17.** An instance is isolated with a security group that has no inbound or outbound rules, but an existing SSH session from the attacker is still active. Why? _(skill 2.2.1)_

- A. Security group changes apply only to instances launched after the change, not to running ones
- B. The change takes 24 hours to take effect on running instances
- C. Security groups are stateful, so the tracked connection continues
- D. Security groups do not evaluate SSH traffic on port 22 once a session is open

**Answer: C.** Security groups are stateful: an existing tracked connection can continue after the rules change. AWS guidance is to also use a network ACL deny, which is stateless, to cut existing flows. Security group changes apply to running instances quickly and apply to all protocols.

**18.** An application on Amazon EKS may be compromised. The security team wants to collect evidence from the Kubernetes control plane about which identities created or changed pods. Which source should they use? _(skill 2.2.1)_

- A. AWS Config configuration items for the cluster's security groups
- B. EKS control plane audit logs sent to CloudWatch Logs
- C. S3 server access logs of the bucket that holds the container images
- D. VPC Flow Logs for the subnets of the worker nodes

**Answer: B.** EKS audit logs record requests to the Kubernetes API server, including who created or changed pods. Flow logs show network connections only. S3 access logs and Config items do not show Kubernetes API activity.

**19.** A GuardDuty Backdoor:EC2/C&CActivity.B finding names a production EC2 instance with two EBS volumes. The responder has already swapped it to an isolation security group and moved it out of its Auto Scaling group. Legal counsel says the disk contents may be needed in court. Which action should the responder take next? _(skill 2.2.1)_

- A. Patch the exploited package with Systems Manager Patch Manager, then snapshot both EBS volumes.
- B. Snapshot both EBS volumes while the instance keeps running, before anything else is done on it.
- C. Run an antivirus scan on the instance through Systems Manager Run Command to locate the backdoor binary.
- D. Stop the instance so its disk state is frozen, then snapshot both EBS volumes while it is stopped.

**Answer: B.** EBS snapshots are point-in-time and can be taken from a running instance; taking them first preserves the disk as the attacker left it and gives the defensible baseline every later step is compared with. Why the others are wrong: "Stop the instance so its disk state is frozen, then snapshot both EBS volumes while it is stopped.": Stopping loses the instance's memory (and any instance-store data) and runs shutdown scripts that write to disk; the snapshot must come before any stop. "Patch the exploited package with Systems Manager Patch Manager, then snapshot both EBS volumes.": Patching is eradication. It overwrites the vulnerable files and logs on the disk before the evidence has been captured. "Run an antivirus scan on the instance through Systems Manager Run Command to locate the backdoor binary.": The scan writes files, updates signatures and changes access times on the disk; anything run on the box before the disk is captured alters the evidence it is meant to find. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**20.** A security analyst needs to find all API calls made with a specific access key ID across 30 accounts during the last 60 days. An organization trail delivers CloudTrail logs to S3. What is the most efficient way? _(skill 2.2.2)_

- A. Open CloudTrail Event history in each of the 30 accounts and Regions and search for the access key ID
- B. Query the organization trail bucket with Athena, filtering on the key ID
- C. Use AWS Config advanced queries to search for the access key ID
- D. Enable VPC Flow Logs in all accounts and search them for the access key ID

**Answer: B.** Athena can query the organization trail's S3 objects for all accounts at once with SQL. Event history is per account and per Region and covers only management events of the last 90 days, so it is slow for 30 accounts. Flow logs do not contain access keys. Config queries resource configuration, not API calls.

**21.** An analyst wants to correlate CloudTrail, VPC Flow Logs, Route 53 Resolver query logs and security findings from many accounts by using one schema in one place. Which service supports this? _(skill 2.2.2)_

- A. Amazon Security Lake, which normalizes data to OCSF
- B. Amazon Inspector, which collects the logs for vulnerability scans
- C. AWS Trusted Advisor with the organizational view enabled
- D. AWS CloudTrail Event history in the management account

**Answer: A.** Security Lake centralizes AWS log sources and findings in OCSF format in S3, which makes correlation with one schema possible. Event history covers only CloudTrail events of one account. Inspector and Trusted Advisor do not collect these logs.

**22.** A security team suspects that an EC2 instance contacted a malicious domain and then sent data to an external IP address. Which TWO log sources together show both activities? (Choose TWO) _(skill 2.2.2)_

- A. Route 53 Resolver query logs
- B. AWS CloudTrail management events
- C. AWS Config configuration history
- D. VPC Flow Logs
- E. S3 server access logs

**Answer: A, D.** Resolver query logs show which domains the instance looked up, and flow logs show connections and bytes to the external IP. CloudTrail records AWS API calls, not traffic. S3 access logs cover requests to S3. Config history shows configuration changes.

**23.** During an investigation, analysts must search 30 days of CloudWatch Logs application logs for a suspicious user ID, count matches per hour and show the log stream of each match, without exporting the data. Which tool should they use? _(skill 2.2.2)_

- A. Amazon Inspector findings filtered on the user ID for the last 30 days
- B. CloudWatch Logs Insights with a query that filters on the user ID and uses stats by bin(1h)
- C. An S3 export of the log group followed by a manual search in a text editor
- D. A CloudWatch metric filter created now on the log group for the user ID

**Answer: B.** Logs Insights queries existing log data in place and supports filtering and aggregation such as stats count() by bin(1h), and results include the log stream. A new metric filter counts only events ingested after it is created. Exporting to S3 and searching by hand is slow. Inspector does not search application logs.

**24.** After an incident, the team wants to see what a security group looked like an hour before the compromise and who changed it. Which combination gives this information? _(skill 2.2.2)_

- A. AWS Config configuration history with the linked CloudTrail events
- B. AWS Trusted Advisor checks and the AWS Health Dashboard
- C. Amazon Inspector network reachability findings and GuardDuty findings for the instance
- D. VPC Flow Logs for the subnet and Route 53 Resolver query logs for the VPC

**Answer: A.** Config records each configuration state of the security group over time and links to the CloudTrail events that changed it, showing who made each change. Flow logs and DNS logs show traffic. Inspector and GuardDuty findings, Trusted Advisor and Health do not keep configuration history.

**25.** GuardDuty reports UnauthorizedAccess:IAMUser/InstanceCredentialExfiltration.OutsideAWS for a role used by an EC2 instance. What is the most important first step to assess the scope? _(skill 2.2.3)_

- A. Run an Amazon Inspector scan on all EC2 instances in the account to find the vulnerable one
- B. Restore the instance from the last AMI and close the finding
- C. Check the AWS Trusted Advisor exposed access keys check for the account
- D. Search CloudTrail for the role's API calls from IP addresses outside AWS

**Answer: D.** The finding means instance role credentials are used from outside AWS. CloudTrail shows what those sessions did, which defines the scope. Inspector looks for vulnerabilities, Trusted Advisor checks for publicly exposed IAM user keys, and closing the finding without investigation misses the impact.

**26.** A security team receives a GuardDuty finding about suspicious S3 data access from a role. They want to know which buckets and objects were accessed. Which data must be available? _(skill 2.2.3)_

- A. CloudTrail S3 data events for the affected buckets
- B. AWS Config history for the affected buckets
- C. VPC Flow Logs for the VPC of the role's EC2 instance
- D. CloudTrail management events only

**Answer: A.** Object-level actions such as GetObject are recorded only as CloudTrail data events. Management events cover bucket-level operations. Flow logs do not show objects. Config shows bucket configuration, not access.

**27.** An analyst is validating a GuardDuty finding about crypto-mining on an EC2 instance. Which TWO checks help confirm the finding and judge the impact? (Choose TWO) _(skill 2.2.3)_

- A. Review the instance's CloudWatch CPU utilization and VPC Flow Logs for traffic to mining pools
- B. Review CloudTrail for API calls made with the instance role around the time of the finding
- C. Archive the finding immediately and create a suppression rule for the instance
- D. Check the S3 storage class of the instance's AMI snapshot
- E. Delete the instance and the finding to stop the alert

**Answer: A, B.** High CPU and connections to mining pools support the finding, and CloudTrail shows whether the instance role was misused, which defines the scope. Archiving, suppressing or deleting resources without investigation hides the problem. The snapshot storage class is not relevant.

**28.** GuardDuty Malware Protection for EC2 found malware on an instance. Which statement about the evidence is correct? _(skill 2.2.3)_

- A. GuardDuty keeps snapshots of every scanned volume for 90 days, even when no malware is found
- B. GuardDuty-initiated scans can run on the same instance every 10 minutes to track the malware
- C. Volume snapshots are kept only when malware is found and a finding is generated
- D. On-demand scans can only run on instances that already have a GuardDuty finding

**Answer: C.** Snapshot retention applies only when malware is detected and a finding is generated. GuardDuty-initiated scans run at most once every 24 hours per resource. On-demand scans can run on any instance, even without a finding.

**29.** A security team wants to understand all related activity behind a GuardDuty finding, such as other findings for the same role, the IP addresses involved and unusual API volume, without writing queries. Which service should they use? _(skill 2.2.3)_

- A. Amazon Macie
- B. AWS Trusted Advisor
- C. Amazon Detective
- D. AWS Audit Manager

**Answer: C.** Detective builds a behavior graph from CloudTrail, VPC Flow Logs, GuardDuty findings and other sources, and shows related entities and activity in visualizations. Macie classifies data, Audit Manager collects audit evidence and Trusted Advisor checks best practices.

**30.** An IAM user's access key was posted in a public repository. AWS attached the AWSCompromisedKeyQuarantine policy to the user. What should the security team do next? _(skill 2.2.4)_

- A. Disable CloudTrail to prevent the attacker from seeing the investigation
- B. Deactivate and delete the key, review its use in CloudTrail and remove attacker resources
- C. Remove the AWSCompromisedKeyQuarantine policy from the user so that the user can continue working normally
- D. Rotate the user's console password and keep the exposed key active for the running applications

**Answer: B.** The quarantine policy only blocks some actions. The key must be deactivated and deleted, CloudTrail reviewed for what was done with it, and any unauthorized resources removed. AWS says not to remove the quarantine policy. A password change does not affect the key. Disabling CloudTrail removes evidence.

**31.** An attacker obtained temporary credentials for an IAM role. The team wants to stop all existing sessions of that role at once while allowing legitimate new sessions shortly after. What should they do? _(skill 2.2.4)_

- A. Delete the role and create it again with the same name and the same policies
- B. Rotate the access keys of the IAM user that created the role
- C. Use Revoke active sessions on the role
- D. Change the role's trust policy to remove all principals that can assume it

**Answer: C.** Revoke active sessions attaches the AWSRevokeOlderSessions inline policy, which denies all actions for sessions issued before the revocation time, so new sessions work. Recreating the role disrupts everything. A trust policy change blocks new sessions but not existing ones. Rotating another user's keys does not affect role sessions.

**32.** A security engineer revoked active sessions of an IAM role. Which requests are NOT affected by the deny policy that this action adds? _(skill 2.2.4)_

- A. Console sessions of the role started before the revocation
- B. Requests signed with long-term IAM user access keys
- C. Requests made with temporary credentials of the role issued before the revocation
- D. API calls made by applications that assumed the role an hour earlier

**Answer: B.** The deny uses aws:TokenIssueTime, which is present only for temporary credentials, so it does not affect requests signed with long-term IAM user keys. All earlier role sessions, including console sessions and applications, are denied.

**33.** An EC2 instance in a production subnet is compromised. The team must contain it and keep it for forensics. Which TWO actions contain it while preserving evidence? (Choose TWO) _(skill 2.2.4)_

- A. Terminate the instance and launch a clean replacement
- B. Detach and delete the root EBS volume
- C. Replace its security groups with an isolation security group that allows only forensic access
- D. Add network ACL deny rules to cut existing tracked connections
- E. Stop the instance and then start it in another subnet

**Answer: C, D.** An isolation security group blocks new connections, and network ACL deny rules cut tracked connections that the security group change does not stop. Terminating, stopping or deleting volumes destroys evidence.

**34.** A security analyst wants to see whether a role involved in a finding has made unusual API calls compared with its normal baseline, and which IP addresses it used, over the last weeks. Which service provides this view with the least effort? _(skill 2.2.5)_

- A. Amazon Inspector, using its findings for the role
- B. Amazon Detective profiles from its behavior graph
- C. AWS Trusted Advisor, using its IAM checks
- D. AWS Config, using the configuration history recorded for the role

**Answer: B.** Detective profiles show an entity's activity over time against its baseline, including API volume and IP addresses. Inspector reports vulnerabilities, Config shows configuration and Trusted Advisor checks best practices.

**35.** A security team receives several related GuardDuty findings about the same role and instance within an hour. Which Detective feature helps investigate them together? _(skill 2.2.5)_

- A. Detective lifecycle policies, which archive older findings
- B. Detective conformance packs, which group the findings by their compliance status
- C. Finding groups, which collect related findings and entities
- D. Detective suppression rules, which merge the findings into one finding

**Answer: C.** Detective finding groups bring related findings and entities together so they can be investigated as one event. Detective has no suppression rules, conformance packs or lifecycle policies; those are features of other services.

**36.** A Detective administrator account is set up, but behavior data for a new member account is missing. GuardDuty is enabled in that account. What is the most likely reason? _(skill 2.2.5)_

- A. The account is not a member of the Detective behavior graph
- B. Detective reads data only from AWS Config
- C. Detective needs Amazon Inspector enabled in the account
- D. Detective needs a Security Lake subscriber in the member account

**Answer: A.** An account's data appears in the behavior graph only after it becomes a member; with organization integration, new accounts can be enabled automatically. Detective does not need Inspector or Security Lake, and its main sources are CloudTrail, VPC Flow Logs, GuardDuty findings and EKS audit logs, not Config.

**37.** A company is writing its incident response playbooks. For a new design, which AWS service should NOT be chosen as the incident management tool, because AWS no longer accepts new customers for it? _(skill 2.1.1)_

- A. AWS Systems Manager Incident Manager
- B. Amazon EventBridge for routing security findings to responders
- C. AWS Systems Manager OpsCenter for operational work items
- D. AWS Systems Manager Automation for runbooks

**Answer: A.** AWS stopped accepting new customers for Incident Manager on November 7, 2025; existing customers can keep using it, but a new design should use other tools. OpsCenter, Automation and EventBridge are all available and commonly form the backbone of an AWS incident response process.

**38.** A security analyst wants an interactive, repeatable way to run Python analysis of CloudTrail and VPC Flow Log data during investigations, and to share the steps and results with other analysts as a playbook. Which option fits best? _(skill 2.1.1)_

- A. Amazon CloudWatch dashboards with a text widget that holds the Python code
- B. AWS Systems Manager Run Command documents that run on the analyst's laptop
- C. An AWS Lambda function that writes the analysis results to Amazon SQS messages
- D. Amazon SageMaker AI notebooks with the investigation code stored as notebooks

**Answer: D.** Notebooks combine code, queries, results and notes in one document that analysts can rerun and share, which is why the exam guide lists SageMaker AI notebooks for IR playbooks. Lambda and SQS are not interactive. Run Command runs on managed nodes, not as an analysis workspace. Dashboards display metrics; they cannot run Python.

**39.** A company is defining the preparation phase of its AWS incident response plan. Which TWO items belong in this phase? (Choose TWO) _(skill 2.1.1)_

- A. Documented runbooks for common events, such as exposed access keys and compromised EC2 instances
- B. Restoring the affected workloads from backups after the eradication step
- C. Writing the post-incident report that describes the lessons learned from the event
- D. Deleting the root cause of an incident after it is confirmed
- E. An up-to-date list of contacts and escalation paths for security and application owners

**Answer: A, E.** Preparation covers what must exist before an incident: people, contacts, runbooks, access and tools. Removing the root cause is eradication. Restoring workloads is recovery. The lessons-learned report is part of post-incident activity.

**40.** A security team wants to reduce the time to investigate incidents in any of its 50 member accounts. Which TWO preparations should they make before an incident? (Choose TWO) _(skill 2.1.2)_

- A. Deploy a least-privilege forensics role to every account with a StackSet, trusted by the security account
- B. Create one IAM user per responder in every account with long-term access keys
- C. Create a dedicated forensics account with tooling, such as an isolated VPC and analysis instances
- D. Wait to enable logging until a finding appears, to reduce cost
- E. Grant all developers AdministratorAccess so that anyone can respond quickly

**Answer: A, C.** A pre-deployed role gives responders fast, temporary and auditable access, and a separate forensics account isolates evidence and analysis tools. Long-term access keys and broad administrator access increase risk. Logging enabled after an event cannot show what happened before it.

**41.** A company wants to limit the blast radius if credentials in one workload are compromised. Which design choice best supports this goal before an incident occurs? _(skill 2.1.2)_

- A. Use one shared IAM role for all workloads so that the activity is easy to audit
- B. Give each workload team its own IAM user with permissions for all workloads
- C. Place every workload in one large shared account and use separate VPC subnets to isolate them
- D. Place each workload and environment in its own AWS account, grouped into OUs with SCPs

**Answer: D.** Accounts are the strongest isolation boundary in AWS; a compromise in one account does not give access to another, and SCPs limit what is possible in each. Subnets separate network traffic but not IAM access. Broad IAM users and shared roles widen the blast radius.

**42.** A company subscribes to Shield Advanced for an internet-facing application. A DDoS attack causes its CloudFront and Route 53 usage to spike. Which Shield Advanced feature helps with the resulting bill? _(skill 2.1.2)_

- A. AWS WAF managed rule groups, which refund the request charges after any attack ends
- B. The Shield Standard always-on detection, which removes charges for all attack traffic automatically
- C. DDoS cost protection, which provides service credits for usage spikes on protected resources
- D. Route 53 health checks, which stop billing for DNS queries during an attack

**Answer: C.** Shield Advanced includes DDoS cost protection: service credits for charges caused by usage spikes on protected resources during an attack. Shield Standard does not provide credits. WAF rule groups and Route 53 health checks do not refund charges.

**43.** An application team wants to know whether its architecture meets a target recovery time objective and recovery point objective, and wants recommendations to improve it. Which service provides this? _(skill 2.1.3)_

- A. AWS Fault Injection Service
- B. AWS Trusted Advisor
- C. AWS Resilience Hub
- D. Amazon Detective

**Answer: C.** Resilience Hub lets you define resilience goals such as RTO and RPO, assesses the application against them and gives recommendations based on the Well-Architected Framework. FIS injects faults but does not assess against RTO and RPO. Trusted Advisor checks general best practices. Detective investigates security events.

**44.** A company wants to validate its incident response plan regularly. Which TWO activities are appropriate? (Choose TWO) _(skill 2.1.3)_

- A. Deleting the production CloudTrail trail to see whether anyone notices
- B. Disabling MFA for responders so that the test runs faster
- C. Tabletop exercises in which responders walk through a realistic scenario
- D. Simulated events in a non-production account, such as a GuardDuty sample finding that starts the runbook
- E. Sharing production root credentials with the test team to save time

**Answer: C, D.** Tabletop exercises test people and processes, and simulations, such as GuardDuty sample findings in a test account, check that detection and automation work end to end. The other options create real risk and weaken controls.

**45.** Before running a fault injection experiment that stops instances in production, what does AWS recommend? _(skill 2.1.3)_

- A. Run the experiment directly in production without any stop conditions, so that the results are realistic
- B. Run it in pre-production first, because FIS performs real actions on resources
- C. Disable CloudWatch alarms during the experiment so that they do not stop it
- D. Run the experiment only from the management account of the organization

**Answer: B.** The FIS documentation warns that experiments perform real actions and recommends planning and testing in pre-production first. Stop conditions and alarms should be used, not removed. Experiments run in the account that owns the targets or through supported multi-account setups, not only from the management account.

**46.** A company wants to confirm that responders can actually reach a member account during an incident by using the pre-deployed incident response role. What is the best way to validate this? _(skill 2.1.3)_

- A. Assume that the role works because the StackSet deployment reported success
- B. Run a scheduled exercise in which responders assume the role and run read-only investigation steps
- C. Grant responders permanent AdministratorAccess so that the role does not need testing
- D. Check the role in the IAM console of the management account only once a year without assuming it

**Answer: B.** Only an exercise that really assumes the role and runs the planned steps proves that the trust policy, permissions, SCPs and the responders' own access work together. A successful deployment does not test access paths. Permanent administrator access removes least privilege. Looking at the role without using it does not validate anything.

**47.** An incident response workflow has several steps: isolate an instance, take snapshots, wait for them to complete, tag the resources and notify the team. Some steps can fail and must be retried. Which service is best suited to orchestrate these steps? _(skill 2.1.4)_

- A. Amazon SQS
- B. AWS CloudFormation
- C. Amazon Simple Notification Service
- D. AWS Step Functions

**Answer: D.** Step Functions coordinates multi-step workflows with branching, waits, retries and error handling, and calls Lambda functions or AWS APIs directly. SQS is a queue, not an orchestrator. CloudFormation provisions infrastructure. SNS only sends notifications.

**48.** An organization wants every response action that its automation takes during an incident to be attributable and reviewable later. What is the best approach? _(skill 2.1.4)_

- A. Run the automation with the root user so that the actions cannot be blocked by SCPs
- B. Run all of the automation with one IAM user whose long-term access keys are shared by every function
- C. Run the automation under dedicated IAM roles and keep CloudTrail logging for all accounts
- D. Disable CloudTrail data events during incidents to reduce noise in the logs

**Answer: C.** Dedicated roles make each automated action appear in CloudTrail under a clear identity. Root use is discouraged and still logged, but it removes guardrails. Shared access keys hide who did what. Disabling logs removes evidence.

**49.** An EC2 instance is suspected of compromise. The security team wants to preserve evidence before any change is made. Which action should be performed first? _(skill 2.2.1)_

- A. Snapshot the attached EBS volumes and capture memory while it runs
- B. Reboot the instance to clear any malicious processes from memory
- C. Stop the instance to prevent the attacker from continuing the attack
- D. Patch the operating system and run a full antivirus scan on the instance to remove the malware

**Answer: A.** Snapshots of the volumes and a memory capture preserve disk and volatile evidence before anything changes. Stopping or rebooting the instance loses memory contents. Patching and scanning alter the disk and may destroy evidence.

**50.** An analyst sees many AccessDenied errors in CloudTrail for one IAM role, starting at 02:00. What should the analyst check first to understand the event? _(skill 2.2.2)_

- A. The AWS Health Dashboard for scheduled maintenance events
- B. The CloudWatch billing alarm history for the account during that period
- C. The S3 storage class and Lifecycle rules of the CloudTrail log objects for those hours
- D. The userIdentity, sourceIPAddress and eventName fields of the failed calls

**Answer: D.** The identity details, source IP and the API names show who used the role, from where and what they attempted, which reveals whether this is an attack or a misconfiguration. Storage class, billing alarms and Health events do not explain the denied calls.

**51.** Ransomware encrypted data on an EC2 instance. Clean backups exist in AWS Backup. Before restoring, what should the team do? _(skill 2.2.4)_

- A. Delete all older recovery points to save space
- B. Turn off GuardDuty in the account to prevent new findings from appearing during the restore
- C. Restore the latest recovery point immediately over the infected instance to save time
- D. Find and remove the root cause, such as the initial access path

**Answer: D.** Eradication comes before recovery: if the entry point is not closed, the restored system can be reinfected. Restoring at once can repeat the incident, deleting recovery points removes clean copies, and disabling GuardDuty hides new activity.

**52.** A Lambda function's environment variables contained a database password, and the function's code was exposed. What is the correct response? _(skill 2.2.4)_

- A. Delete the CloudWatch log group of the function
- B. Increase the function's memory so that it runs faster than an attacker
- C. Encrypt the environment variables with a new customer managed KMS key and keep the same password
- D. Rotate the password, store it in Secrets Manager and read it at runtime

**Answer: D.** The exposed password must be changed, and storing it in Secrets Manager removes it from code and configuration. Re-encrypting does not change the exposed value. Memory and log groups do not address the exposure.

**53.** An S3 bucket was made public by mistake, and objects were copied by unknown users. Which step comes first to contain the event? _(skill 2.2.4)_

- A. Delete all objects in the bucket and the bucket itself
- B. Turn on S3 Block Public Access for the bucket, or for the account
- C. Change the storage class of the objects to S3 Glacier Flexible Retrieval
- D. Enable S3 Versioning on the bucket

**Answer: B.** Block Public Access stops public access at once, regardless of the bucket policy or ACLs. Deleting the bucket destroys evidence. Versioning and storage class changes do not stop access.

**54.** After an incident, a company wants a root cause analysis that prevents a repeat. Which TWO activities belong in this analysis? (Choose TWO) _(skill 2.2.5)_

- A. Build a timeline of events from CloudTrail, flow logs and findings, from initial access to detection
- B. Delete all logs older than the incident to reduce storage cost
- C. Remove the findings from GuardDuty so the report looks clean
- D. Identify which control failed or was missing and assign an action to fix it
- E. Reset all passwords in the company without reviewing the evidence

**Answer: A, D.** A timeline shows how the attacker got in and moved, and identifying the failed control leads to corrective actions. Deleting logs, mass resets without analysis and removing findings do not explain the cause.


## Domain 3: Infrastructure Security

**1.** A public e-commerce site behind CloudFront and an Application Load Balancer sees credential stuffing on its login page, scraping bots and occasional SQL injection attempts. Which edge strategy addresses all three with managed protections? _(skill 3.1.1)_

- A. A network ACL on the load balancer subnets that denies all traffic from countries with fraud
- B. An AWS WAF web ACL on CloudFront with the ATP, Bot Control and SQL database managed rule groups
- C. Amazon Inspector network reachability scans of the load balancer and the targets behind it
- D. Shield Standard on the load balancer, plus security group rules that allow only known customer IP addresses

**Answer: B.** The ATP (account takeover prevention) rule group targets credential stuffing on login pages, Bot Control handles scrapers, and the SQL database rule group blocks SQL injection patterns. Shield Standard covers network-layer DDoS, and customer IP lists are impractical. Network ACLs cannot evaluate countries or HTTP content. Inspector finds exposure, not attacks.

**2.** A company expects large HTTP request floods against its public API and wants both automatic layer 7 mitigation and access to AWS DDoS experts. Which TWO choices should it make? (Choose TWO) _(skill 3.1.1)_

- A. Rely on network ACLs in the API's VPC to drop excess HTTP requests
- B. Move the API to a private subnet with no load balancer and no CloudFront distribution
- C. Turn on VPC Flow Logs so that the attack traffic is blocked automatically
- D. Put the API behind CloudFront with an AWS WAF web ACL that includes rate-based rules
- E. Subscribe to Shield Advanced and add the distribution as a protected resource

**Answer: D, E.** CloudFront absorbs traffic at the edge and WAF rate-based rules limit floods by client, and Shield Advanced adds DDoS response team access, protections and cost protection. Network ACLs cannot see HTTP requests. Flow logs record traffic but block nothing. A private API with no entry point is unusable for public clients.

**3.** An e-commerce site serves traffic through a CloudFront distribution in front of an Application Load Balancer. During a recent DDoS attack, the distribution's data transfer charges and the Auto Scaling group behind the ALB both spiked. Finance wants charges like these credited after future attacks, and the team wants DDoS experts available during an event. The company has Enterprise Support. What should the team do? _(skill 3.1.1)_

- A. Subscribe to Shield Advanced and add both the distribution and the ALB as separate protected resources.
- B. Subscribe to Shield Advanced and protect the ALB, relying on Shield Standard at the edge for the distribution.
- C. Subscribe to Shield Advanced and protect the distribution, relying on it to cover charges on its ALB origin.
- D. Keep Shield Standard and add the anti-DDoS managed rule group to web ACLs on the distribution and the ALB.

**Answer: A.** Each resource whose charges spiked is a protection, so attack-driven charges on either can be claimed under cost protection, and the Shield Response Team is available because the company has Enterprise Support. Why the others are wrong: "Subscribe to Shield Advanced and protect the distribution, relying on it to cover charges on its ALB origin.": Cost protection follows the protected-resource list. Protecting the distribution does not extend to its origin, so the Auto Scaling charges behind the ALB would not be credited. "Subscribe to Shield Advanced and protect the ALB, relying on Shield Standard at the edge for the distribution.": Shield Standard still mitigates attacks on the distribution, but it gives no cost protection, so the distribution's attack-driven data transfer charges would not be credited. "Keep Shield Standard and add the anti-DDoS managed rule group to web ACLs on the distribution and the ALB.": The Anti-DDoS managed rule group mitigates HTTP floods on both resources, but Shield Standard offers no cost protection and no Shield Response Team, so neither requirement is met. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**4.** An S3 bucket serves content through CloudFront. The bucket must not be reachable directly, and some objects are encrypted with SSE-KMS. What should the team configure? _(skill 3.1.2)_

- A. A public bucket policy that allows only the requests that carry the Amazon CloudFront User-Agent header value
- B. Origin access identity (OAI) with a bucket policy, because OAI is the recommended method for SSE-KMS objects
- C. OAC, a bucket policy for the CloudFront service principal and a KMS key policy that allows it
- D. An S3 website endpoint as the origin with OAC enabled on the distribution

**Answer: C.** OAC supports SSE-KMS objects when the key policy allows cloudfront.amazonaws.com, and AWS recommends it over the legacy OAI, which does not support SSE-KMS. User-Agent headers are easy to forge. OAC does not work with S3 website endpoints.

**5.** A company wants its ALB to accept requests only when they come through its CloudFront distribution. Which approach is commonly used? _(skill 3.1.2)_

- A. Allow only the public IP addresses of the company's office in the ALB security group and its network ACLs
- B. A secret custom origin header checked by a listener rule, plus the CloudFront prefix list in the security group
- C. Add a Host header in the CloudFront origin settings and allow only that Host value in the listener rule
- D. Put the ALB in a private subnet without a route to an internet gateway, so that only CloudFront edge locations can still reach it

**Answer: B.** A secret custom origin header checked by a listener rule, combined with the AWS managed CloudFront origin-facing prefix list in the security group, limits access to CloudFront. CloudFront does not allow adding a Host custom header. Office IP addresses would block CloudFront. An internal ALB is not reachable from standard CloudFront origins this way.

**6.** A single-page application in the browser at https://app.example.com calls an S3 bucket directly to upload files, and the browser blocks the request. Which change fixes this? _(skill 3.1.2)_

- A. S3 Transfer Acceleration enabled on the bucket so that uploads use the edge network
- B. A bucket policy that grants the s3:PutObject permission to everyone on the internet so the browser is allowed
- C. A bucket CORS rule that allows the app's origin and the PUT method
- D. A CloudFront response headers policy attached to the S3 REST endpoint of the bucket

**Answer: C.** Browsers enforce cross-origin rules, and S3 answers preflight requests based on its CORS rules: the first matching rule must allow the origin, method and headers. Granting public write is dangerous and does not set CORS headers. Transfer Acceleration changes the path, not CORS. A CloudFront policy does not apply to direct S3 calls.

**7.** A company has thousands of IoT devices that connect to AWS IoT Core with X.509 certificates. Each device must publish only to its own MQTT topic, devices/<thing name>/data. What is the most scalable policy design? _(skill 3.1.2)_

- A. A single IoT policy that allows iot:Publish on all topics, combined with a rule that drops wrong messages
- B. One IoT policy that uses the iot:Connection.Thing.ThingName policy variable in the topic ARN
- C. One IoT policy per device that lists that device's topic ARN, attached to its certificate
- D. One IAM role per device with a trust policy for the IoT service and the topic ARN

**Answer: B.** The thing name policy variable lets one policy restrict each device to its own topic, as long as the client ID matches the thing name. Per-device policies work but do not scale. Devices authenticate with certificates and IoT policies, not one IAM role each. Allowing all topics breaks least privilege.

**8.** A company must add security headers such as Strict-Transport-Security and X-Frame-Options to every response from its CloudFront distribution without changing the origin application. What should it use? _(skill 3.1.2)_

- A. A CloudFront response headers policy
- B. An S3 bucket policy on the origin that requires those headers
- C. A CloudFront origin request policy that forwards the headers to the origin
- D. AWS WAF custom request header insertion on the Allow action

**Answer: A.** Response headers policies add or override headers such as HSTS and X-Frame-Options in responses to viewers. Origin request policies control what is sent to the origin. WAF custom request headers are added to the request forwarded to the origin, not to the response. A bucket policy cannot add response headers.

**9.** A company exposes a public HTTPS API through an internet-facing Network Load Balancer whose TLS listeners forward to EC2 instances. An OWASP Top 10 assessment requires AWS WAF managed rules to inspect every request. The platform team will not change the load balancer type or its targets this quarter. What should the security engineer do? _(skill 3.1.2)_

- A. Create a Regional web ACL with the Core rule set and associate it with the Network Load Balancer.
- B. Put a CloudFront distribution in front of the NLB and associate a global web ACL with the distribution.
- C. Subscribe to Shield Advanced for the NLB Elastic IPs and turn on automatic application layer mitigation.
- D. Replace the NLB with an Application Load Balancer and associate a Regional web ACL with the new ALB.

**Answer: B.** CloudFront is a supported WAF insertion point and can use the NLB as its custom origin, so a CloudFront-scope web ACL inspects every HTTP request before it reaches the unchanged NLB and instances. Why the others are wrong: "Subscribe to Shield Advanced for the NLB Elastic IPs and turn on automatic application layer mitigation.": Elastic IP protections get network and transport layer mitigation, not OWASP request inspection. Automatic application layer mitigation applies only to CloudFront and ALB protections through a web ACL, and it is now legacy: Since 26 March 2026 the AWS WAF Anti-DDoS managed rule group is the default HTTP flood protection and supersedes this legacy Shield Advanced feature (new Shield Advanced customers must ask AWS Support for it). "Create a Regional web ACL with the Core rule set and associate it with the Network Load Balancer.": AWS WAF does not support Network Load Balancers as an associated resource, Regional scope or not. An NLB works at layer 4 and offers WAF no HTTP request to inspect. "Replace the NLB with an Application Load Balancer and associate a Regional web ACL with the new ALB.": An ALB is a supported WAF resource and this would work technically, but it changes the load balancer type, which the platform team has ruled out for this quarter. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**10.** A company wants to block most countries but allow a partner in one blocked country if requests come from the partner's IP range. Which AWS WAF design meets this need? _(skill 3.1.3)_

- A. A rate-based rule that limits each country to 100 requests, with the partner IP set as the scope-down statement
- B. A rule that allows the partner IP set at a higher priority, followed by a geo match rule that blocks the countries
- C. A CloudFront geographic restriction that allows the partner IP set and blocks the remaining country list
- D. A geo match rule that blocks the countries at a higher priority, followed by a rule that allows the partner IP set

**Answer: B.** WAF evaluates rules in priority order and stops at the first terminating action, so the partner's allow rule must come before the geo block. In the reverse order, the geo block would stop the partner first. A rate limit does not block countries. CloudFront geographic restrictions work on countries, not IP sets.

**11.** A login API receives bursts of requests from many clients behind the same corporate NAT IP address, and legitimate users are blocked by an IP-based rate rule. The clients send a session token in a header. What should the team change? _(skill 3.1.3)_

- A. Raise the rate limit of the IP-based rule to the highest possible value so nothing is blocked
- B. Use custom aggregation keys on the rate-based rule, such as the header that carries the token
- C. Replace the rate-based rule with a geo match rule for the country of the NAT IP address
- D. Remove the rule and rely on Shield Standard to stop request floods against the login API

**Answer: B.** Rate-based rules can aggregate on custom keys such as a header, cookie or query argument, so each session is counted separately. A very high limit stops protecting the API. Geo matching does not separate clients. Shield Standard does not rate-limit application requests.

**12.** Attackers rotate IP addresses quickly, but they use the same TLS client implementation. Which AWS WAF capability can identify the clients despite the IP changes? _(skill 3.1.3)_

- A. Match on the Host header in a size constraint statement
- B. Match on the HTTP method of the request with a regular expression pattern set
- C. Match on the JA3 or JA4 TLS client fingerprint
- D. Match on the source IP address with an IP set that is updated every minute

**Answer: C.** JA3 and JA4 fingerprints are derived from the TLS Client Hello, so they stay the same while IP addresses change. Constantly updating IP sets is too slow. The HTTP method and Host header are the same for legitimate users.

**13.** A site wants to slow down automated clients without blocking real users. Which TWO AWS WAF actions help by checking the client before the request continues? (Choose TWO) _(skill 3.1.3)_

- A. Count, which blocks a request after a set number of matches
- B. CAPTCHA, which presents a puzzle for the user to solve
- C. Allow with a custom header, which slows the client down
- D. Block with a custom response body, which asks the user to try again later
- E. Challenge, which runs a silent browser check

**Answer: B, E.** CAPTCHA and Challenge both verify browser clients before a request is allowed; Challenge does it silently. Count only records matches and never blocks. Allow with a header and Block with a custom response do not test the client.

**14.** A company uses a third-party SIEM that requires security data in the Open Cybersecurity Schema Framework. It wants AWS WAF logs and other AWS logs delivered in that format with little effort. What should it use? _(skill 3.1.4)_

- A. Amazon Security Lake with AWS WAF as a source and the SIEM as a subscriber
- B. AWS WAF logging to Amazon S3, read by an Amazon Athena query on a weekly schedule
- C. AWS WAF logging to CloudWatch Logs, with a Lambda function per field to rename it
- D. AWS Config advanced queries over the web ACL configuration in each Region

**Answer: A.** Security Lake collects supported AWS sources, including WAF logs, normalizes them to OCSF and lets subscribers consume them. Custom Lambda mapping is a lot of work. Athena queries do not convert data to OCSF. Config holds configuration, not traffic logs.

**15.** A company needs a monthly golden AMI that includes the latest patches and CIS hardening, is scanned for vulnerabilities before release and is shared with all accounts. What is the most automated solution? _(skill 3.2.1)_

- A. A Systems Manager Run Command document that patches a running instance, followed by a manual CreateImage call each month
- B. A CloudFormation template that launches an instance from the public Amazon Linux AMI each month for engineers to check
- C. An EC2 Image Builder pipeline with hardening components, vulnerability scanning and distribution settings
- D. An S3 bucket with an installation script that every account downloads and runs at instance launch

**Answer: C.** Image Builder pipelines build, test and distribute images on a schedule with components such as STIG or CIS hardening, and images can be scanned with Amazon Inspector before distribution. The other options are manual or move hardening to launch time, where it can fail or drift.

**16.** A security team must enforce IMDSv2 for all EC2 instances. Which TWO actions help? (Choose TWO) _(skill 3.2.1)_

- A. Disable the instance metadata service on all instances to stop all metadata use
- B. Add a network ACL rule that blocks 169.254.169.254 in all subnets
- C. Set HttpTokens to required on existing instances after checking the MetadataNoToken metric
- D. Configure launch templates and AMIs so that new instances require IMDSv2
- E. Set the PUT response hop limit to 64 on every instance in the account

**Answer: C, D.** Setting HttpTokens to required enforces IMDSv2, and the MetadataNoToken metric shows whether software still uses IMDSv1; launch templates and AMIs set the default for new instances. A high hop limit makes metadata easier to reach from containers. Network ACLs cannot block metadata traffic. Disabling IMDS breaks instance roles.

**17.** A web application on Amazon EC2 has a server-side request forgery flaw that lets an attacker make it send arbitrary HTTP GET requests. The attacker used it to read the instance role's temporary credentials from the instance metadata service. The application never reads instance metadata itself. Which change MOST directly closes this credential-theft path on the fleet? _(skill 3.2.1)_

- A. Enable Amazon GuardDuty Runtime Monitoring for every instance in the fleet
- B. Set the metadata response hop limit to 1 on every instance in the fleet
- C. Set the metadata option HttpTokens to required on every instance in the fleet
- D. Add a network ACL outbound rule that denies 169.254.169.254/32 traffic

**Answer: C.** With HttpTokens required, every metadata read needs a session token that is only issued in response to a PUT request carrying a custom header. A GET-only SSRF primitive cannot obtain the token, so the credential path is closed. Why the others are wrong: "Add a network ACL outbound rule that denies 169.254.169.254/32 traffic": Traffic to the link-local metadata address never leaves the instance and is not filtered by network ACLs or security groups, so the rule has no effect. "Set the metadata response hop limit to 1 on every instance in the fleet": The hop limit only governs how far the IMDSv2 token PUT response can travel. The SSRF requests originate on the instance itself, and IMDSv1 GETs ignore the hop limit, so credentials stay readable. "Enable Amazon GuardDuty Runtime Monitoring for every instance in the fleet": Runtime Monitoring and the credential-exfiltration findings detect misuse after the fact; they do not stop the application from fetching the credentials. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**18.** An Amazon ECS task on Fargate pulls its image from a private ECR repository and writes logs to CloudWatch Logs. The application inside the container reads items from DynamoDB. Where should the DynamoDB permission be granted? _(skill 3.2.2)_

- A. In the task role
- B. In the ECR repository policy
- C. In the task execution role
- D. In the instance profile of the cluster

**Answer: A.** The task role provides credentials to the application containers. The task execution role is used by ECS and the Fargate agent to pull images and send logs; containers do not use it. Fargate tasks have no instance profile. The repository policy controls image access only.

**19.** ECS tasks on EC2 instances use the bridge network mode. The security team wants containers to use only their task roles and not the EC2 instance profile. What should they do? _(skill 3.2.2)_

- A. Remove the instance profile from the EC2 instances in the cluster, including the ECS agent's permissions
- B. Give the task role and the instance profile exactly the same permissions so that the difference no longer matters
- C. Move the instance profile permissions into the task execution role so that containers cannot reach it
- D. Block container access to the instance metadata service

**Answer: D.** In bridge mode, containers can reach IMDS and get instance profile credentials unless access is blocked; awsvpc mode can block it with ECS_AWSVPC_BLOCK_IMDS. The ECS agent needs the instance profile. Equal permissions break least privilege. The task execution role is used by the agent, not to isolate containers.

**20.** A company wants vulnerability findings for EC2 instances that do not have the SSM Agent installed. Which Amazon Inspector capability supports this? _(skill 3.2.3)_

- A. Agentless scanning, which analyzes EBS snapshots of the instances
- B. Agent-based scanning, which uses the SSM inventory of the instances
- C. Network reachability scanning, which lists the software packages of the instances
- D. ECR enhanced scanning, which scans the operating system of running instances

**Answer: A.** Agentless scanning creates snapshots of eligible EBS volumes, scans them and then deletes the snapshots, so no SSM Agent is required. Agent-based scanning needs managed instances. Network reachability analysis does not list packages. ECR scanning covers container images.

**21.** A team wants Amazon ECR images to be rescanned automatically when new CVEs are published, not only when an image is pushed. What should be enabled? _(skill 3.2.3)_

- A. An S3 event notification on the repository bucket that starts a scan
- B. ECR basic scanning with scan on push for the repositories
- C. GuardDuty Malware Protection enabled for all ECR repositories in the account
- D. Inspector enhanced scanning in continuous mode

**Answer: D.** Inspector enhanced scanning with continuous scanning re-evaluates images when new vulnerabilities are published. Basic scanning on push runs only at push time. ECR does not expose a bucket for event notifications. GuardDuty Malware Protection does not scan ECR images.

**22.** A company wants Amazon Inspector to find vulnerabilities in the custom code of its Lambda functions, such as injection flaws and hardcoded secrets, not only in dependencies. What should it enable? _(skill 3.2.3)_

- A. EC2 agentless scanning for the Lambda execution environments
- B. Lambda code scanning in addition to Lambda standard scanning
- C. ECR continuous scanning for the Lambda deployment packages
- D. Lambda standard scanning only

**Answer: B.** Standard scanning finds vulnerable packages in dependencies, and code scanning, which requires standard scanning, analyzes the function's own code for issues such as injection and exposed secrets. EC2 and ECR scanning do not analyze Lambda code.

**23.** A company wants to detect both known vulnerabilities in container images and malicious behavior in running containers on Amazon EKS. Which TWO services should it use? (Choose TWO) _(skill 3.2.3)_

- A. Amazon Inspector for image vulnerabilities in Amazon ECR
- B. GuardDuty Runtime Monitoring for running containers
- C. AWS Trusted Advisor for the EKS worker nodes
- D. AWS Config for the processes inside containers
- E. Amazon Macie for the container file systems

**Answer: A, B.** Inspector scans images for known CVEs, and GuardDuty Runtime Monitoring observes process, file and network activity in running workloads with its security agent. Macie classifies S3 data. Config records resource configuration. Trusted Advisor checks best practices.

**24.** Which compute types are covered by GuardDuty Runtime Monitoring? _(skill 3.2.3)_

- A. Only Lambda functions and Amazon ECS tasks on Fargate
- B. All AWS compute services, including Lambda functions, with no agent needed
- C. EKS clusters, ECS on Fargate and EC2 instances
- D. Only Amazon EKS on Fargate and AWS App Runner services

**Answer: C.** Runtime Monitoring covers EKS, ECS on Fargate and EC2 using the GuardDuty security agent; EKS on Fargate is not supported, and Lambda is not listed. It relies on an agent rather than being agentless.

**25.** A company must patch 2,000 EC2 instances across 20 accounts each month and report compliance centrally, with the least effort. What should it use? _(skill 3.2.4)_

- A. AWS Config rules that patch instances automatically when they become noncompliant
- B. A cron job on each instance that runs the package manager update command every night
- C. An Image Builder pipeline that replaces every instance with a new AMI each hour
- D. A Patch Manager patch policy created with Quick Setup for the organization

**Answer: D.** Patch policies in Quick Setup configure scanning and installation across accounts and Regions in an organization and report patch compliance. Cron jobs give no central control or reporting. Hourly replacement is excessive. Config rules evaluate but do not patch by themselves.

**26.** Security requires that critical operating system patches be installed within seven days of release, but not before they are tested for three days. Which Patch Manager setting supports this? _(skill 3.2.4)_

- A. A maintenance window that runs every 90 days for all instances in the account
- B. A patch baseline with an auto-approval delay of three days for critical patches
- C. A patch baseline that rejects all critical patches until an administrator approves them
- D. An Inspector scan that installs patches when it finds them on instances

**Answer: B.** An auto-approval delay approves patches a set number of days after release, which gives time for testing, and a weekly maintenance window then installs them. Manual approval slows patching. A 90-day window misses the deadline. Inspector reports vulnerabilities but does not install patches.

**27.** A team wants to verify continuously that patched instances no longer have known vulnerabilities and to see which instances are not compliant. Which TWO sources provide this? (Choose TWO) _(skill 3.2.4)_

- A. AWS Artifact reports for the instances
- B. Patch Manager compliance data for the managed instances
- C. Amazon Inspector findings for the instances
- D. CloudWatch Logs Insights queries on the instance logs
- E. AWS Budgets alerts for the accounts

**Answer: B, C.** Patch Manager records whether each instance has the approved patches, and Inspector shows remaining vulnerabilities. Artifact holds AWS compliance reports. Log queries and budgets do not show patch status or vulnerabilities.

**28.** Instances in a private subnet with no internet access fail to install patches through Patch Manager. Systems Manager commands work. What is the most likely cause? _(skill 3.2.4)_

- A. Patch Manager works only for instances that have public IP addresses
- B. The patch baseline must be stored in an S3 bucket in the same subnet
- C. The instances cannot reach the operating system patch repositories
- D. The instances do not have the Inspector agent installed to download patches

**Answer: C.** Patch Manager uses the operating system's package repositories; without a NAT gateway, proxy or local repository they are not reachable. Inspector does not install patches. Public IP addresses are not required. Patch baselines are not stored in subnets.

**29.** Instances in a private subnet with no NAT gateway do not appear as managed nodes in Systems Manager. The instance profile is correct. What should be added? _(skill 3.2.5)_

- A. An internet gateway attached to the private subnet route table
- B. Interface VPC endpoints for ssm, ssmmessages and ec2messages
- C. An Elastic IP address attached to every instance in the subnet
- D. A gateway endpoint for Amazon DynamoDB in the subnet route table

**Answer: B.** Without internet access, the SSM Agent needs interface endpoints for Systems Manager (ssm, ssmmessages and, for older agents, ec2messages). An internet gateway does not serve private subnets. Elastic IPs do not help without a route. DynamoDB endpoints are unrelated.

**30.** A security team enabled Session Manager logging to S3. An auditor notices that some administrator sessions have no session logs. Which sessions are not logged? _(skill 3.2.5)_

- A. Sessions started by users who have MFA enabled on their IAM user
- B. Shell sessions on Linux instances with the screen utility installed
- C. Shell sessions on Windows instances started from the console
- D. Port forwarding and SSH sessions through Session Manager

**Answer: D.** Session Manager cannot log port forwarding or SSH sessions because the traffic is encrypted end to end; standard shell sessions are logged. MFA does not change logging.

**31.** Engineers need SSH access to instances in a private subnet with no public IP addresses, no bastion and no internet gateway, using their own SSH clients. Access must be controlled with IAM and logged in CloudTrail. What should they use? _(skill 3.2.5)_

- A. Amazon WorkSpaces in the same subnet with SSH keys stored on the desktops
- B. A Site-to-Site VPN with a shared private key for all engineers
- C. EC2 Instance Connect Endpoint
- D. An internet-facing Network Load Balancer that forwards port 22 to the instances

**Answer: C.** EC2 Instance Connect Endpoint provides private connections to instances without public IPs or bastions, controlled by IAM and logged in CloudTrail. A VPN with a shared key is weaker and harder to manage. A public load balancer exposes SSH. WorkSpaces adds unnecessary infrastructure and stores keys.

**32.** A team wants to detect infrastructure misconfigurations, such as unencrypted S3 buckets, before CloudFormation templates are deployed. Which TWO tools can check templates in the pipeline? (Choose TWO) _(skill 3.2.6)_

- A. Amazon GuardDuty
- B. AWS CloudFormation Guard with rules for the required settings
- C. cfn-lint
- D. Amazon Inspector network reachability analysis
- E. AWS Shield Advanced

**Answer: B, C.** CloudFormation Guard evaluates templates against policy-as-code rules, and cfn-lint checks templates against the resource specification and best practices. GuardDuty detects threats in running accounts. Inspector reachability analysis needs deployed resources. Shield protects against DDoS.

**33.** A company is building a customer chatbot with Amazon Bedrock. It must block users who try to override the system instructions with prompts such as "ignore all previous instructions". Which guardrail feature addresses this? _(skill 3.2.7)_

- A. A word filter that blocks the word "instructions"
- B. A denied topic that describes the company's products
- C. The prompt attack filter in Bedrock Guardrails
- D. A contextual grounding check for the response

**Answer: C.** The prompt attack filter detects jailbreaks, prompt injection and prompt leakage attempts. A word filter on one word blocks legitimate use and misses rephrasing. Contextual grounding checks responses against source material. A denied topic on the company's products would block normal questions.

**34.** A Bedrock-based assistant must never return customers' phone numbers or email addresses in its answers, but it should still answer the question. Which guardrail configuration fits? _(skill 3.2.7)_

- A. A content filter for the hate, insults and violence categories set at the highest strength
- B. A sensitive information filter that masks those PII types
- C. A word filter that blocks all numbers
- D. A denied topic for customer service questions

**Answer: B.** Sensitive information filters detect PII types such as phone numbers and email addresses and can mask them instead of blocking the whole response. Content filters cover harmful categories, not PII. Denying customer service topics blocks the use case. Blocking all numbers breaks normal answers.

**35.** A retrieval-augmented generation (RAG) application sometimes gives answers that are not supported by the retrieved documents. Which Bedrock Guardrails feature helps detect this? _(skill 3.2.7)_

- A. Contextual grounding checks
- B. Prompt attack filters
- C. Word filters with a custom list
- D. Denied topics for off-topic questions

**Answer: A.** Contextual grounding checks compare a response with the source and the query, and can flag or block answers that are ungrounded or irrelevant. Word filters, denied topics and prompt attack filters address other risks.

**36.** An AI agent built on Amazon Bedrock can call internal APIs that change customer records. Following the OWASP Top 10 for LLM Applications, which TWO controls reduce the risk of excessive agency? (Choose TWO) _(skill 3.2.7)_

- A. Remove all logging of the agent's actions to protect customer privacy
- B. Give the agent AdministratorAccess so that it never fails a task
- C. Give the agent's role only the permissions needed for its approved actions
- D. Let the model decide at runtime which IAM permissions it should receive
- E. Require human confirmation before the agent performs destructive or high-impact actions

**Answer: C, E.** Excessive agency is limited by least-privilege permissions and by human approval for high-impact actions. Broad permissions and letting the model choose its own permissions increase the risk. Removing logs removes oversight.

**37.** A network ACL has rule 100 allowing TCP 22 from 10.0.0.0/16 and rule 90 denying TCP 22 from 0.0.0.0/0. Can an instance at 10.0.1.5 connect on port 22? _(skill 3.3.1)_

- A. No, because rule 90 is evaluated first and denies the traffic
- B. Yes, because allow rules are always evaluated before deny rules
- C. No, because network ACLs do not allow port 22 at all
- D. Yes, because the most specific CIDR range always wins in a network ACL

**Answer: A.** Network ACL rules are evaluated from the lowest number, and the first match decides. Rule 90 matches first and denies. Network ACLs do not use the most specific match, do not evaluate allows first and support any port.

**38.** A company wants to allow outbound HTTPS from its VPCs only to an approved list of domain names, such as updates.example.com, and block all other domains. Which service supports this? _(skill 3.3.1)_

- A. AWS Network Firewall with a stateful domain list rule group
- B. A gateway VPC endpoint for each approved domain name
- C. A security group with an outbound rule that references the domain names
- D. A network ACL with outbound rules for each domain name

**Answer: A.** Network Firewall stateful domain list rules inspect the TLS SNI or HTTP Host header and can allow only listed domains. Security groups and network ACLs work with IP addresses and prefix lists, not domain names. Gateway endpoints exist only for S3 and DynamoDB.

**39.** A company needs to inspect encrypted outbound HTTPS traffic for malware signatures with AWS Network Firewall. What must it configure? _(skill 3.3.1)_

- A. A stateless rule group that drops all TCP 443 traffic in both directions
- B. A Gateway Load Balancer endpoint that sends all of the traffic to AWS Shield Advanced for inspection
- C. A TLS inspection configuration with certificates in ACM
- D. A security group that decrypts traffic at the instance level

**Answer: C.** Network Firewall TLS inspection decrypts, inspects and re-encrypts traffic using certificates stored in ACM. Dropping all 443 traffic blocks the business. Shield does not inspect payloads. Security groups cannot decrypt traffic.

**40.** A VPC uses Route 53 Resolver. The security team wants to block DNS lookups of known malware domains and detect DNS tunneling. Which TWO configurations help? (Choose TWO) _(skill 3.3.1)_

- A. A security group that blocks outbound DNS to the Resolver
- B. A DNS Firewall rule group that blocks a domain list of malware domains
- C. A network ACL that blocks UDP 53 traffic to the Resolver
- D. DNS Firewall Advanced rules that detect DNS tunneling
- E. An S3 bucket policy that denies DNS queries

**Answer: B, D.** DNS Firewall blocks queries to listed domains, and its Advanced rules detect DGA and DNS tunneling. Network ACLs cannot filter traffic to the Route 53 Resolver, blocking DNS with security groups breaks name resolution, and bucket policies do not control DNS.

**41.** To add a subnet-level egress control, a team attaches a custom network ACL to a private subnet; the instances' security group is unchanged. The ACL allows outbound TCP 443 to 0.0.0.0/0 and inbound TCP 22 from the bastion subnet only. Package downloads over HTTPS from the subnet's instances now time out. Which change restores them? _(skill 3.3.1)_

- A. Add an outbound ACL allow for TCP 1024-65535 to 0.0.0.0/0 for the replies.
- B. Add an inbound security group allow for TCP 443 from 0.0.0.0/0 for the replies.
- C. Add an inbound ACL allow for TCP 1024-65535 from 0.0.0.0/0 for the replies.
- D. Add an inbound ACL allow for TCP 443 from 0.0.0.0/0 for the replies.

**Answer: C.** The ACL is stateless: the repository replies from port 443 to the instance's ephemeral port, so the inbound direction needs an allow for the ephemeral destination range. Why the others are wrong: "Add an outbound ACL allow for TCP 1024-65535 to 0.0.0.0/0 for the replies.": Wrong direction. The instance initiated the connection, so the replies arrive inbound; outbound ephemeral rules are what a server subnet needs for its responses. "Add an inbound security group allow for TCP 443 from 0.0.0.0/0 for the replies.": Security groups are stateful, so replies to an allowed outbound connection are already permitted; the drop is happening at the stateless ACL. "Add an inbound ACL allow for TCP 443 from 0.0.0.0/0 for the replies.": ACL rules match the destination port. The reply's destination is the client's ephemeral port, not 443, so an inbound 443 rule never matches it. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**42.** A company connects its data center to AWS with AWS Direct Connect. Compliance requires that traffic over the connection be encrypted at layer 2 at line rate. What should it use? _(skill 3.3.2)_

- A. AWS Client VPN on each server in the data center
- B. A public virtual interface with an IPsec VPN that runs in software on the routers
- C. TLS on every application connection with no changes to the link
- D. MAC Security (MACsec) on a supported dedicated Direct Connect connection

**Answer: D.** MACsec provides layer 2 encryption on supported dedicated Direct Connect connections. A VPN encrypts at layer 3 and adds overhead. Client VPN is for users. TLS protects only applications that use it, not the link.

**43.** A company has a Direct Connect connection without MACsec support and must encrypt all traffic between its data center and its VPCs. Which solution meets this need? _(skill 3.3.2)_

- A. A NAT gateway in each VPC
- B. A Site-to-Site VPN over the Direct Connect connection
- C. A second Direct Connect connection in another location
- D. VPC peering between the data center and the VPC

**Answer: B.** Running an IPsec Site-to-Site VPN over Direct Connect adds encryption while keeping the private path. Another connection adds redundancy, not encryption. VPC peering connects VPCs only. NAT gateways do not encrypt traffic.

**44.** A company uses AWS Verified Access. Access must be granted only to users in the finance group whose devices are managed. Where is this rule written? _(skill 3.3.3)_

- A. In a Verified Access policy that uses trust provider data
- B. In a network ACL attached to the application subnet
- C. In an S3 bucket policy for the application files
- D. In a security group attached to the application's internal load balancer

**Answer: A.** Verified Access policies, written in Cedar, evaluate claims from identity and device trust providers for each request. Security groups and network ACLs work with IP addresses, not user groups or device posture. Bucket policies do not apply to applications.

**45.** A company has 50 VPCs connected to a transit gateway. Traffic between production and development VPCs must be blocked, and all traffic to the internet must go through a central inspection VPC. How should it design this? _(skill 3.3.4)_

- A. Use one large VPC with a subnet per team instead of the transit gateway
- B. Use one transit gateway route table for all 50 VPCs and rely on the security groups in every VPC to block traffic
- C. Separate transit gateway route tables per environment, with egress routed to the inspection VPC
- D. Use VPC peering between every pair of VPCs and remove the transit gateway and the inspection VPC

**Answer: C.** Separate route tables control which attachments can reach each other, and routes to the inspection VPC send egress traffic through the central firewall. One route table allows all VPCs to reach each other. Full-mesh peering does not scale and has no central inspection. One VPC weakens isolation.

**46.** A security architect must control east-west traffic between microservices in the same VPC. Which TWO controls apply? (Choose TWO) _(skill 3.3.4)_

- A. A Route 53 public hosted zone for the services
- B. AWS Shield Advanced on the internal services
- C. Security groups that reference other security groups instead of CIDR ranges
- D. An internet gateway attached to the VPC
- E. Network ACLs on the subnets of the different service tiers

**Answer: C, E.** Security groups that reference each other allow only the intended service-to-service traffic, and network ACLs add a subnet-level layer. An internet gateway, a public hosted zone and Shield do not control internal traffic.

**47.** A security team wants to find all network paths in its VPCs that allow internet traffic to reach databases, including paths through load balancers and peering connections, without sending any traffic. Which service should it use? _(skill 3.3.5)_

- A. Amazon GuardDuty Runtime Monitoring
- B. VPC Flow Logs with Athena
- C. AWS WAF with Bot Control
- D. Network Access Analyzer

**Answer: D.** Network Access Analyzer uses network access scopes to find unintended paths by analyzing configuration, without sending traffic. Flow logs show only traffic that already happened. GuardDuty detects threats. WAF filters web requests.

**48.** A company wants a regular list of EC2 instances that have ports reachable from the internet, together with the path that allows the access. Which service produces these findings? _(skill 3.3.5)_

- A. Amazon Macie bucket inventory and findings
- B. AWS Trusted Advisor service limit checks for EC2
- C. AWS Artifact reports
- D. Amazon Inspector network reachability findings

**Answer: D.** Inspector network reachability findings show open ports reachable from outside the VPC and the network path, such as the internet gateway, route table and security group. Trusted Advisor limits, Macie and Artifact do not produce these findings.

**49.** A company serves static files from an S3 bucket to users worldwide. It wants DDoS resilience at the edge and to keep the bucket private. Which design meets these goals with the least effort? _(skill 3.1.1)_

- A. Replicate the bucket to every Region and use Route 53 latency routing to the public bucket endpoints
- B. Serve the files through CloudFront with origin access control, which also brings Shield Standard protection at the edge
- C. Make the bucket public and enable S3 Transfer Acceleration so that requests use the AWS edge network
- D. Put the bucket behind a Network Load Balancer with security groups that allow all IP addresses

**Answer: B.** CloudFront spreads traffic across edge locations, includes Shield Standard protection, and OAC keeps the bucket private. A public bucket with Transfer Acceleration exposes the bucket. NLBs cannot target S3 buckets this way. Public replicas in every Region are costly and still public.

**50.** An online service is licensed only for customers in Canada and the United States. Requests from other countries must be blocked at the edge for the whole site. What is the simplest solution? _(skill 3.1.3)_

- A. Use Route 53 latency-based routing to send other countries to a blank page
- B. Use CloudFront geographic restrictions with an allow list of CA and US
- C. Use an ALB listener rule that checks the Accept-Language header of each request
- D. Use a network ACL that denies the IP ranges of every other country

**Answer: B.** CloudFront geographic restrictions allow or block whole countries at the edge with no code. Accept-Language is set by the client and is not a location. Maintaining country IP ranges in network ACLs is impractical and hits rule limits. Latency routing does not enforce location.

**51.** A company wants to add a commercial vendor's managed rule set for WordPress attacks to its existing AWS WAF web ACL. How should it do this? _(skill 3.1.4)_

- A. Ask AWS Support to copy the vendor rules into the AWS managed rule groups list
- B. Import the vendor's rule file into an S3 bucket and point the web ACL's rule source to that bucket
- C. Install the vendor's agent on CloudFront edge locations through Systems Manager
- D. Subscribe to the vendor's managed rule group in AWS Marketplace and add it to the web ACL

**Answer: D.** Third-party managed rule groups are sold through AWS Marketplace and, once subscribed, are added to a web ACL like AWS managed rule groups. Web ACLs do not read rules from S3. AWS Support does not copy vendor rules. You cannot install agents at edge locations.

**52.** AWS WAF logs must be streamed to a third-party analytics platform in near real time. Which logging destination supports delivery to many third-party HTTP endpoints? _(skill 3.1.4)_

- A. Amazon EBS gp3 volume
- B. Amazon ElastiCache
- C. Amazon Data Firehose
- D. Amazon SQS standard queue

**Answer: C.** AWS WAF can send logs to CloudWatch Logs, S3 or Data Firehose, and Firehose can deliver to many third-party HTTP endpoints. SQS, EBS and ElastiCache are not WAF logging destinations.

**53.** An Image Builder pipeline includes test components. What happens when one of the tests fails? _(skill 3.2.1)_

- A. The image is distributed with a warning tag that marks it as untested
- B. The failed test is skipped, and the image is distributed in the next scheduled build cycle
- C. The image is not distributed
- D. The build instance is kept running so that the image is distributed manually

**Answer: C.** Image Builder distributes an image only after the build, validate and test phases succeed. A failed test stops the pipeline before distribution, and build instances are terminated on failure by default.

**54.** A company builds container images in a pipeline and wants to reduce the attack surface of its production images. Which practice best supports this? _(skill 3.2.1)_

- A. Use the largest base image so that all debugging tools are available in production containers
- B. Run every container as root so that permission errors cannot occur in production
- C. Store database credentials in the image so that containers can start without network calls
- D. Use minimal base images, a non-root user and scanning before the push to ECR

**Answer: D.** Minimal images contain fewer packages that could be vulnerable, non-root users limit what an attacker can do, and scanning finds known vulnerabilities before release. Large images, root users and embedded secrets all increase risk.

**55.** An application on EC2 needs to read from one S3 bucket. What is the recommended way to give it credentials? _(skill 3.2.2)_

- A. Allow public read access to the bucket so that the instance needs no credentials at all
- B. Attach an instance profile with a role that allows s3:GetObject on that bucket
- C. Create an IAM user and store its access keys in a file on the instance's root volume
- D. Store the root user's access keys in the instance user data with a reminder to rotate them

**Answer: B.** An instance profile delivers temporary role credentials through the instance metadata service, rotated automatically. Long-term keys in files or user data can leak, and root keys should never be used. Making the bucket public exposes the data to everyone.

**56.** A Lambda function must write objects to an S3 bucket. Where should this permission be defined? _(skill 3.2.2)_

- A. In the function's resource-based policy
- B. In the bucket's CORS configuration
- C. In the function's execution role
- D. In an environment variable of the function that holds an access key

**Answer: C.** The execution role is the identity that the function assumes when it runs, so its policies grant access to other services. The function's resource-based policy controls who can invoke the function. CORS is for browsers. Access keys in environment variables are long-term credentials and should be avoided.

**57.** A CodeBuild project must push images to Amazon ECR. Which identity should hold the ECR permissions? _(skill 3.2.2)_

- A. The CodeBuild service role used by the project
- B. The developer's own console role, passed in the buildspec file
- C. An IAM user whose access keys are stored as plaintext environment variables in the project
- D. The root user of the account, called through the AWS CLI inside the buildspec

**Answer: A.** CodeBuild runs builds with the service role configured for the project, which provides temporary credentials. Plaintext access keys and root credentials are risky. A developer's console role should not be embedded in builds.

**58.** A company wants administrators to get shell access to EC2 instances in private subnets without opening inbound ports, without bastion hosts and with all sessions logged. What should it use? _(skill 3.2.5)_

- A. Systems Manager Session Manager with session logging to S3 or CloudWatch Logs
- B. SSH from the internet with security groups that allow port 22 from 0.0.0.0/0
- C. Remote Desktop with network ACLs that allow port 3389 from the office
- D. A bastion host in a public subnet with shared SSH keys for all administrators

**Answer: A.** Session Manager needs no inbound ports or bastions, is controlled with IAM and can log session activity to S3 or CloudWatch Logs. The other options open inbound ports or share keys.

**59.** Developers want security issues in their code, such as hardcoded credentials and injection risks, to be flagged in the IDE while they write it. Which AWS tool supports this? _(skill 3.2.6)_

- A. AWS Config managed rules for code repositories
- B. Amazon Q Developer security scanning in the IDE
- C. Amazon Macie automated sensitive data discovery
- D. AWS Trusted Advisor security checks

**Answer: B.** Amazon Q Developer can scan code in the IDE for security issues and suggest fixes. Trusted Advisor checks account settings. Macie scans data in S3. Config evaluates resource configuration, not code.

**60.** A company wants its CI/CD pipeline to fail the build when the application's dependencies contain critical known vulnerabilities. Which approach fits best? _(skill 3.2.6)_

- A. Add a manual approval step where a developer reads the dependency list
- B. Disable dependency updates so that new vulnerabilities are never introduced
- C. Scan the production instances once a month after deployment is finished
- D. Add a pipeline stage that scans dependencies and stops on critical findings

**Answer: D.** An automated scan stage that fails on critical findings catches vulnerable dependencies before they ship. Manual reading is unreliable. Monthly scans in production are too late. Freezing dependencies stops security fixes from arriving.

**61.** Which item is part of the OWASP Top 10 for LLM Applications (2025)? _(skill 3.2.7)_

- A. LLM01 Prompt Injection
- B. LLM11 Buffer Overflow
- C. A01 Broken Access Control
- D. A03 Cross-Site Request Forgery

**Answer: A.** The OWASP Top 10 for LLM Applications 2025 starts with LLM01 Prompt Injection and includes items such as Sensitive Information Disclosure and Excessive Agency. Broken Access Control is item A01 of the general OWASP Top 10 web list. Cross-site request forgery is not item A03 of the web list, and the LLM list has no item LLM11.

**62.** A web server's security group allows inbound TCP 443 from 0.0.0.0/0. The subnet's custom network ACL allows inbound 443 and outbound 443 only. Clients cannot complete connections. What is missing? _(skill 3.3.1)_

- A. An outbound security group rule for TCP 1024-65535 to the clients
- B. A route to a NAT gateway for the return traffic of the clients
- C. An outbound network ACL rule for TCP 1024-65535 to the clients
- D. An inbound security group rule for TCP 1024-65535 from the clients

**Answer: C.** Network ACLs are stateless, so the responses to clients, which go to ephemeral ports, need an outbound rule. Security groups are stateful and allow return traffic automatically. Clients reach a public web server through the internet gateway, not a NAT gateway.

**63.** A company's DNS Firewall configuration for a VPC is set to fail closed. What happens if DNS Firewall does not respond to a query? _(skill 3.3.1)_

- A. The query is logged and retried every 60 seconds
- B. The query is blocked
- C. The query is sent to a public DNS resolver
- D. The query is allowed and sent to the Resolver

**Answer: B.** With fail closed, which is the default fail mode, DNS Firewall blocks queries it cannot evaluate. Fail open lets them through. Queries are not redirected to public resolvers or retried by DNS Firewall.

**64.** A company needs a highly available Site-to-Site VPN to a VPC. Which TWO statements describe AWS Site-to-Site VPN? (Choose TWO) _(skill 3.3.2)_

- A. Each VPN connection has two tunnels for redundancy
- B. Tunnels use IPsec to encrypt traffic between the customer gateway and AWS
- C. Each VPN connection has one tunnel, so two connections are always needed for encryption
- D. VPN connections use TLS 1.3 for all traffic between the tunnels
- E. Traffic is encrypted only when it uses a public virtual interface on Direct Connect

**Answer: A, B.** Each Site-to-Site VPN connection provides two IPsec tunnels to different endpoints for redundancy. A single connection already has two tunnels and is encrypted. Encryption does not depend on Direct Connect, and the tunnels use IPsec, not TLS.

**65.** A company connects to a partner's cloud network and wants traffic between them to stay encrypted and to be allowed only for specific prefixes. What design should it use? _(skill 3.3.2)_

- A. An internet gateway with a security group that allows all traffic from the partner's cloud
- B. An unencrypted public connection with a CloudFront distribution in front of the partner
- C. An IPsec VPN with route filtering that advertises and accepts only the approved prefixes
- D. A VPC peering connection between AWS and the partner's cloud provider

**Answer: C.** An IPsec VPN encrypts traffic between networks, and route filtering limits which prefixes can be reached. Open security groups do not encrypt traffic. VPC peering works only between AWS VPCs. CloudFront is not a network link.

**66.** A company wants remote employees to access internal web applications without a VPN, with each request checked against the user's identity and the device's security posture. Which service is designed for this? _(skill 3.3.3)_

- A. AWS Site-to-Site VPN
- B. Amazon CloudFront
- C. AWS Verified Access
- D. AWS Client VPN

**Answer: C.** Verified Access evaluates each request against policies that use identity and device trust data, and gives access without a VPN. Client VPN gives network-level access after connecting. Site-to-Site VPN connects networks. CloudFront delivers content and does not evaluate device posture.

**67.** A company wants on-premises applications to call an internal service in a VPC privately, with mutual authentication and encryption. Which TWO components support this? (Choose TWO) _(skill 3.3.3)_

- A. An internet-facing load balancer with no authentication
- B. Security groups that allow all traffic from 0.0.0.0/0
- C. A private connection such as a Site-to-Site VPN or Direct Connect to the VPC
- D. TLS with mutual authentication between the applications and the service
- E. A public S3 bucket that holds the request data

**Answer: C, D.** A private connection keeps traffic off the public internet, and mutual TLS authenticates both sides and encrypts the traffic. Public buckets, unauthenticated public load balancers and open security groups expose the service.

**68.** Remote users connect to AWS through AWS Client VPN. The security team wants users to authenticate through the corporate SAML identity provider. Which Client VPN authentication option fits? _(skill 3.3.3)_

- A. Mutual authentication with a self-signed certificate on each laptop only
- B. No authentication, with security groups that limit the client CIDR range
- C. Active Directory authentication with the local Windows accounts on the laptops
- D. Federated authentication with SAML

**Answer: D.** Client VPN supports SAML-based federated authentication, which uses the corporate IdP. Mutual certificate authentication alone does not use the IdP. Local Windows accounts are not a directory. Client VPN always requires authentication, and a server certificate in ACM.

**69.** A three-tier application has web, application and database tiers. The database must not be reachable from the internet and must not reach the internet. What is the best subnet design? _(skill 3.3.4)_

- A. Use isolated subnets with no route to an internet gateway or NAT gateway
- B. Place the database in the same subnet as the web tier to simplify routing
- C. Place the database in public subnets with security groups that block all of the inbound traffic
- D. Place the database in private subnets with a NAT gateway for outbound traffic

**Answer: A.** Isolated subnets have no route to the internet in either direction. Public subnets have an internet route. A NAT gateway gives outbound internet access, which is not allowed. Sharing a subnet with the web tier weakens segmentation.

**70.** A company wants to inspect traffic between VPCs and traffic to the internet with a fleet of third-party firewall appliances that scale automatically. Which AWS component distributes traffic to the appliances transparently? _(skill 3.3.4)_

- A. Gateway Load Balancer
- B. Network Load Balancer in each spoke VPC
- C. Amazon CloudFront
- D. Application Load Balancer

**Answer: A.** Gateway Load Balancer distributes traffic transparently to virtual appliances and scales them, often with GWLB endpoints in an inspection VPC. ALB and NLB are not transparent bump-in-the-wire inserts. CloudFront is an edge service.

**71.** A security team wants to remove unnecessary network access. Which TWO actions help? (Choose TWO) _(skill 3.3.5)_

- A. Open all ports between VPCs to simplify troubleshooting
- B. Give every instance a public IP address to make inventory easier
- C. Remove security group rules that allow 0.0.0.0/0 on administrative ports and use Session Manager instead
- D. Replace a VPN that gives full network access with AWS Verified Access for specific applications
- E. Add an internet gateway to every isolated subnet for monitoring purposes

**Answer: C, D.** Removing open administrative ports and using Session Manager reduces exposure, and Verified Access gives per-application access instead of whole-network access. The other options add access.

**72.** A Network Access Analyzer scope reports a path from an internet gateway to an EC2 instance on port 3389. The instance should only be reachable from the corporate network. Which fix is most appropriate? _(skill 3.3.5)_

- A. Limit the port 3389 rule to the corporate CIDR range
- B. Move the instance to a larger instance type that has more network bandwidth
- C. Enable VPC Flow Logs on the subnet to watch who connects on port 3389
- D. Delete the Network Access Analyzer scope so that the finding is no longer reported

**Answer: A.** Restricting the security group rule to the corporate range closes the unintended path. Deleting the scope hides the problem. Flow logs observe but do not block. Instance size does not affect access.


## Domain 4: Identity and Access Management

**1.** A company with 80 AWS accounts uses Okta as its workforce identity provider. Employees must sign in once and reach the accounts they need, and joiners and leavers must be reflected in AWS automatically. What should the company set up? _(skill 4.1.1)_

- A. An IAM SAML provider and a set of IAM roles in each of the 80 accounts, with users and groups created by hand in every account
- B. Amazon Cognito user pools in each account, federated with Okta through a custom OIDC application
- C. IAM users in a central account with long-term access keys that are rotated every 90 days
- D. IAM Identity Center with Okta as the external IdP and SCIM provisioning

**Answer: D.** Identity Center connects to an external IdP for sign-in, and SCIM automatically provisions and deprovisions users and groups, which assignments require. Per-account SAML roles are much more work. IAM users with long-term keys are discouraged. Cognito is for customer-facing applications, not workforce access to accounts.

**2.** A mobile app lets customers sign up and sign in, and then upload photos directly to a private S3 prefix that belongs to each user. Which combination should be used? _(skill 4.1.1)_

- A. A Cognito user pool for sign-in and an identity pool for AWS credentials
- B. A Cognito user pool only, with the user's ID token sent directly to S3 as the signature
- C. An IAM user per customer, with access keys embedded in the app at installation time
- D. IAM Identity Center for sign-in and permission sets for each mobile app customer

**Answer: A.** The user pool authenticates customers, and the identity pool exchanges the token for temporary AWS credentials whose policy can scope access to the user's own prefix. Identity Center is for workforce users. IAM users per customer do not scale and embed keys. S3 does not accept Cognito ID tokens as request signatures.

**3.** A company uses IAM Identity Center with its built-in directory. Security wants phishing-resistant MFA for all users. Which TWO statements are correct? (Choose TWO) _(skill 4.1.1)_

- A. SMS is the only MFA method that Identity Center supports
- B. MFA is enabled by default for Identity Center directory users
- C. MFA cannot be used with the Identity Center directory
- D. Users can register FIDO2 security keys or passkeys as MFA devices
- E. Each user can register only one MFA device

**Answer: B, D.** MFA is on by default for the Identity Center directory, and users can register FIDO devices such as security keys and passkeys, which resist phishing, as well as authenticator apps. Users can register several devices. SMS is not the supported method.

**4.** A company federates IAM Identity Center with an external SAML IdP. Where should MFA be enforced for these users? _(skill 4.1.1)_

- A. In the external identity provider, which performs the authentication
- B. In an IAM policy condition in each member account that requires MFA
- C. In a Cognito user pool placed in front of Identity Center
- D. In Identity Center's MFA settings, which apply to external IdP users too

**Answer: A.** When an external IdP is the identity source, the IdP authenticates the user, so MFA is enforced there; Identity Center MFA settings apply to its own directory and AD sources. IAM conditions in member accounts do not cause the IdP to prompt for MFA. Cognito is not part of this flow.

**5.** A machine-to-machine integration needs to call a company's API protected by Amazon Cognito, without any user involved. Which flow should be used? _(skill 4.1.1)_

- A. The implicit grant with a user pool app client that returns tokens directly in the browser URL
- B. An IAM user per partner with a console password and MFA device
- C. A Cognito identity pool guest role that is shared with the partner's servers
- D. The OAuth 2.0 client credentials grant with a user pool app client and resource server scopes

**Answer: D.** Client credentials is the OAuth flow for machine-to-machine access, and resource server scopes define what the client can call. The implicit grant is for browsers and is not recommended. Guest roles and IAM console users are not suited to this.

**6.** A Cognito user pool for a banking app must detect sign-ins with leaked credentials and ask for extra verification when a sign-in looks risky. Which feature provides this? _(skill 4.1.1)_

- A. AWS WAF with a geo match rule attached to the API Gateway stage of the app
- B. An identity pool role mapping rule that denies users with risky claims
- C. A Lambda authorizer on API Gateway that blocks every request that comes from a device it has not seen before
- D. Cognito threat protection with adaptive authentication

**Answer: D.** Cognito threat protection, part of the Plus plan, detects compromised credentials and uses adaptive authentication to ask for MFA or block risky sign-ins. A Lambda authorizer and WAF work after or around sign-in and do not assess sign-in risk. Identity pool role mapping does not evaluate risk.

**7.** An application on premises must call AWS APIs. The company already has a private PKI that issues X.509 certificates to its servers. What is the recommended way to avoid long-term AWS access keys? _(skill 4.1.1)_

- A. An IAM user with access keys stored in a file on each server
- B. A Cognito user pool with a user for each server
- C. IAM Identity Center with a permission set for each server
- D. IAM Roles Anywhere with a trust anchor for the company's CA

**Answer: D.** IAM Roles Anywhere lets workloads outside AWS exchange an X.509 certificate from a trusted CA for temporary role credentials. IAM users with access keys are long-term credentials. Cognito user pools and Identity Center are for human users.

**8.** A company has applications that authenticate users against an on-premises Active Directory. It wants to use the same accounts for IAM Identity Center sign-in without synchronizing passwords to AWS. Which option supports this? _(skill 4.1.1)_

- A. IAM users created by a script for every account in the on-premises directory
- B. Amazon Cognito user pool with a CSV import of all AD users and passwords
- C. Simple AD, which copies the password hashes from the on-premises domain into a directory in AWS
- D. AD Connector pointed at the on-premises domain controllers

**Answer: D.** AD Connector is a proxy that sends authentication requests to on-premises AD without storing users in the cloud. Cognito imports cannot import passwords this way. Simple AD is a separate standalone directory and does not copy hashes. Scripted IAM users duplicate identities.

**9.** A developer's script assumes a role and requests DurationSeconds of 14,400 (4 hours). The call fails. The role's maximum session duration is 1 hour. What should be changed? _(skill 4.1.2)_

- A. Raise the role's maximum session duration to 4 hours or more
- B. Change DurationSeconds to 43,200, which is the maximum value that STS allows for any AssumeRole call
- C. Use GetSessionToken with the role ARN to get a 4-hour session for the role
- D. Assume the role through role chaining to get a longer session than the role setting

**Answer: A.** The requested duration cannot exceed the role's maximum session setting (1–12 hours). 43,200 also exceeds the role's setting. Role chaining limits sessions to 1 hour. GetSessionToken returns credentials for the calling user, not a role.

**10.** A Lambda function assumes role A, and then uses role A's credentials to assume role B with DurationSeconds set to 7,200. The second call fails. Why? _(skill 4.1.2)_

- A. DurationSeconds must always be exactly 3,600 for every AssumeRole call
- B. Role B's trust policy cannot trust another role
- C. Role chaining limits the session to a maximum of 1 hour
- D. Lambda functions are not allowed to call AssumeRole from their code

**Answer: C.** Assuming a role with credentials from another role is role chaining, and it is limited to 1 hour; a larger value fails. Trust policies can trust roles. DurationSeconds can range from 900 seconds up to the role maximum for direct assumptions. Lambda code can call AssumeRole.

**11.** A SaaS vendor assumes a role in each customer's account. Customers must be protected from the vendor being tricked into acting on another customer's account. What should the role's trust policy require? _(skill 4.1.2)_

- A. An aws:SourceIp condition with the customer's office IP range
- B. An aws:MultiFactorAuthPresent condition set to true for the vendor
- C. A Principal element of "*" so that the vendor can use any of its accounts
- D. An sts:ExternalId condition with a value unique to each customer

**Answer: D.** A unique external ID per customer prevents the confused deputy problem. The vendor's calls do not come from the customer's office IP range. The vendor's automation cannot use MFA. A wildcard principal lets anyone assume the role.

**12.** A presigned URL created by an application running on EC2 stops working after a few hours, although it was created with an expiration of 7 days. Why? _(skill 4.1.2)_

- A. Presigned URLs work only when created by the root user of the account
- B. Presigned URLs can never be valid for more than 15 minutes
- C. The instance role credentials that signed it expired
- D. The S3 bucket automatically rotated its encryption key, which invalidated all URLs signed before the rotation

**Answer: C.** A presigned URL cannot outlive the credentials that signed it; instance role credentials last a few hours. With IAM user credentials, SigV4 URLs can last up to 7 days. Key rotation does not invalidate URLs. The root user is not required.

**13.** A company wants to deny any request that uses a presigned URL signed more than 10 minutes ago, even if the URL's expiration is longer. Which control supports this? _(skill 4.1.2)_

- A. A bucket policy condition on s3:signatureAge
- B. A KMS key policy that allows decryption for 10 minutes only
- C. A bucket CORS rule with a MaxAgeSeconds value of 600
- D. An S3 Lifecycle rule that deletes objects after 10 minutes

**Answer: A.** The s3:signatureAge condition key lets a bucket policy deny requests whose signature is older than a set age. CORS MaxAgeSeconds controls browser caching of preflight results. Lifecycle rules delete objects. KMS key policies do not track signature age.

**14.** An auditor wants every role session to carry the identity of the human who started it, even when sessions are chained through several roles. Which TWO measures support this? (Choose TWO) _(skill 4.1.2)_

- A. Set sts:SourceIdentity when the first role is assumed
- B. Use long-term IAM user keys for all chained calls
- C. Require sts:SourceIdentity in the trust policies of the roles
- D. Use the same role session name in every chained session
- E. Disable CloudTrail management events for STS

**Answer: A, C.** SourceIdentity is set at the first assumption, persists across role chaining and is logged in CloudTrail; trust policies can require it. A fixed session name hides who made the call. Long-term keys and disabled logging reduce accountability.

**15.** A company recently enabled a new opt-in Region. Temporary credentials obtained from the global STS endpoint fail in that Region. What is the recommended fix? _(skill 4.1.2)_

- A. Use a Regional STS endpoint
- B. Create a new AWS account for the opt-in Region and assume a role in that account instead
- C. Use long-term IAM user access keys in the new Region instead of STS
- D. Turn off the opt-in Region and use only Regions enabled by default

**Answer: A.** Tokens from Regional STS endpoints are valid in all Regions, and AWS recommends Regional endpoints. Tokens from the global endpoint are valid only in Regions enabled by default unless the account setting is changed. Long-term keys, new accounts or disabling the Region are unnecessary.

**16.** An IAM user must use MFA before running sensitive CLI commands with long-term access keys. Which API returns temporary credentials that carry MFA context for this user? _(skill 4.1.2)_

- A. GetFederationToken without any MFA parameters
- B. GetCallerIdentity with the MFA device ARN
- C. AssumeRoleWithWebIdentity with an ID token from a social provider
- D. GetSessionToken with the MFA serial number and token code

**Answer: D.** GetSessionToken with MFA parameters returns temporary credentials marked as MFA-authenticated, which satisfy aws:MultiFactorAuthPresent conditions. GetFederationToken without MFA does not. AssumeRoleWithWebIdentity is for web identity federation. GetCallerIdentity only returns identity details.

**17.** Users federated through IAM Identity Center see an account in the AWS access portal, but they get AccessDenied for actions they expect to be allowed. The permission set was updated an hour ago. What should the administrator check first? _(skill 4.1.3)_

- A. Whether the S3 bucket for CloudTrail has versioning enabled
- B. Whether the users' passwords in the external identity provider have expired since the update
- C. Whether the account's root user has MFA enabled
- D. Whether the updated permission set was provisioned

**Answer: D.** Changes to a permission set must be provisioned to the accounts where it is assigned; until then, the role in the account keeps the old policies. Expired passwords would block sign-in, not specific actions. Root MFA and the CloudTrail bucket do not affect these permissions.

**18.** New employees are added to a group in the external IdP, but they cannot see any accounts in the IAM Identity Center access portal. SAML sign-in succeeds. What is the most likely cause? _(skill 4.1.3)_

- A. The external IdP's SAML signing certificate expired, so Identity Center rejects the SAML response
- B. The users have not registered an MFA device in the IAM console
- C. The permission set's session duration is shorter than one hour
- D. The users and group were never provisioned to Identity Center

**Answer: D.** Identity Center cannot query the IdP through SAML, so users and groups must be provisioned (by SCIM or manually) before assignments apply. Session duration does not hide accounts. IAM console MFA is unrelated. An expired certificate would stop sign-in, which works here.

**19.** Users of a Cognito identity pool with SAML federation receive credentials for the default authenticated role, although role mapping rules exist. Some users get more access than intended. What explains this? _(skill 4.1.3)_

- A. Cognito identity pools always ignore the role mapping rules that are defined for SAML identity providers
- B. No rule matched, and the pool falls back to the default authenticated role
- C. Role mapping rules are evaluated only for unauthenticated guest users
- D. The SAML provider issued ID tokens that are too large for the identity pool

**Answer: B.** When no rule matches, the setting decides whether to use the default authenticated role or deny the request; using the default role can give access to users meant for other apps. Rules apply to SAML providers and to authenticated users. Token size is not the cause.

**20.** An engineer's AssumeRole call with MFA fails with AccessDenied, although the trust policy requires aws:MultiFactorAuthPresent. Which TWO causes are possible? (Choose TWO) _(skill 4.1.3)_

- A. The SerialNumber and TokenCode parameters were not passed in the call
- B. The engineer called the Regional STS endpoint
- C. The role's maximum session duration is longer than 1 hour
- D. The role has a permissions boundary attached
- E. The MFA code was expired or already used

**Answer: A, E.** For MFA-protected AssumeRole, the caller must pass the MFA device serial number and a valid current code; a missing or expired code causes AccessDenied. A long maximum session, a boundary on the role or a Regional endpoint do not cause this error.

**21.** An S3 bucket in account A must be readable by a role in account B. The bucket is encrypted with a customer managed KMS key in account A. Which permissions are required? _(skill 4.2.1)_

- A. Allows in the bucket and key policies in A and in the role's policy in B
- B. Only the bucket policy in account A must allow the role from account B
- C. Only the role's identity policy in account B must allow s3:GetObject on the bucket
- D. The role must be added to the key policy of the aws/s3 AWS managed key in account A instead of a customer managed key

**Answer: A.** Cross-account access needs an allow on both sides: the resource policies in account A (bucket and key) and the identity policy in account B. A resource policy alone or an identity policy alone is not enough across accounts. AWS managed keys cannot be used cross-account because their policies cannot be changed.

**22.** A company wants its own application, not AWS, to make fine-grained authorization decisions, such as whether a user can approve an expense report in the app. Which service fits? _(skill 4.2.1)_

- A. IAM policies attached to every application user in the account
- B. AWS Resource Access Manager shares for each expense report
- C. AWS Organizations SCPs attached to the application account
- D. Amazon Verified Permissions with policies written in Cedar

**Answer: D.** Verified Permissions provides authorization for custom applications with Cedar policies, evaluating app-specific principals, actions and resources. IAM controls access to AWS APIs, not app objects. SCPs limit accounts. RAM shares AWS resources.

**23.** A role's trust policy allows the principal "arn:aws:iam::111122223333:root". What does this mean? _(skill 4.2.1)_

- A. Principals in that account that IAM policies there allow to assume it
- B. No one can assume the role until a resource policy is added
- C. Every AWS account in the world can assume the role, as long as the caller signs the request
- D. Only the root user of account 111122223333 can assume the role

**Answer: A.** Specifying the account root in a trust policy delegates to the account: its administrators decide with IAM policies which principals can assume the role. It does not mean only the root user, and it does not open the role to everyone.

**24.** IAM Roles Anywhere is used by servers in a data center. The security team wants only certificates from a specific CA and with a specific subject to assume a role. Which TWO controls apply? (Choose TWO) _(skill 4.2.1)_

- A. In the role trust policy, require aws:SourceArn to match the trust anchor ARN
- B. Store the private keys of the servers in an S3 bucket with public read access
- C. Trust every CA in the account because the account is the trust boundary anyway
- D. Use an IAM user with access keys as a fallback for each server
- E. Add conditions on certificate attributes, such as the subject, in the role trust policy

**Answer: A, E.** The trust policy should reference the trust anchor's ARN and can match certificate attributes such as the subject. Because any trust anchor in the account could otherwise be used, these conditions narrow access. Public private keys and fallback access keys are insecure.

**25.** An SQS queue in account A must accept messages only from principals in the company's AWS organization. What is the simplest condition in the queue policy? _(skill 4.2.1)_

- A. aws:PrincipalOrgID equal to the organization ID
- B. aws:RequestedRegion equal to the queue's Region
- C. aws:username equal to the list of all users
- D. aws:SourceIp equal to the IP ranges of every account

**Answer: A.** aws:PrincipalOrgID matches any principal from accounts in the organization, so new accounts are covered automatically. Source IPs and user names are hard to maintain and do not cover roles. RequestedRegion does not identify the caller.

**26.** An engineer must be able to launch EC2 instances with a specific role, but must not be able to attach any other role. Which permission controls this? _(skill 4.2.1)_

- A. sts:AssumeRole on every role in the account
- B. iam:CreateRole limited to that role's path
- C. ec2:AssociateIamInstanceProfile with no resource limit
- D. iam:PassRole limited to that role's ARN

**Answer: D.** To attach a role to a service, a user needs iam:PassRole for that role, and limiting the resource to one ARN prevents passing others. CreateRole creates roles. AssumeRole uses the role directly. An unrestricted association permission still depends on PassRole and is not the control.

**27.** A company stores shared reports in an S3 bucket in a central account. Roles in all accounts of its organization must read them, and no one outside the organization may. Which TWO policy elements achieve this? (Choose TWO) _(skill 4.2.1)_

- A. A bucket policy with Principal "*" and no conditions
- B. ACLs that grant the AllUsers group read access
- C. A bucket policy statement that allows s3:GetObject with aws:PrincipalOrgID equal to the organization ID
- D. An SCP that grants s3:GetObject to all member accounts
- E. Identity policies in the member accounts that allow s3:GetObject on the bucket

**Answer: C, E.** Cross-account access needs the bucket policy to allow the principals (here, any principal in the organization) and the identity policy in each account to allow the action. An unconditioned wildcard or AllUsers ACL makes the bucket public. SCPs never grant permissions.

**28.** A company wants developers to start and stop only EC2 instances whose Project tag matches the developer's own Project tag. Which policy condition implements this ABAC design? _(skill 4.2.2)_

- A. ec2:ResourceTag/Project equal to ${aws:PrincipalTag/Project}
- B. aws:RequestedRegion equal to the developer's home Region
- C. aws:SourceIp equal to the IP address of the developer's laptop
- D. ec2:InstanceType equal to t3.micro

**Answer: A.** Comparing the resource tag with the principal tag grants access only where they match, and new resources are covered as soon as they are tagged. Region, IP and instance type conditions do not relate the person to the project.

**29.** With ABAC, developers can create resources and tag them. What prevents a developer from tagging a resource with another team's Project value to gain access? _(skill 4.2.2)_

- A. Require aws:RequestTag/Project to equal the principal's Project tag
- B. An SCP that denies all ec2:CreateTags actions in the account
- C. A KMS key policy that requires an encryption context
- D. A bucket policy that denies the s3:GetObject action to all developers in the account

**Answer: A.** Requiring aws:RequestTag to match the principal's tag on create and tag actions stops users from setting another team's value. Denying all tagging breaks ABAC. Bucket and key policies do not control EC2 tagging.

**30.** A policy should allow users to add only the tags Project and Environment to resources, and no other tag keys. Which condition key restricts this? _(skill 4.2.2)_

- A. aws:CalledVia with ForAnyValue:StringEquals
- B. aws:ResourceTag with Null set to true
- C. aws:TagKeys with ForAllValues:StringEquals
- D. aws:PrincipalTag with StringEquals

**Answer: C.** aws:TagKeys lists the tag keys in the request, and ForAllValues ensures every key is in the allowed list. PrincipalTag describes the caller. ResourceTag with Null checks for an existing tag. CalledVia relates to service chains.

**31.** A company uses IAM Identity Center with an external IdP and wants to use the department attribute for ABAC in its accounts. Which TWO steps are required? (Choose TWO) _(skill 4.2.2)_

- A. Enable attributes for access control in Identity Center and map the department attribute
- B. Write permission set policies that compare aws:PrincipalTag/department with resource tags
- C. Copy each user's department into an IAM user tag in every account
- D. Create one permission set per department with the department name in the policy
- E. Store the department in the role session name for every sign-in

**Answer: A, B.** Identity Center passes mapped attributes as session tags, and policies use aws:PrincipalTag to compare them with resource tags. One permission set per department is RBAC and does not scale like ABAC. IAM user tags and session names are not how Identity Center passes attributes.

**32.** A team lead must be able to create IAM roles for developers, but those roles must never have more permissions than a defined set. What should be used? _(skill 4.2.3)_

- A. A session policy that the team lead passes when signing in to the console
- B. A resource-based policy on every role that the team lead creates for developers
- C. An SCP that allows only iam:CreateRole in the account and denies everything else
- D. A permissions boundary that the team lead must attach to every role they create

**Answer: D.** A permissions boundary sets the maximum permissions for a role, and a condition on iam:PermissionsBoundary can require that the team lead attach it to every role. An SCP that only allows CreateRole would block everything else. Session policies limit the team lead's own session. Roles do not have resource policies that cap their permissions.

**33.** A broker service assumes a role with broad permissions for many tenants and wants each session to access only one tenant's S3 prefix. What should it pass when it assumes the role? _(skill 4.2.3)_

- A. A session policy that limits access to the tenant's prefix
- B. A new trust policy that lists the tenant's IAM users
- C. An SCP for each tenant created before every call
- D. A permissions boundary attached to the role at runtime for every tenant

**Answer: A.** A session policy passed with AssumeRole restricts that session to the intersection of the role's permissions and the session policy. Changing boundaries, trust policies or SCPs for each call is slow and affects other sessions.

**34.** A security engineer is reviewing an IAM policy for least privilege. Which TWO changes improve it? (Choose TWO) _(skill 4.2.3)_

- A. Add a second statement that allows all actions for convenience
- B. Remove all Condition elements to simplify the policy
- C. Add "Effect": "Allow" with "NotAction": "iam:*" to cover future services
- D. Replace "Action": "s3:*" with only the actions the application uses
- E. Replace "Resource": "*" with the ARNs of the specific buckets

**Answer: D, E.** Least privilege means only the needed actions on only the needed resources. Allow with NotAction grants almost everything. Allow-all statements and removing conditions widen access.

**35.** A company wants to grant a role access to KMS keys only when they are used through Amazon S3 in us-east-1. Which condition key supports this? _(skill 4.2.3)_

- A. aws:SourceVpce with the ID of a gateway endpoint
- B. kms:CallerAccount with the account of the S3 bucket owner
- C. aws:RequestTag with the key name Service
- D. kms:ViaService with the value s3.us-east-1.amazonaws.com

**Answer: D.** kms:ViaService limits use of the key to requests made by the named AWS service on the principal's behalf. A VPC endpoint condition does not identify the service. CallerAccount identifies the account, not the service. RequestTag concerns tags in the request.

**36.** An S3 bucket policy must allow only the CloudTrail service to write logs for a specific trail, and must prevent the service from being used on behalf of other accounts. Which conditions should be added? _(skill 4.2.3)_

- A. aws:SourceArn or aws:SourceAccount
- B. aws:SecureTransport equal to false
- C. aws:MultiFactorAuthPresent equal to true for every write request
- D. aws:PrincipalTag/Service equal to cloudtrail for the service principal

**Answer: A.** When a service principal writes to a resource, aws:SourceArn and aws:SourceAccount limit access to requests on behalf of the expected resource or account, preventing the confused deputy problem. Service principals do not carry principal tags or MFA. Requiring HTTP is wrong.

**37.** A policy denies all actions unless aws:SourceIp is in the corporate range. Users report that AWS services acting on their behalf, such as CloudFormation creating resources, now fail. How should the policy be fixed? _(skill 4.2.3)_

- A. Add all of the AWS public IP address ranges to the corporate IP range list in the policy
- B. Remove aws:SourceIp and allow all IP addresses everywhere
- C. Exclude requests where aws:ViaAWSService is true
- D. Replace the deny with an SCP that allows all actions

**Answer: C.** When a service calls another service on the user's behalf, the source IP is the service's, so an IP deny breaks such calls; excluding requests where aws:ViaAWSService is true fixes this. Removing the condition drops the control. AWS ranges are broad and change. An allow SCP does not override a deny.

**38.** A policy uses aws:SourceIp to allow access to a bucket only from a VPC's private IP range. Requests through the S3 gateway endpoint are denied. Why? _(skill 4.2.3)_

- A. The policy must list the public Elastic IP address that the gateway endpoint uses for its requests
- B. Endpoint requests carry no aws:SourceIp; use aws:VpcSourceIp instead
- C. Gateway endpoints do not support any bucket policy conditions at all
- D. S3 gateway endpoints work only for buckets in another Region

**Answer: B.** aws:SourceIp is not present for requests through a VPC endpoint and is meant for public addresses. Use aws:VpcSourceIp, aws:SourceVpc or aws:SourceVpce instead. Gateway endpoints support these conditions, have no Elastic IPs and serve same-Region buckets.

**39.** A company attaches a policy to every IAM user that denies all actions when aws:MultiFactorAuthPresent is false (BoolIfExists). Existing users with devices work normally, but newly created users who sign in to the console with only a password cannot register their first MFA device, because the enrollment calls are denied too. Which change lets them enroll while leaving MFA required for everything else? _(skill 4.2.3)_

- A. Change the deny's operator from BoolIfExists to Bool so console sessions signed in with a password stop matching.
- B. Add a separate Allow statement for the MFA enrollment actions and leave the deny statement as it is.
- C. Write the deny with NotAction that lists the enrollment actions, such as iam:EnableMFADevice.
- D. Move the deny into a permissions boundary on new users so the enrollment actions sit outside it.

**Answer: C.** With NotAction, the deny applies to everything except the listed self-service actions (create, enable, resync and list MFA devices, plus reading the user's own details), so a user without MFA can enroll a device while every other action still requires MFA. Why the others are wrong: "Change the deny's operator from BoolIfExists to Bool so console sessions signed in with a password stop matching.": A password-only console session carries aws:MultiFactorAuthPresent with the value false, so Bool still matches and still denies. The change would also exempt long-term access-key requests. "Move the deny into a permissions boundary on new users so the enrollment actions sit outside it.": A deny in a permissions boundary still denies; a boundary only limits the maximum permissions and cannot carve out exceptions from its own deny statement. "Add a separate Allow statement for the MFA enrollment actions and leave the deny statement as it is.": An explicit deny overrides any allow, so a separate Allow statement for the enrollment actions does not get past the existing deny. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**40.** A developer must be able to create IAM roles for Lambda functions without being able to escalate privileges. Which TWO controls should be in the developer's policy? (Choose TWO) _(skill 4.2.3)_

- A. Allow iam:CreateRole only with a condition that requires a specific permissions boundary
- B. Allow iam:* on all resources so that role creation never fails
- C. Allow iam:PassRole for all roles in the account
- D. Deny changing or deleting the permissions boundary policy itself
- E. Allow iam:AttachRolePolicy for AdministratorAccess

**Answer: A, D.** Requiring the boundary through the iam:PermissionsBoundary condition caps the roles, and denying changes to the boundary policy stops the developer from removing the cap. iam:* and unrestricted PassRole or AdministratorAccess allow escalation.

**41.** A user in a member account gets AccessDenied for ec2:RunInstances. The identity policy allows it, and the Policy Simulator in the account shows it as allowed. What is the most likely cause? _(skill 4.2.4)_

- A. The user's password has expired
- B. An SCP in the organization denies the action
- C. The Policy Simulator always evaluates SCPs correctly, so the error is random
- D. The EC2 service is disabled for all accounts by default

**Answer: B.** An SCP can deny actions even when identity policies allow them, and the error message in CloudTrail or the API often indicates an explicit deny in an SCP. EC2 is not disabled by default. An expired password blocks sign-in, not one action.

**42.** A role in a member account cannot read objects from an S3 bucket in the same account, although its identity policy and the bucket policy allow it. The organization recently added a resource control policy. What could be the cause? _(skill 4.2.4)_

- A. The RCP denies the access to the bucket
- B. RCPs grant permissions, so the role now has two allows that conflict
- C. The bucket must be shared through AWS RAM after an RCP is added
- D. RCPs apply only to the management account, so this is unrelated

**Answer: A.** RCPs set the maximum permissions for resources in member accounts, and an explicit deny in an RCP overrides allows. RCPs never grant permissions. They do not apply to the management account, which is why they can affect this member account. RAM is unrelated.

**43.** A cross-account role cannot decrypt an object encrypted with a KMS key in another account. The bucket policy allows the role. Which TWO places should be checked? (Choose TWO) _(skill 4.2.4)_

- A. The CloudFront distribution in front of the bucket
- B. The KMS key policy in the key's account
- C. The S3 Lifecycle configuration of the bucket
- D. The role's identity policy for kms:Decrypt on the key ARN
- E. The VPC route table of the role's account

**Answer: B, D.** Cross-account KMS access needs the key policy to allow the external account or role, and the role's identity policy to allow the KMS action. Lifecycle rules, route tables and CloudFront do not affect decryption permissions.

**44.** A KMS key's policy has no statement for the account root principal. An administrator's IAM policy allows kms:* on the key, but the administrator is denied. Why? _(skill 4.2.4)_

- A. IAM policies take effect for KMS keys only after a propagation delay of 24 hours
- B. Without the account statement in the key policy, IAM policies have no effect
- C. KMS keys can be used only by service principals, never by IAM roles
- D. The administrator must use the root user to manage every KMS key

**Answer: B.** Unlike most resources, a KMS key policy must allow access. The default policy's account statement enables IAM policies; without it, IAM allows have no effect (IAM denies still apply). There is no delay, and IAM principals can use keys when allowed.

**45.** IAM Access Analyzer produced a policy based on 90 days of CloudTrail activity for a role. The application later fails when it calls an S3 data operation. Why? _(skill 4.2.4)_

- A. Generated policies expire after 90 days and must be regenerated
- B. Access Analyzer adds an explicit Deny statement for every action that was not used in the 90 days
- C. Access Analyzer can generate policies only for IAM users, not roles
- D. Policy generation does not include data events

**Answer: D.** Policy generation uses CloudTrail management events and does not include data events such as S3 object operations, so those actions must be added. It does not add denies, generated policies do not expire once applied, and it supports roles.

**46.** A security engineer enforces MFA with an identity policy statement that denies all actions under the condition "Bool": { "aws:MultiFactorAuthPresent": "false" }. Console users who have not enrolled a device are blocked as intended, but a nightly job that signs requests with an IAM user's long-term access keys still calls every API without error. What is the cause, and what change closes the gap? _(skill 4.2.4)_

- A. The key is missing from access-key requests, so Bool never matches; switch the deny to BoolIfExists.
- B. The key covers console sign-in alone; test aws:MultiFactorAuthAge with NumericGreaterThan in the deny.
- C. The key is missing from access-key requests; add a Null condition on the key with the value "false".
- D. The key is present and true for access-key requests; keep Bool but compare it against "true" in the deny.

**Answer: A.** aws:MultiFactorAuthPresent is added to the request context only for temporary credentials. With the key absent, a plain Bool condition cannot match and the deny is skipped. BoolIfExists treats a missing key as a match, so the deny now also applies to access-key callers. Why the others are wrong: "The key is present and true for access-key requests; keep Bool but compare it against "true" in the deny.": Long-term access-key requests do not carry the key at all, so it is not "present and true". Comparing against "true" would deny every MFA-authenticated session instead of the access-key traffic. "The key covers console sign-in alone; test aws:MultiFactorAuthAge with NumericGreaterThan in the deny.": aws:MultiFactorAuthAge is also absent from long-term access-key requests, so a numeric condition on it does not match them either. It limits how long ago MFA happened for sessions that have MFA. "The key is missing from access-key requests; add a Null condition on the key with the value "false".": Null with "false" matches only when the key is present, so it still skips access-key requests where the key is absent. Null with "true" would target them; "false" inverts the intent. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**47.** A security engineer is documenting how AWS authorizes a request from a role in a member account when an identity policy, a same-account bucket policy, an SCP, a permissions boundary and a session policy all apply to it. Which statement about the evaluation is accurate? _(skill 4.2.4)_

- A. A permissions boundary Allow supplies the grant in evaluation when neither the identity policy nor the bucket policy names the action.
- B. An identity policy Allow is final once matched, so a Deny statement in the bucket policy cannot block the role's session request.
- C. An explicit Deny in any of the five policies ends evaluation, and an Allow in a ceiling such as the SCP grants nothing alone.
- D. A bucket policy Allow naming the role ends the evaluation early, even when the SCPs on the account's OU path do not allow it.

**Answer: C.** Both halves are true: an explicit Deny anywhere wins, and SCPs, permissions boundaries and session policies are filters that set a maximum. Only identity- and resource-based policies grant. Why the others are wrong: "A bucket policy Allow naming the role ends the evaluation early, even when the SCPs on the account's OU path do not allow it.": SCPs limit every principal in a member account, whichever policy grants the action. If no SCP on the path allows it, the request is denied despite the bucket policy. "A permissions boundary Allow supplies the grant in evaluation when neither the identity policy nor the bucket policy names the action.": A boundary sets the maximum an identity can have and never grants by itself. With no Allow in the identity or bucket policy, the request is implicitly denied. "An identity policy Allow is final once matched, so a Deny statement in the bucket policy cannot block the role's session request.": Evaluation does not stop at an identity-policy Allow. An explicit Deny in the bucket policy, or in any other applicable policy, overrides it. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**48.** A security team wants to remove permissions that roles have but never use, across the organization. Which Access Analyzer feature helps? _(skill 4.2.5)_

- A. Policy validation, which reports grammar errors in policies
- B. External access analysis, which reports resources that are shared outside the organization
- C. Custom policy checks, which compare two versions of a policy
- D. Unused access analysis

**Answer: D.** An unused access analyzer reports unused roles, access keys, passwords and permissions so they can be removed. External access analysis finds sharing outside the zone of trust. Validation checks grammar and best practices. Custom checks compare policies against rules.

**49.** A company wants to know which IAM roles inside its own organization can access a sensitive S3 bucket. Which Access Analyzer capability addresses this? _(skill 4.2.5)_

- A. Unused access analysis for all IAM users
- B. Internal access analysis for the critical resource
- C. External access analysis for the organization
- D. Policy generation from the bucket's CloudTrail logs

**Answer: B.** Internal access findings show which principals within the organization or account can access selected critical resources. External access analysis covers access from outside the zone of trust. Unused access looks at unused permissions. Policy generation creates policies from activity.

**50.** A pipeline must block IAM policy changes that would grant new access or allow public access to resources. Which TWO Access Analyzer custom policy checks fit? (Choose TWO) _(skill 4.2.5)_

- A. CheckNoNewAccess, comparing the new policy with the existing one
- B. CheckNoPublicAccess, for resource policies
- C. CheckAccountRoot, for the root user's access keys
- D. CheckEncryption, for KMS keys used by the policy
- E. CheckUnusedAccess, for roles not used in 90 days

**Answer: A, B.** CheckNoNewAccess detects whether an updated policy grants new access compared with the existing policy, and CheckNoPublicAccess detects whether a resource policy allows public access. The other check names do not exist as custom policy checks.

**51.** A security engineer wants to make sure that no policy in the account allows a sensitive action, such as kms:ScheduleKeyDeletion, before a change is deployed. Which check fits? _(skill 4.2.5)_

- A. CheckNoNewAccess against the policy from last year
- B. An S3 Storage Lens dashboard for all of the buckets in the account
- C. An unused access analyzer for the KMS key's users
- D. CheckAccessNotGranted

**Answer: D.** CheckAccessNotGranted confirms that a policy does not allow the listed actions or resources. CheckNoNewAccess compares two versions but does not target a specific action. Unused access and Storage Lens are unrelated.

**52.** An access analyzer is configured with the account as its zone of trust. A bucket is shared with another account in the same organization. Is a finding generated? _(skill 4.2.5)_

- A. Yes, but only if the bucket is encrypted with SSE-KMS
- B. Yes, because the other account is outside the zone of trust
- C. No, because Access Analyzer does not analyze S3 buckets
- D. No, because all accounts in an organization are always trusted

**Answer: B.** With the account as the zone of trust, any other account is external, so a finding is generated. To treat the organization as trusted, the analyzer must use the organization as the zone. Access Analyzer supports S3, and encryption does not decide findings.

**53.** A Cognito identity pool must let visitors browse a public catalog stored in S3 before they sign in, with very limited permissions. How should this be configured? _(skill 4.1.1)_

- A. Use the authenticated role for all visitors and remove its permissions after sign-in
- B. Enable guest access with a separate unauthenticated role that has narrow permissions
- C. Give unauthenticated users the same role as authenticated users so that their access is consistent
- D. Make the catalog bucket public and disable the identity pool to simplify the design

**Answer: B.** Identity pools support unauthenticated (guest) identities with their own narrow role. Reusing or sharing the authenticated role gives guests too much. A public bucket removes control over the data.

**54.** A company wants its developers to use the AWS CLI with short-lived credentials from IAM Identity Center instead of access keys. Which TWO steps are needed? (Choose TWO) _(skill 4.1.1)_

- A. Configure an AWS CLI profile with Identity Center sign-in settings
- B. Create IAM users with access keys for each developer as a fallback
- C. Store the Identity Center user password in the CLI config file
- D. Run the CLI sign-in command, which opens a browser to authenticate
- E. Attach the AdministratorAccess policy to all permission sets for CLI access

**Answer: A, D.** The CLI supports Identity Center profiles, and a browser-based sign-in returns temporary credentials for the assigned permission set. Fallback access keys, stored passwords and broad permissions undermine the goal.

**55.** A company wants to give its workforce access to AWS accounts and also to business SaaS applications with one sign-in. Which TWO capabilities of IAM Identity Center support this? (Choose TWO) _(skill 4.1.1)_

- A. Long-term access keys issued by the access portal
- B. Permission sets assigned to users or groups for AWS accounts
- C. Application assignments for SAML 2.0 business applications
- D. Cognito identity pools for each AWS account in the organization
- E. IAM users created automatically in every member account

**Answer: B, C.** Permission sets give access to AWS accounts, and Identity Center can also provide single sign-on to SAML applications. Identity pools are a Cognito feature for app users. Identity Center does not create IAM users or issue long-term keys.

**56.** A company wants to give external partners temporary download access to specific S3 objects for one hour, without creating AWS identities for them. What should it use? _(skill 4.1.2)_

- A. A CloudFront distribution with no restrictions in front of the bucket
- B. S3 presigned URLs created with credentials that can read the objects
- C. IAM users for each partner with access keys that expire after one hour
- D. A bucket policy that allows public read access for one hour, removed afterwards

**Answer: B.** A presigned URL grants time-limited access to a specific object using the signer's permissions, with no identity needed for the user. A temporarily public bucket exposes everything. IAM access keys do not expire automatically. An open distribution exposes the objects.

**57.** A web application uses Cognito and must let signed-in users upload files directly to S3 under their own prefix. Which TWO elements are needed? (Choose TWO) _(skill 4.1.2)_

- A. A KMS key policy that allows all principals to encrypt
- B. An IAM user per customer with access keys in the browser
- C. A bucket policy that allows public writes to the bucket
- D. An identity pool that gives the user temporary credentials for an IAM role
- E. A role policy that uses the identity ID variable to limit access to the user's prefix

**Answer: D, E.** The identity pool exchanges the user's token for temporary credentials, and the role policy can use the ${cognito-identity.amazonaws.com:sub} variable to restrict each user to their own prefix. Public writes, IAM users with keys in the browser and an open key policy are insecure.

**58.** A security engineer wants to find out why users fail to sign in to the AWS Management Console. Where can failed console sign-in attempts be found? _(skill 4.1.3)_

- A. In CloudTrail ConsoleLogin events
- B. In VPC Flow Logs for the subnet of the console sign-in endpoint
- C. In AWS Config configuration items for each IAM user
- D. In S3 server access logs of the account's bucket

**Answer: A.** CloudTrail records ConsoleLogin events, including failed attempts with an error message. The console has no VPC in the customer account. S3 access logs and Config items do not record sign-ins.

**59.** An application using a Cognito user pool receives an error when calling an API with an access token that was issued two days ago. Other requests with new tokens work. What is the most likely cause? _(skill 4.1.3)_

- A. Access tokens are valid only for a single request and then become invalid
- B. The API requires the user's password in each request header instead of tokens
- C. The user pool was deleted and recreated with the same pool ID, so the earlier token is now invalid
- D. The access token expired, so the app must use its refresh token

**Answer: D.** Access tokens have a limited lifetime, and apps use refresh tokens to get new ones. Tokens are reused until expiry, user pools are not recreated with the same ID, and passwords should never be sent in each request.

**60.** Users authenticate to AWS Managed Microsoft AD through IAM Identity Center, but some sign-ins fail intermittently. Which TWO places help troubleshoot? (Choose TWO) _(skill 4.1.3)_

- A. VPC Flow Logs of the Amazon S3 gateway endpoint
- B. AWS Artifact compliance reports
- C. Directory Service security logs forwarded to CloudWatch Logs
- D. Amazon Inspector findings for the domain controllers
- E. CloudTrail events from Identity Center and Directory Service

**Answer: C, E.** Managed AD can forward domain controller security event logs to CloudWatch Logs, and CloudTrail records sign-in and directory API events. S3 endpoint flow logs, Artifact reports and Inspector findings do not explain authentication failures.

**61.** A developer gets an error that the security token included in the request is expired. What should they do? _(skill 4.1.3)_

- A. Increase the S3 bucket's request rate limit
- B. Get new temporary credentials, such as by assuming the role again
- C. Add the developer's current public IP address to the role's trust policy as an aws:SourceIp condition
- D. Turn on MFA delete on all buckets in the account

**Answer: B.** Expired temporary credentials must be replaced by new ones from STS or the credential provider. Rate limits, IP conditions and MFA delete do not refresh credentials.

**62.** A company uses AD Connector for IAM Identity Center. Users cannot sign in after the network team changed firewall rules in the data center. What is the most likely cause? _(skill 4.1.3)_

- A. Identity Center requires users to be recreated after firewall changes
- B. AD Connector stores the passwords locally and needs a full resynchronization after any network change
- C. AD Connector can no longer reach the domain controllers
- D. The users' permission sets were deleted by the firewall change

**Answer: C.** AD Connector forwards authentication to on-premises domain controllers, so blocked ports such as DNS, Kerberos and LDAP break sign-in. Users do not need to be recreated, firewall changes do not delete permission sets, and AD Connector does not store passwords.

**63.** A company organizes IAM roles with paths such as /teams/payments/. A policy should allow iam:PassRole only for roles under that path. Which statement is correct? _(skill 4.2.1)_

- A. The path appears in role ARNs, so a wildcard ARN can match it
- B. IAM paths automatically add the roles under them to an IAM group that has the same name as the path
- C. Paths create a permissions boundary for all roles under the path
- D. IAM paths can be set only in the IAM console, never with the API

**Answer: A.** Paths appear in ARNs, so policies can use wildcards on them. Paths do not create groups or boundaries, and they are set through the API, CLI or CloudFormation, not the console.

**64.** A Lambda function in account A must be invoked by an EventBridge rule in account B. Which policy allows this? _(skill 4.2.1)_

- A. An SCP attached to account A that allows lambda:InvokeFunction for all principals in the organization
- B. A permissions boundary on the function's execution role
- C. The function's resource-based policy, scoped to account B's rule
- D. A KMS key policy for the function's environment variables

**Answer: C.** A Lambda resource-based policy grants other accounts or services permission to invoke the function, ideally scoped with aws:SourceArn or aws:SourceAccount. SCPs never grant permissions. The execution role controls what the function can do, not who calls it. The KMS key policy is unrelated.

**65.** A role must be assumable only by the EC2 service on behalf of instances. What should its trust policy contain? _(skill 4.2.1)_

- A. A Principal of Service ec2.amazonaws.com and the action sts:AssumeRole
- B. A Principal of the account root with the action iam:PassRole
- C. A Principal of "*" with the action sts:AssumeRoleWithWebIdentity
- D. No Principal element, because instance roles do not need a trust policy

**Answer: A.** An EC2 instance role's trust policy allows the ec2.amazonaws.com service principal to call sts:AssumeRole. A wildcard principal is dangerous. iam:PassRole is granted to users in identity policies, not in trust policies. Every role needs a trust policy.

**66.** Which statement correctly compares RBAC and ABAC in AWS? _(skill 4.2.2)_

- A. ABAC needs a separate role for every resource, while RBAC needs a single role for all users
- B. RBAC can be used only with SCPs, while ABAC can be used only with resource-based policies
- C. RBAC and ABAC are the same thing, and AWS uses the two names interchangeably in its documentation
- D. RBAC grants by job role; ABAC grants by matching tags and covers new tagged resources

**Answer: D.** With RBAC, policies list resources for each role, so new resources require changes; ABAC uses attributes such as tags, so a policy covers new resources that are tagged. Neither model is limited to one policy type. ABAC reduces the number of roles.

**67.** An ABAC policy compares aws:PrincipalTag/CostCenter with a resource tag. For which callers is aws:PrincipalTag/CostCenter present? _(skill 4.2.2)_

- A. All anonymous requests, which inherit the account's default tags automatically
- B. Only the root user of the account, because tags apply to accounts only
- C. Tagged IAM users and roles, and sessions with the session tag
- D. Only requests that use S3 presigned URLs, which carry the signer's tags

**Answer: C.** The key is present when the principal (a tagged user or role) or the session (session tags) has the tag. It is absent for anonymous requests. Tags apply to users and roles, not only to accounts.

**68.** A role is assumed with the session tag Team=red marked as transitive. The session then assumes another role. What happens to the tag? _(skill 4.2.2)_

- A. It is converted into a permissions boundary
- B. It is passed on to the chained session
- C. It causes the chained AssumeRole call to fail in all cases
- D. It is removed and must be passed again

**Answer: B.** Transitive session tags persist into chained sessions. Passing a key that matches an inherited transitive tag would fail, but the inheritance itself is the point. Tags do not become boundaries.

**69.** A role's identity policy allows s3:* and ec2:*. Its permissions boundary allows only s3:*. What can the role do? _(skill 4.2.3)_

- A. Nothing, because the policies disagree
- B. Only S3 actions
- C. Both S3 and EC2 actions
- D. Only EC2 actions

**Answer: B.** Effective permissions are the intersection of identity policies and the boundary, so only S3 actions remain. The boundary does not grant EC2, and the intersection is not empty.

**70.** A policy contains an Allow for s3:GetObject on a bucket and a Deny for s3:* with the condition aws:SecureTransport false. A request arrives over HTTP. What is the result? _(skill 4.2.3)_

- A. Allowed, because conditions are ignored for S3 actions
- B. Allowed, because the Allow is more specific than the Deny
- C. Denied only if the object is encrypted with SSE-KMS
- D. Denied, because the explicit Deny applies

**Answer: D.** An explicit Deny always overrides an Allow. Over HTTP, aws:SecureTransport is false, so the Deny applies. Specificity does not change the outcome, conditions apply to S3, and the encryption type is irrelevant.

**71.** A developer's request to read an S3 object is denied. The identity policy allows s3:GetObject, and the bucket is in the same account. Which tool can show which policy denies the request? _(skill 4.2.4)_

- A. AWS Trusted Advisor, which checks bucket permissions
- B. The IAM Policy Simulator
- C. Amazon Macie, which classifies the object's data and reports the access
- D. Amazon Inspector, which scans the bucket for vulnerabilities

**Answer: B.** The Policy Simulator evaluates identity policies, and can include resource policies, to show whether an action is allowed or denied and which statement caused it. Inspector, Trusted Advisor and Macie do not evaluate a specific user's request.

**72.** An access denied error message says that no identity-based policy allows the action. What does this indicate? _(skill 4.2.4)_

- A. The resource policy explicitly denies the action
- B. No identity policy allows the action (an implicit deny)
- C. An SCP in the organization explicitly denies the action for the account
- D. The session policy explicitly denies the action

**Answer: B.** This message means the action was not allowed by any identity policy (an implicit deny). Explicit denies in SCPs, resource policies or session policies are reported differently, often naming the policy type.

**73.** A developer's AssumeRole call fails with AccessDenied. The developer's identity policy allows sts:AssumeRole on the role. What else must allow the call? _(skill 4.2.4)_

- A. The role's trust policy
- B. The permissions boundary attached to the target role must allow sts:AssumeRole
- C. An S3 bucket policy must allow the developer
- D. The developer must belong to the same IAM group as the role

**Answer: A.** Assuming a role requires both the caller's permission and the role's trust policy to allow the caller. A permissions boundary on the target role limits what the role can do, not who assumes it. Bucket policies and groups are unrelated.

**74.** A security team wants to find all S3 buckets, KMS keys and IAM roles that are shared with principals outside the organization. Which tool provides this? _(skill 4.2.5)_

- A. AWS Artifact agreements for the organization
- B. IAM Access Analyzer external access analysis
- C. AWS Trusted Advisor cost optimization checks for all accounts
- D. Amazon Inspector network reachability findings

**Answer: B.** An Access Analyzer external access analyzer with the organization as the zone of trust reports resources shared with principals outside it. Trusted Advisor cost checks, Inspector reachability and Artifact do not analyze resource policies.

**75.** IAM Access Analyzer reports a finding that an S3 bucket is shared with an external account. The sharing is intended for a partner. What should the team do? _(skill 4.2.5)_

- A. Archive it, or add an archive rule for the partner
- B. Delete the bucket and create it again to remove the finding
- C. Disable the access analyzer in the account for the bucket's Region
- D. Remove all bucket policies from every bucket in the account

**Answer: A.** Archiving marks an intended finding as reviewed without deleting it, and an archive rule automatically archives future findings that match the partner. Deleting the bucket, disabling the analyzer or removing all policies are unnecessary.

**76.** Access Analyzer reports that an IAM role can be assumed by any AWS account. Which part of the role is the cause? _(skill 4.2.5)_

- A. The permissions boundary, which allows all actions on all resources
- B. The role's tags, which include a tag with the value public
- C. A trust policy with a wildcard principal
- D. The inline policy, which allows s3:* on all buckets in the account

**Answer: C.** A trust policy with a wildcard principal and no limiting conditions lets anyone assume the role. Boundaries and inline policies control what the role can do, not who can assume it. Tags do not grant access.

**77.** A company finds a role that has not been used for 200 days and has broad permissions. What is the recommended action? _(skill 4.2.5)_

- A. Remove it, or its permissions, after checking with the owner
- B. Add more permissions so that it is useful again
- C. Keep the role, because roles that have been unused for 180 days can no longer be assumed
- D. Rename the role so attackers cannot find it

**Answer: A.** Unused roles with broad permissions are risk with no benefit, so they should be removed after confirmation. Unused roles can still be assumed if the trust policy allows it. More permissions or renaming do not reduce risk.

**78.** After a security review, a company wants Access Analyzer findings for unintended public S3 access to be fixed automatically. Which design is appropriate? _(skill 4.2.5)_

- A. A CloudWatch dashboard that shows the findings to the team every morning
- B. A monthly CSV export of all findings that the security team then reviews and fixes by hand
- C. A Lambda function that deletes all buckets that have findings
- D. An EventBridge rule that starts an automation to block public access

**Answer: D.** Access Analyzer sends findings to EventBridge, which can start an automation to remove the public access. A dashboard and monthly exports are manual and slow. Deleting buckets causes data loss.


## Domain 5: Data Protection

**1.** A team created an HTTPS listener with the AWS CLI and did not specify a security policy. An audit finds that TLS 1.0 is accepted. Why? _(skill 5.1.1)_

- A. The ACM certificate attached to the listener only supports TLS 1.0 connections
- B. The CLI default policy, ELBSecurityPolicy-2016-08, allows older TLS versions
- C. TLS 1.0 is enabled because the target group uses the HTTP protocol to reach the targets
- D. ALB listeners always accept TLS 1.0 for backward compatibility, whatever the configured policy

**Answer: B.** Listeners created with the CLI, CloudFormation or CDK default to ELBSecurityPolicy-2016-08, which allows TLS 1.0, while the console uses a newer TLS 1.3 policy. The policy, not the certificate or target protocol, sets the TLS versions.

**2.** A company wants clients of its ALB to authenticate with X.509 client certificates, and wants the load balancer itself to validate the certificates against the company's CA. Which configuration should it use? _(skill 5.1.1)_

- A. Mutual TLS in verify mode with a trust store that holds the CA bundle
- B. Mutual TLS in passthrough mode, with the targets validating the certificate chain
- C. An ALB listener rule with OIDC authentication through an Amazon Cognito user pool
- D. An AWS WAF rule that checks for the presence of a client certificate header in requests

**Answer: A.** In verify mode, the ALB validates the client certificate chain against its trust store. Passthrough sends the chain to targets without checking it. WAF and OIDC authentication do not validate client certificates.

**3.** A company must ensure that all access to an S3 bucket uses TLS 1.2 or later. Which TWO bucket policy statements together meet this requirement? (Choose TWO) _(skill 5.1.1)_

- A. Allow s3:GetObject for requests whose s3:TlsVersion is greater than 1.0
- B. Allow all S3 actions when aws:SecureTransport is true for every principal
- C. Deny all S3 actions when aws:SecureTransport is false
- D. Deny all S3 actions when aws:MultiFactorAuthPresent is false
- E. Deny all S3 actions when s3:TlsVersion is less than 1.2

**Answer: C, E.** The SecureTransport deny blocks plain HTTP, where s3:TlsVersion is absent, and the TlsVersion deny blocks old TLS versions. An Allow for every principal opens the bucket. MFA is unrelated to TLS. An Allow of TLS 1.1 does not meet the requirement.

**4.** A web application needs a public TLS certificate for a CloudFront distribution and must renew it automatically. Where should the certificate be requested? _(skill 5.1.1)_

- A. In ACM in the us-east-1 Region, with DNS validation
- B. In ACM in the Region of the origin, with email validation
- C. In ACM in each Region where viewers are located, with DNS validation
- D. In AWS Private CA in any Region, as a general-purpose certificate

**Answer: A.** CloudFront uses ACM certificates from us-east-1, and DNS validation lets ACM renew automatically while the CNAME stays in place. The origin's Region is not used by CloudFront. Private CA certificates are not publicly trusted. CloudFront needs only one certificate.

**5.** A government workload requires that TLS connections to its Application Load Balancer use FIPS-validated cryptography. What should the team configure on the HTTPS listener? _(skill 5.1.1)_

- A. A Network Firewall rule that drops connections that do not use FIPS cipher suites
- B. A FIPS security policy for the listener
- C. A TLS13-1-3 policy combined with a custom list of FIPS cipher suites typed into the listener
- D. A KMS key in a CloudHSM key store attached to the listener's certificate

**Answer: B.** ALB offers FIPS security policies that use a FIPS-validated cryptographic module. ALB does not support custom cipher lists. Listener TLS does not use KMS keys in CloudHSM. Network Firewall does not make the ALB's TLS FIPS-compliant.

**6.** Auditors require that no object in an S3 bucket can be read or written over plain HTTP, regardless of what identity-based policies grant the caller. A security engineer will add one statement to the bucket policy with Principal "*", Action "s3:*", and the bucket and object ARNs as resources. Which Effect and Condition meet the requirement? _(skill 5.1.1)_

- A. "Effect": "Deny" with "Condition": {"NumericLessThan": {"s3:TlsVersion": "1.2"}}
- B. "Effect": "Allow" with "Condition": {"Bool": {"aws:SecureTransport": "true"}}
- C. "Effect": "Allow" with "Condition": {"NumericGreaterThanEquals": {"s3:TlsVersion": "1.2"}}
- D. "Effect": "Deny" with "Condition": {"Bool": {"aws:SecureTransport": "false"}}

**Answer: D.** aws:SecureTransport is false for a request sent over HTTP, so this statement denies every plaintext request. An explicit deny overrides any allow in identity or bucket policies, which meets "regardless of what identity-based policies grant". Why the others are wrong: ""Effect": "Allow" with "Condition": {"Bool": {"aws:SecureTransport": "true"}}": An Allow only adds permission. Callers whose identity policies already allow S3 actions can still use HTTP, because nothing denies them. Enforcement that overrides other policies needs an explicit Deny. ""Effect": "Allow" with "Condition": {"NumericGreaterThanEquals": {"s3:TlsVersion": "1.2"}}": An Allow only adds permission for TLS 1.2+ requests. It denies nothing, so a caller whose identity policy already allows S3 actions can still read and write over plain HTTP. ""Effect": "Deny" with "Condition": {"NumericLessThan": {"s3:TlsVersion": "1.2"}}": Plain HTTP requests carry no TLS version, so the s3:TlsVersion key is absent from the request context. A condition operator without IfExists does not match a missing key, so the deny never applies to HTTP and plaintext access stays open. This statement is a useful addition for raising the minimum version, not a replacement for the transport check. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**7.** On-premises servers connected through Direct Connect must reach S3 privately. Which endpoint type works for them? _(skill 5.1.2)_

- A. An S3 gateway endpoint in the VPC that the Direct Connect gateway attaches to
- B. A NAT gateway in the VPC with a route from the data center to it
- C. An S3 interface endpoint
- D. A DynamoDB gateway endpoint that forwards the S3 traffic to the bucket

**Answer: C.** Gateway endpoints cannot be reached from on premises, VPN or Direct Connect; interface endpoints can. A DynamoDB endpoint is for DynamoDB. A NAT gateway does not provide private S3 access from on premises.

**8.** A company wants its S3 bucket to accept requests only from its VPC endpoint, even from principals that have IAM permissions. Which bucket policy condition supports this? _(skill 5.1.2)_

- A. An Allow when aws:SourceIp is in the VPC's private CIDR range
- B. An Allow when aws:SecureTransport is true for any principal in the account
- C. A Deny when aws:SourceVpce is not the endpoint ID
- D. A Deny when aws:PrincipalOrgID is not equal to the organization ID

**Answer: C.** A Deny statement with aws:SourceVpce blocks requests that do not come through the named endpoint. aws:SourceIp is not present for endpoint requests. PrincipalOrgID limits principals, not the network path. SecureTransport does not limit the source.

**9.** A company wants instances in a VPC to use its S3 gateway endpoint only for buckets in its own organization, to reduce data exfiltration risk. Which TWO controls help? (Choose TWO) _(skill 5.1.2)_

- A. Disabling DNS resolution in the VPC
- B. An endpoint policy that allows access only to resources where aws:ResourceOrgID is the organization ID
- C. A security group on the gateway endpoint that blocks other buckets' IP addresses
- D. Bucket policies that deny access unless requests come through the approved endpoints
- E. A network ACL rule that blocks the S3 service by domain name

**Answer: B, D.** An endpoint policy limits which resources can be reached through the endpoint, and bucket policies limit access to approved network paths. Gateway endpoints do not have security groups. Network ACLs do not use domain names. Disabling DNS breaks the VPC.

**10.** A company exposes an internal API through a PrivateLink endpoint service. Only specific customer accounts may connect, and the provider must approve each new endpoint connection. What should it configure? _(skill 5.1.2)_

- A. An S3 bucket policy that lists the customer accounts allowed to call the API
- B. A security group on the provider's NLB that allows all customer VPC CIDR ranges
- C. Allowed principals on the endpoint service, with acceptance required for connections
- D. A VPC peering connection with each customer and route table entries for the API

**Answer: C.** Endpoint services control which principals can create endpoints to them, and can require the provider to accept each connection request. A security group alone cannot identify accounts. Peering exposes networks. A bucket policy does not control API access.

**11.** A SageMaker AI training job runs on several instances and must encrypt the traffic between the training containers. What should be configured? _(skill 5.1.3)_

- A. A KMS key for the output S3 bucket of the training job
- B. An ACM certificate attached to the training job's IAM execution role
- C. An S3 bucket policy that requires aws:SecureTransport for the training data
- D. EnableInterContainerTrafficEncryption set to True, with the job in a VPC

**Answer: D.** Inter-container traffic encryption encrypts traffic between training nodes and requires a VPC, with the security group allowing UDP 500 and ESP. The output key and bucket policy protect data at rest and in transit to S3. Certificates are not attached to roles.

**12.** An EMR cluster with in-transit encryption fails to start after a new certificate zip file was provided. The private key is protected with a passphrase. What is the cause? _(skill 5.1.3)_

- A. EMR requires the zip file to be stored in a bucket in a different Region
- B. EMR requires the certificate to be signed by the AWS root CA certificate
- C. EMR requires private keys that are not protected by a passphrase
- D. EMR accepts only certificates issued by ACM public certificate authorities

**Answer: C.** EMR private keys must not be passphrase-protected, or the cluster fails to start. Certificates from other sources can be used, the zip file location in another Region is not a requirement, and there is no AWS root CA requirement.

**13.** A company must use encryption keys stored in single-tenant HSMs that it controls, and it wants S3 and EBS to use them through AWS KMS. What should it use? _(skill 5.2.1)_

- A. A customer managed KMS key with imported key material stored in AWS Secrets Manager
- B. An AWS KMS custom key store backed by an AWS CloudHSM cluster
- C. An AWS managed key such as aws/s3, used by S3 and EBS with the default key policy
- D. An AWS owned key that is managed by each service on the company's behalf

**Answer: B.** A CloudHSM key store keeps key material in a CloudHSM cluster the company controls, while services use the keys through KMS. AWS managed and owned keys are not in dedicated HSMs. Imported material still lives in KMS HSMs, and Secrets Manager does not store KMS key material.

**14.** A CloudHSM key store cannot create new KMS keys. The cluster has one active HSM. What should be done? _(skill 5.2.1)_

- A. Create the keys as multi-Region keys in the CloudHSM key store
- B. Disconnect the key store and import the key material instead
- C. Add a second active HSM in a different Availability Zone
- D. Enable automatic rotation on the key store before creating keys

**Answer: C.** Creating keys in a CloudHSM key store needs at least two active HSMs in different Availability Zones. Custom key stores do not support imported material, automatic rotation or multi-Region keys.

**15.** A company wants S3 objects encrypted with keys it controls in KMS, with each use logged in CloudTrail, and wants to reduce KMS request costs for a bucket with heavy traffic. Which configuration fits? _(skill 5.2.1)_

- A. SSE-KMS with a customer managed key and S3 Bucket Keys enabled
- B. DSSE-KMS with S3 Bucket Keys enabled to reduce the number of KMS calls
- C. SSE-S3, which uses S3 managed keys and logs every key use in CloudTrail
- D. SSE-C with keys stored in a file on each application server

**Answer: A.** SSE-KMS with a customer managed key gives control and CloudTrail records, and Bucket Keys cut KMS requests by up to 99%. SSE-S3 keys are not controlled by the customer. DSSE-KMS does not support Bucket Keys. SSE-C keys are managed entirely by the client.

**16.** After enabling S3 Bucket Keys, a team finds that a KMS key policy condition that uses the object ARN as encryption context no longer works. Why? _(skill 5.2.1)_

- A. Bucket Keys require the AWS managed key aws/s3 instead of a customer managed key
- B. Bucket Keys disable encryption context for all requests to the KMS key
- C. Bucket Keys store the key material in S3, so KMS no longer receives requests
- D. With Bucket Keys, the encryption context is the bucket ARN, not the object ARN

**Answer: D.** With Bucket Keys, S3 uses the bucket ARN as the encryption context, so policies that match object ARNs must be changed. Encryption context is still used. Customer managed keys work. S3 still calls KMS, less often.

**17.** A company changes a bucket's default encryption from SSE-S3 to SSE-KMS. Which TWO statements are correct? (Choose TWO) _(skill 5.2.1)_

- A. Existing objects keep their current encryption until they are copied or rewritten
- B. The change deletes objects that were encrypted with SSE-S3
- C. All existing objects are re-encrypted automatically within 24 hours
- D. New uploads continue to use SSE-S3 until the bucket is recreated
- E. S3 Batch Operations Copy can re-encrypt existing objects with the new key

**Answer: A, E.** Default encryption applies to new objects only; Batch Operations Copy can re-encrypt existing ones. Existing objects are not changed automatically, new uploads use the new default, and nothing is deleted.

**18.** A newly created S3 bucket rejects uploads that specify SSE-C with a 403 AccessDenied error. What is the reason? _(skill 5.2.1)_

- A. SSE-C requires the bucket to have Object Lock in compliance mode
- B. SSE-C can be used only with the AWS CLI, not with SDKs or the API
- C. SSE-C works only with keys that are stored in AWS KMS custom key stores
- D. New buckets block SSE-C writes by default

**Answer: D.** Since April 2026, new general-purpose buckets block SSE-C writes by default; it can be enabled with PutBucketEncryption. SSE-C keys are provided by the client, not KMS. Object Lock and the client tool are unrelated.

**19.** A company wants to detect whether files uploaded to S3 were corrupted in transit. Which option provides an integrity check at upload time? _(skill 5.2.2)_

- A. Send a checksum, such as SHA-256 or CRC32C, with the upload so S3 verifies it
- B. Enable S3 Versioning so that every upload creates a new version
- C. Enable default encryption with SSE-S3 on the bucket
- D. Enable S3 Transfer Acceleration so that uploads use the AWS edge network

**Answer: A.** S3 supports additional checksums that the client sends with the upload; S3 calculates the checksum on receipt and rejects the upload if it does not match. Versioning keeps copies but does not verify content. Transfer Acceleration changes the path. Encryption does not check integrity.

**20.** A team must remove an object locked in governance mode before its retention date, because it was uploaded by mistake. What is required? _(skill 5.2.2)_

- A. The root user, because only root can delete objects locked in governance mode
- B. s3:BypassGovernanceRetention and the bypass header
- C. An S3 Lifecycle rule with an expiration date before the retention date
- D. Closing the account, because locked objects cannot be removed by any user

**Answer: B.** Governance mode allows users with s3:BypassGovernanceRetention to delete or change locked versions if they send the bypass header (the console sends it by default). Closing the account applies to compliance mode. Lifecycle rules cannot override a lock.

**21.** Which TWO statements about S3 Object Lock are correct? (Choose TWO) _(skill 5.2.2)_

- A. Object Lock requires S3 Versioning on the bucket
- B. Governance mode cannot be bypassed by anyone, including the root user
- C. A simple DELETE request without a version ID returns 403 for locked objects
- D. Object Lock prevents new versions of locked objects from being uploaded
- E. A legal hold has no expiration and stays until it is removed

**Answer: A, E.** Object Lock works only on versioned buckets, and legal holds stay until removed. New versions can still be created. A simple DELETE adds a delete marker and succeeds; deleting a locked version returns 403. Governance mode can be bypassed with permission.

**22.** An organization wants to be sure that only code published by its own build system can be deployed to its Lambda functions. What should it use? _(skill 5.2.2)_

- A. S3 Versioning on the bucket that stores the deployment packages
- B. Lambda code signing with an AWS Signer profile
- C. A KMS key that encrypts the deployment packages in S3
- D. An IAM policy that allows lambda:UpdateFunctionCode for all developers in the account

**Answer: B.** Lambda code signing with AWS Signer verifies that packages are signed by a trusted signing profile and unchanged. Versioning and encryption do not prove who built the code. Broad deployment permissions do not verify integrity.

**23.** Only the bucket owner should be able to change a bucket's versioning state or permanently delete object versions, and only with MFA. What should be enabled? _(skill 5.2.2)_

- A. Object Lock in governance mode on the bucket
- B. MFA Delete, set by the root user with the CLI or API
- C. S3 Block Public Access at the account level
- D. An IAM policy condition that requires MFA for all S3 actions

**Answer: B.** MFA Delete requires MFA to change versioning or permanently delete versions, and only the root user can enable it, using the CLI or API. An IAM MFA condition is not tied to these operations specifically. Object Lock and Block Public Access do different things.

**24.** A company must keep EBS snapshots of its production volumes for 35 days and delete older ones automatically. Which TWO options can do this? (Choose TWO) _(skill 5.2.3)_

- A. An EFS lifecycle policy for the volumes
- B. An S3 Lifecycle rule for the snapshot bucket
- C. An Amazon Data Lifecycle Manager policy with a retention rule
- D. An AWS Backup plan with a 35-day retention period
- E. A CloudWatch Logs retention setting of 35 days

**Answer: C, D.** DLM and AWS Backup both create EBS snapshots on a schedule and delete them after the retention period. Snapshots are not objects in a customer bucket, so S3 Lifecycle does not apply. EFS lifecycle and log retention are unrelated.

**25.** Objects under a regulatory retention period must be kept for at least five years, and storage should be reduced after that time. Which combination fits? _(skill 5.2.3)_

- A. Five-year Object Lock retention plus a five-year expiration rule
- B. A Lifecycle rule that expires objects after one year, with versioning disabled on the bucket
- C. A bucket policy that denies deletes for five years, with no Lifecycle configuration
- D. Glacier Deep Archive as the storage class, without any retention or expiration settings

**Answer: A.** Object Lock enforces the minimum retention, and a Lifecycle rule removes objects once retention has passed. Expiring after one year breaks the rule. A bucket policy can be changed and does not expire anything. A storage class alone sets no retention.

**26.** A Lifecycle rule should permanently remove old versions of objects in a versioned bucket 90 days after they become noncurrent. Which Lifecycle action is used? _(skill 5.2.3)_

- A. AbortIncompleteMultipartUpload with 90 days
- B. Expiration with 90 days for the current version
- C. NoncurrentVersionExpiration with 90 days
- D. Transition to S3 Standard-IA after 90 days

**Answer: C.** NoncurrentVersionExpiration deletes noncurrent versions after the set number of days. Expiration affects current versions. AbortIncompleteMultipartUpload cleans up uploads. A transition changes the storage class only.

**27.** A company fears that ransomware could delete its backups using stolen administrator credentials. Which AWS Backup feature makes the backups immutable, even for the root user? _(skill 5.2.4)_

- A. Cross-Region copy of all recovery points into the same account
- B. A backup plan with continuous backup turned on for every resource
- C. Backup Vault Lock in compliance mode, after the grace period ends
- D. Backup Vault Lock in governance mode, with no grace period configured

**Answer: C.** After the compliance-mode grace period (at least 72 hours), the lock cannot be changed or removed and recovery points cannot be deleted early, even by root. Governance mode can be removed with permissions. Continuous backup and same-account copies can still be deleted by an attacker.

**28.** A company wants recovery points to survive the full compromise of a production account. Which TWO measures help? (Choose TWO) _(skill 5.2.4)_

- A. Disable AWS Backup notifications to hide the backups
- B. Copy backups to a vault in a separate account in the organization
- C. Give all production administrators access to the backup account
- D. Lock that vault with Backup Vault Lock
- E. Keep backups only in the production account's default vault

**Answer: B, D.** Copies in a separate account are out of reach of credentials stolen in production, and a vault lock prevents their deletion. Keeping backups in production, sharing admin access and hiding notifications all weaken protection.

**29.** AWS Backup Vault Lock protects recovery points of EBS snapshots. Which additional control does AWS recommend? _(skill 5.2.4)_

- A. Add an S3 Object Lock legal hold on each snapshot through the S3 API
- B. Enable S3 Versioning on the backup vault so that it keeps the old snapshot versions
- C. Deny direct EC2 snapshot changes, except for AWS Backup roles
- D. Turn on MFA Delete for every EBS volume in the account

**Answer: C.** Vault Lock does not cover direct EC2 API actions on snapshots, so actions such as ec2:ModifySnapshotAttribute should be blocked for everyone except AWS Backup. Vaults are not S3 buckets, EBS volumes do not support MFA Delete and snapshots cannot take S3 legal holds.

**30.** A company wants to apply the same backup plans to all accounts in its organization and prevent member accounts from changing them. What should it use? _(skill 5.2.4)_

- A. AWS Organizations backup policies
- B. Data Lifecycle Manager default policies set in each account
- C. Amazon S3 Replication rules in the management account
- D. A CloudFormation template that each account applies itself

**Answer: A.** Backup policies in Organizations deploy backup plans centrally to member accounts. Templates applied by accounts can be changed locally. DLM policies are per account. S3 Replication does not manage backups of other services.

**31.** An application needs credentials for a third-party API that must be rotated every 30 days by calling the vendor's API. Which rotation type should be used in Secrets Manager? _(skill 5.3.1)_

- A. Rotation by a Lambda function that calls the vendor's API
- B. Managed rotation, which needs no code for any third-party secret
- C. An S3 Lifecycle rule on the bucket that holds the secret
- D. A KMS key rotation policy for the secret's encryption key

**Answer: A.** Lambda rotation is used for secrets that need custom logic, such as calling a vendor API. Managed rotation covers supported managed secrets, and managed external rotation covers supported partners. Lifecycle rules and KMS key rotation do not change secret values.

**32.** A company uses an RDS for PostgreSQL database in two Regions for disaster recovery and needs the database secret available in both Regions with the same rotation. What should it do? _(skill 5.3.1)_

- A. Create separate secrets in each Region and rotate them independently with two functions
- B. Store the secret in S3 with Cross-Region Replication and an S3 Lifecycle rule
- C. Replicate the secret to the second Region
- D. Store the password in a Lambda environment variable that is deployed in both Regions

**Answer: C.** Secrets Manager replicas keep the same name and are updated when the primary rotates. Independent secrets add work and can drift. S3 and environment variables are not designed for secrets.

**33.** A Lambda function in account B must read a secret in account A that is encrypted with the default aws/secretsmanager key. The secret's resource policy allows the role. Access fails. What must be changed? _(skill 5.3.1)_

- A. Enable cross-account access in the Lambda function's resource-based policy for account A
- B. Replicate the secret to account B with Secrets Manager replication
- C. Add the role in account B to the aws/secretsmanager key policy
- D. Use a customer managed key that allows the role in account B

**Answer: D.** AWS managed keys cannot be used cross-account because their policies cannot be changed, so the secret must use a customer managed key that allows the other account. The Lambda resource policy controls invocation. Replication is across Regions, not accounts.

**34.** A company wants secrets in Secrets Manager to be protected from accidental public sharing and to be readable only from its VPC. Which TWO controls help? (Choose TWO) _(skill 5.3.1)_

- A. Use PutResourcePolicy with the block public policy option
- B. Disable CloudTrail logging for Secrets Manager
- C. Store secrets in SSM documents shared with all accounts
- D. Use the same secret value in all environments for simplicity
- E. Add a resource policy that denies access unless aws:SourceVpce or aws:SourceVpc matches

**Answer: A, E.** Blocking public policies prevents resource policies that grant broad access, and a VPC endpoint condition limits where secrets can be read. Shared documents, reused values and disabled logging all increase risk.

**35.** A team stores an Amazon RDS for PostgreSQL database password in Parameter Store as a SecureString. A new requirement says the password must change automatically every 30 days, and the team does not want to write or maintain rotation code. Which change meets the requirement with the least operational effort? _(skill 5.3.1)_

- A. Move the password into Secrets Manager and turn on 30-day rotation using the AWS-provided RDS rotation template.
- B. Move the password into Secrets Manager and have an EventBridge rule run a custom Lambda that calls PutSecretValue on a 30-day schedule.
- C. Keep the password in Parameter Store and attach an advanced-tier parameter policy with a 30-day Expiration action.
- D. Move the password into Secrets Manager under a customer managed key and rotate that KMS key on demand on a 30-day schedule.

**Answer: A.** Secrets Manager has built-in rotation. For RDS it deploys a rotation function from an AWS-provided template that you configure rather than write, so a 30-day schedule meets the mandate without custom code. Why the others are wrong: "Keep the password in Parameter Store and attach an advanced-tier parameter policy with a 30-day Expiration action.": Parameter policies (advanced tier) can expire a parameter or send notifications before and after expiry, but they never generate a new password or apply it to the database. "Move the password into Secrets Manager and have an EventBridge rule run a custom Lambda that calls PutSecretValue on a 30-day schedule.": The secret would change on schedule, but the team must write and maintain the Lambda that generates the password, applies it to the database and stores it - exactly the code the requirement rules out. "Move the password into Secrets Manager under a customer managed key and rotate that KMS key on demand on a 30-day schedule.": Rotating the KMS key changes the key material that encrypts the secret. The stored value, and the password the database accepts, stay the same. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**36.** A company imported its own key material into a KMS key with an expiration date. The material expired. What happens? _(skill 5.3.2)_

- A. KMS automatically generates new key material and keeps the key usable
- B. Data that was encrypted earlier can still be decrypted, but all new encryption requests fail
- C. The key is unusable until the same material is imported again
- D. The KMS key and all data encrypted with it are deleted immediately

**Answer: C.** When imported material expires, KMS deletes it and the key becomes unusable; re-importing the same material restores it. KMS does not generate replacement material. The key itself is not deleted, and existing ciphertext cannot be decrypted until the material is back.

**37.** A company uses a KMS key with imported key material and must rotate the key material each year. How can it do this? _(skill 5.3.2)_

- A. Change the key's alias to point to a new key created by KMS
- B. Import new key material with on-demand rotation
- C. Enable automatic rotation with a 365-day rotation period on the KMS key
- D. Use the CloudHSM key store's automatic rotation feature

**Answer: B.** Keys with imported material do not support automatic rotation, but on-demand rotation by importing new material is supported. Changing an alias is another approach, but it is not rotation of the key itself. CloudHSM key stores do not support imported material or automatic rotation.

**38.** A company must keep its keys outside AWS, in its own HSM on premises, and wants AWS services to use them through KMS. Which option supports this? _(skill 5.3.2)_

- A. A CloudHSM key store in the company's AWS account
- B. An AWS owned key with a key policy that names the HSM
- C. Imported key material in a customer managed KMS key in the account
- D. An external key store (XKS)

**Answer: D.** XKS keys are backed by keys in an external key manager outside AWS, reached through a proxy. CloudHSM and imported material keep key material inside AWS. AWS owned keys cannot be configured.

**39.** A company is evaluating an external key store. Which TWO statements are correct? (Choose TWO) _(skill 5.3.2)_

- A. XKS keys can be multi-Region keys
- B. XKS keys can use imported key material
- C. If the external key is lost or AWS access is revoked permanently, data encrypted with it cannot be recovered
- D. XKS keys support automatic rotation every 365 days
- E. XKS keys support symmetric encryption only

**Answer: C, E.** XKS uses double encryption with the external key, so losing it makes ciphertext unrecoverable, and only symmetric keys are supported. Asymmetric, HMAC, imported material, automatic rotation and multi-Region keys are not supported.

**40.** A multi-Region KMS key uses imported key material. The company wants to use the key in a replica Region. What must it do? _(skill 5.3.2)_

- A. Convert the key to a single-Region key first
- B. Nothing, because KMS copies the imported material to replicas
- C. Import different key material into each replica key
- D. Import the same key material into the replica key

**Answer: D.** For multi-Region keys with imported material, the same material must be imported into each related key. KMS does not copy imported material, and different material would break interoperability.

**41.** Why might a company choose imported key material for a KMS key? (Choose TWO) _(skill 5.3.3)_

- A. It wants to avoid any key management duties
- B. It must generate keys with its own source of randomness for compliance
- C. It needs to be able to delete the key material immediately, without a waiting period
- D. It wants AWS to keep a backup of the key material for recovery
- E. It wants automatic yearly rotation handled by KMS

**Answer: B, C.** Imported material lets a company prove where keys came from and delete the material immediately. Automatic rotation is not supported, and the company must keep its own copy for recovery and manage the material itself.

**42.** A security team is choosing the KMS key for a new S3 bucket that holds payroll exports. They need to edit who may use the key, set a 180-day rotation period, and cut off S3's access to the data by disabling the key during an incident. They do not want to store or back up key material themselves. Which key meets these requirements? _(skill 5.3.3)_

- A. A customer managed key created with key material imported from on premises
- B. A customer managed key whose key material is generated by AWS KMS
- C. An AWS owned key, which is what SSE-S3 default encryption uses
- D. The AWS managed key aws/s3, with S3 Bucket Keys enabled on the bucket

**Answer: B.** A customer managed key has an editable key policy, supports automatic rotation with a custom period (90-2,560 days) and can be disabled to stop S3 from decrypting. KMS-generated material is stored and kept durable by AWS, so the team holds no key material. Why the others are wrong: "The AWS managed key aws/s3, with S3 Bucket Keys enabled on the bucket": You can view the aws/s3 key and its use is logged, but you cannot edit its key policy, change its yearly rotation, or disable it. Bucket Keys only reduce KMS request volume. "An AWS owned key, which is what SSE-S3 default encryption uses": AWS owned keys sit in AWS accounts. You cannot see, edit, rotate on your own schedule, or disable them, so none of the three control requirements can be met. "A customer managed key created with key material imported from on premises": Imported key material gives the policy and disable controls, but it cannot use automatic rotation with a period (it rotates on demand after you import new material), and the team must keep a durable copy of the material, which they do not want. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**43.** An application writes logs that sometimes contain credit card numbers. Only the security team should see these values; everyone else should see them masked. What should be configured? _(skill 5.3.4)_

- A. A KMS key on the log group with a key policy that excludes developers
- B. A metric filter that counts card numbers and deletes the log events that contain them
- C. A data protection policy, with logs:Unmask for the security team only
- D. A subscription filter that sends logs to an S3 bucket with Object Lock

**Answer: C.** Data protection policies mask sensitive data detected by managed identifiers, and only principals with logs:Unmask can see it. Metric filters count; they do not delete or mask. A KMS key controls access to the whole group. A subscription filter copies the data.

**44.** A company enabled a CloudWatch Logs data protection policy. Which TWO statements are correct? (Choose TWO) _(skill 5.3.4)_

- A. The policy deletes sensitive log events from the log group
- B. Masking applies at ingestion, so events ingested before the policy are not masked
- C. The policy re-masks all historical events within 24 hours
- D. Data is also masked in Logs Insights results, metric filters and subscription filters
- E. Masking works only for log groups in the Infrequent Access class

**Answer: B, D.** Masking applies to newly ingested events and to all egress points such as Logs Insights and subscription filters. It does not delete events or mask older ones, and both Standard and Infrequent Access log classes support it.

**45.** A company needs private certificates for internal services in several accounts, with short validity to reduce revocation needs. What should it use? _(skill 5.3.5)_

- A. IAM server certificates uploaded to each account
- B. ACM public certificates with DNS validation in each account
- C. AWS Private CA in short-lived mode, shared through AWS RAM
- D. Self-signed certificates that the operations team creates on each server by hand

**Answer: C.** AWS Private CA issues private certificates, short-lived mode suits brief validity, and a CA can be shared with other accounts through RAM. Public certificates are for public names. Self-signed and IAM server certificates are hard to manage at scale.

**46.** A private certificate issued directly through the AWS Private CA IssueCertificate API is close to expiring. Will ACM renew it automatically? _(skill 5.3.5)_

- A. No, because private certificates can never be renewed by any method
- B. No, such certificates are not eligible for managed renewal
- C. Yes, if the certificate was validated by email and the CNAME is still present
- D. Yes, ACM renews all private certificates automatically 60 days before they expire

**Answer: B.** Managed renewal does not cover private certificates issued directly through IssueCertificate, imported certificates or expired certificates. Private certificates requested through ACM can be renewed. Email and CNAME validation apply to public certificates.

**47.** A company uses KMS customer managed keys. Which TWO statements about key policies and grants are correct? (Choose TWO) _(skill 5.3.5)_

- A. Grants can give permissions to delete the KMS key
- B. Each KMS key can have several key policies attached at once
- C. Grants give temporary, specific permissions on a key, often used by AWS services
- D. kms:GrantIsForAWSResource limits grant creation to integrated AWS services acting on the caller's behalf
- E. A key policy is optional, because IAM policies alone always grant access to KMS keys

**Answer: C, D.** Grants give specific permissions for operations such as Decrypt, and services such as EBS use them; kms:GrantIsForAWSResource limits grants to integrated services. Each key has exactly one key policy, which is required. Grants cannot schedule key deletion.

**48.** A public website served through an Application Load Balancer used a certificate that AWS Certificate Manager (ACM) issued with DNS validation. Renewal has worked automatically for two years. After the team migrated the domain to a new hosted zone, the certificate expired and users now see trust errors. What is the root cause? _(skill 5.3.5)_

- A. The DNS validation CNAME record was not carried over to the new hosted zone, so ACM could no longer re-validate the domain and managed renewal silently failed.
- B. The ALB stopped presenting the certificate because moving the zone detached it from the listener, so the browser fell back to an expired cached copy.
- C. Moving the domain to a new hosted zone changed the certificate to email validation, which requires an approver to click a link at each renewal.
- D. ACM certificates have a hard two-year maximum lifetime and must be manually re-requested once that period elapses.

**Answer: A.** ACM managed renewal re-checks the validation CNAME on every renewal. If the record is missing after a zone migration, ACM cannot re-validate ownership and renewal fails without any manual action to alert the team. Restoring the identical CNAME lets managed renewal proceed. Why the others are wrong: "ACM certificates have a hard two-year maximum lifetime and must be manually re-requested once that period elapses.": There is no two-year cap that forces manual re-request. ACM renews public certificates automatically as long as they remain in use and can still be validated, so the coincidental two-year mark is a distractor, not the cause. "The ALB stopped presenting the certificate because moving the zone detached it from the listener, so the browser fell back to an expired cached copy.": A hosted-zone migration does not detach a certificate from an ALB listener, and browsers do not serve an expired certificate from cache. The observable expiry points squarely at a failed renewal caused by the missing validation record. "Moving the domain to a new hosted zone changed the certificate to email validation, which requires an approver to click a link at each renewal.": Changing a hosted zone does not convert a DNS-validated certificate to email validation. The validation method is fixed when the certificate is requested; the failure is the absent CNAME, not a method switch. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**49.** An Application Load Balancer must accept only TLS 1.3 connections from clients. What should the team configure? _(skill 5.1.1)_

- A. A TLS13-1-3 security policy on the HTTPS listener
- B. A custom security policy that lists only the TLS 1.3 cipher suites the team chose by hand
- C. A security group rule that blocks clients which try to negotiate TLS 1.2 or older versions
- D. The ELBSecurityPolicy-2016-08 policy, which is the default for listeners created with the CLI

**Answer: A.** Policies named TLS13-1-3-* allow only TLS 1.3. ALB does not support custom security policies. Security groups cannot see TLS versions. ELBSecurityPolicy-2016-08 allows older protocols.

**50.** EC2 instances in a private subnet with no internet access must read objects from S3 in the same Region at no extra data processing charge. What should be added? _(skill 5.1.2)_

- A. A NAT gateway in a public subnet with a route from the private subnet to it
- B. An S3 gateway VPC endpoint with a route in the subnet's route table
- C. An internet gateway attached to the VPC and a route from the private subnet
- D. An S3 interface VPC endpoint with private DNS enabled in every Availability Zone

**Answer: B.** Gateway endpoints for S3 have no charge and work through route-table entries. Interface endpoints cost extra. NAT gateways and internet gateways add charges or internet exposure.

**51.** A SaaS provider wants to offer its service to customers' VPCs privately, without VPC peering and without exposing customer networks to each other. What should it use? _(skill 5.1.2)_

- A. A VPC peering connection to every customer VPC with route tables limited by CIDR
- B. An endpoint service powered by AWS PrivateLink behind a Network Load Balancer
- C. A transit gateway shared through AWS RAM with all customer accounts
- D. A public Application Load Balancer with security groups that allow customer IP ranges

**Answer: B.** PrivateLink endpoint services let consumers create interface endpoints in their own VPCs to reach the provider's NLB, with one-way access and no network merging. Peering and shared transit gateways connect networks. A public ALB goes over the internet.

**52.** Remote employees need encrypted network access to private resources in a VPC from their laptops, authenticated against the corporate SAML IdP. Which service provides this? _(skill 5.1.2)_

- A. AWS Client VPN with federated authentication
- B. AWS Direct Connect with a hosted connection for each home office
- C. An S3 gateway endpoint with an endpoint policy for each employee
- D. AWS Site-to-Site VPN with a customer gateway on each laptop

**Answer: A.** Client VPN is a managed remote-access VPN that supports SAML federated authentication. Site-to-Site VPN connects networks. A gateway endpoint provides S3 access from inside a VPC. Direct Connect is for data centers.

**53.** An Amazon EMR cluster processes sensitive data and must encrypt data moving between nodes. Where is this configured? _(skill 5.1.3)_

- A. In the EC2 key pair that is used to SSH into the master node
- B. In the S3 bucket's default encryption settings for the input data
- C. In the IAM service role for EMR, with a kms:Encrypt permission added for all of the nodes
- D. In an EMR security configuration with in-transit encryption

**Answer: D.** EMR security configurations enable in-transit encryption and specify certificates, for example EMR-managed certificates or a PEM zip file. S3 default encryption covers data at rest. IAM permissions and key pairs do not enable TLS between nodes.

**54.** A company runs pods on Amazon EKS that exchange sensitive data. Which TWO options encrypt traffic between pods? (Choose TWO) _(skill 5.1.3)_

- A. Security groups for pods without TLS
- B. A service mesh that uses mutual TLS between services
- C. An S3 bucket policy that requires aws:SecureTransport
- D. Application-level TLS between the services
- E. A Kubernetes namespace for each service

**Answer: B, D.** A service mesh with mTLS or TLS in the applications encrypts pod-to-pod traffic. Namespaces and security groups separate and filter traffic but do not encrypt it. A bucket policy affects only S3.

**55.** Which statement about traffic between supported Nitro-based EC2 instances is correct? _(skill 5.1.3)_

- A. All EC2 traffic is encrypted automatically by Nitro, including traffic to the internet
- B. Nitro encryption works only for traffic between instances in different Regions
- C. Nitro encryption requires a certificate from ACM on each instance
- D. Supported types encrypt traffic between them automatically within a VPC

**Answer: D.** Supported Nitro instance types automatically encrypt in-transit traffic between them within a VPC or peered VPCs, with no certificates to manage. It does not cover all internet traffic and is not limited to cross-Region traffic.

**56.** A regulation requires two independent layers of server-side encryption for objects in S3. Which option meets this? _(skill 5.2.1)_

- A. SSE-KMS with Bucket Keys
- B. SSE-S3
- C. DSSE-KMS
- D. SSE-C

**Answer: C.** DSSE-KMS applies two independent layers of AES-256 encryption. SSE-S3, SSE-KMS and SSE-C apply one layer.

**57.** A company wants data encrypted before it leaves its application, so that AWS never sees the plaintext, while still using KMS for key management. What should it use? _(skill 5.2.1)_

- A. SSE-KMS with a customer managed key and a bucket policy that requires that specific key for uploads
- B. DSSE-KMS with S3 Bucket Keys turned off for the bucket
- C. Client-side envelope encryption with KMS data keys
- D. SSE-S3 with a bucket policy that denies any unencrypted upload

**Answer: C.** With client-side encryption the application encrypts data before sending it, using data keys from KMS, so the service stores only ciphertext. All server-side options decrypt and encrypt inside AWS.

**58.** A company must keep AWS from ever accessing its plaintext encryption keys and must perform cryptographic operations with keys in an HSM cluster it manages directly, using standard PKCS#11 libraries in its applications. Which service fits? _(skill 5.2.1)_

- A. AWS CloudHSM, used directly by the applications
- B. AWS Secrets Manager with the keys stored as secrets and rotated every 30 days
- C. AWS KMS with an AWS managed key such as aws/ebs for each application
- D. AWS Certificate Manager with private certificates for each application

**Answer: A.** CloudHSM provides single-tenant HSMs that applications use through standard interfaces such as PKCS#11, and the customer manages the keys and users. AWS managed keys are controlled by AWS. Secrets Manager stores secrets, not HSM-backed keys used in place. ACM issues certificates.

**59.** An auditor asks for proof that CloudTrail log files were not changed or deleted after delivery. What should be enabled and used? _(skill 5.2.2)_

- A. CloudTrail log file integrity validation
- B. An S3 Lifecycle rule that moves logs to Glacier
- C. S3 server access logging enabled on the CloudTrail log bucket
- D. CloudTrail Insights on the organization trail

**Answer: A.** Integrity validation creates signed digest files with SHA-256 hashes, and the AWS CLI validates logs against them. Access logs record requests but do not prove integrity. Insights detects unusual API activity. Lifecycle rules change storage class.

**60.** A company already uses an S3 Glacier vault with a Vault Lock policy. Which statement about the lock is correct? _(skill 5.2.2)_

- A. The Vault Lock policy can be changed at any time by the root user
- B. Once completed, the lock policy cannot be changed or deleted
- C. The lock must be completed within 30 days of starting it, or it is cancelled
- D. Vault Lock policies apply only to S3 general-purpose buckets

**Answer: B.** Once a Vault Lock is completed, its policy is immutable. The lock must be completed within 24 hours of initiating it. Vault Lock applies to Glacier vaults; the vault-based Glacier service no longer accepts new customers.

**61.** A company stores logs in S3. They must be in S3 Standard for 30 days, in S3 Glacier Flexible Retrieval until day 365 and then deleted. What should it configure? _(skill 5.2.3)_

- A. A Lambda function that runs every night and copies the older objects to S3 Glacier
- B. An S3 Intelligent-Tiering configuration with the archive tiers turned off
- C. A Lifecycle rule: transition at day 30, expiration at day 365
- D. An S3 Object Lock retention period of 365 days in governance mode

**Answer: C.** Lifecycle rules transition objects between storage classes and expire them on a schedule. Object Lock prevents deletion. Intelligent-Tiering does not delete objects. A custom function is unnecessary work.

**62.** An Amazon EFS file system contains files that are rarely used after creation. The company wants to lower cost automatically. What should it configure? _(skill 5.2.3)_

- A. A Data Lifecycle Manager policy for the EFS file system
- B. EFS lifecycle management policies
- C. A Backup Vault Lock in compliance mode for the file system's backups
- D. An S3 Lifecycle rule for the EFS file system's mount target

**Answer: B.** EFS lifecycle policies move files not accessed for set periods to IA and Archive (defaults of 30 and 90 days). S3 Lifecycle and DLM do not manage EFS storage classes. Vault Lock protects backups.

**63.** An FSx for Lustre scratch file system holds important results. The team wants daily backups. What must they know? _(skill 5.2.3)_

- A. Daily backups are enabled by default with 90 days of retention for all file systems
- B. Backups are supported only when the file system is linked to an S3 data repository
- C. Scratch file systems do not support backups, so a persistent file system is needed
- D. Backups can be created only with the AWS CLI and never with AWS Backup

**Answer: C.** FSx for Lustre backups are supported for persistent file systems not linked to an S3 repository; scratch file systems do not support them. Automatic daily backups are off by default (retention 0). AWS Backup can back up supported file systems.

**64.** A company uses DataSync to move files from an on-premises NFS server to Amazon S3. How is the data protected in transit between the DataSync agent and AWS? _(skill 5.2.4)_

- A. With IPsec tunnels that DataSync creates to the nearest Region
- B. It is not encrypted, so a VPN is required for every transfer
- C. With MACsec, which DataSync enables on the customer's router
- D. With TLS 1.3 between the agent and the service

**Answer: D.** DataSync encrypts traffic between the agent and the service with TLS 1.3. A VPN is optional. DataSync does not create IPsec tunnels or configure MACsec.

**65.** The Data Lifecycle Manager team wants to protect EBS-backed AMIs and EBS snapshots with automated policies and copy them to another account. Which statement is correct? _(skill 5.2.4)_

- A. DLM can manage snapshots that were created manually outside its policies
- B. DLM can manage instance store-backed AMIs and S3 objects in the same lifecycle policy
- C. DLM works only in the management account of an organization
- D. DLM manages EBS snapshots and EBS-backed AMIs and can copy them

**Answer: D.** DLM automates the creation, retention, copying and deletion of EBS snapshots and EBS-backed AMIs, including cross-Region and cross-account copies. It cannot manage instance store-backed AMIs or snapshots created by other means, and it works in any account.

**66.** An AWS Backup vault in compliance mode was locked months ago. A recovery point reached the end of its retention but could not be deleted and is marked EXPIRED. Who can delete it? _(skill 5.2.4)_

- A. Only AWS Support, after a support case is opened by the root user
- B. Only the management account of the organization, through an SCP change
- C. Nobody, because a compliance-mode vault prevents all deletions of recovery points forever
- D. A principal with backup:DeleteRecoveryPoint

**Answer: D.** Recovery points that have reached the end of their retention but could not be deleted are marked EXPIRED, and principals with backup:DeleteRecoveryPoint can delete them even in a locked vault. The lock protects retention, not expired points. AWS Support and SCPs are not required.

**67.** A database password in Secrets Manager is rotated, and the application briefly fails because it cached the old password. Which design reduces this problem? _(skill 5.3.1)_

- A. Rotate the password manually once a year at night
- B. Store the password in the application's configuration file and redeploy it after rotation
- C. Disable rotation so that the password never changes
- D. Read it at runtime, cache briefly and retry on auth failure

**Answer: D.** Applications should read the secret at runtime, cache it for a short time and refresh it when authentication fails. Disabling rotation and hardcoding the password reduce security.

**68.** Which statement correctly compares KMS keys with AWS-generated key material and keys with imported key material? _(skill 5.3.3)_

- A. Only keys with imported material can be used with AWS services such as S3 and EBS
- B. Keys with imported material have stronger encryption than AWS-generated keys
- C. Only keys with AWS-generated material support automatic rotation
- D. Keys with AWS-generated material can expire automatically on a set date

**Answer: C.** Automatic rotation requires AWS_KMS origin keys. Both kinds of key work with integrated services and use the same algorithms. Only imported material can be given an expiration date.

**69.** A company deleted the imported key material of a KMS key by mistake. It kept a copy of the material. What can it do? _(skill 5.3.3)_

- A. Ask AWS Support to restore the material from a KMS backup
- B. Import the same key material into the same KMS key again
- C. Nothing; the data can never be decrypted again
- D. Create a new KMS key and decrypt the old data with it

**Answer: B.** Re-importing the same material into the same key restores it. A different key cannot decrypt the data. AWS does not keep copies of imported material, which is why the customer must keep one.

**70.** A company wants to audit which log groups receive sensitive data such as email addresses, without masking it yet. What should it configure? _(skill 5.3.4)_

- A. An SNS topic with message data protection that is subscribed to each log group
- B. A data protection policy with an audit statement
- C. An S3 Lifecycle rule for the exported logs
- D. A metric filter on every log group for the string @

**Answer: B.** Data protection policies can audit findings of sensitive data and send them to a destination such as CloudWatch Logs, S3 or Firehose. A simple filter misses context. Lifecycle rules and SNS data protection do not inspect CloudWatch Logs.

**71.** A company plans a new design that needs sensitive data in SNS messages to be redacted. Which approach does AWS recommend now that SNS message data protection is closed to new customers? _(skill 5.3.4)_

- A. An SQS dead-letter queue that removes sensitive fields automatically
- B. SNS message data protection, enabled by AWS Support on request
- C. A Lambda function that redacts with Bedrock Guardrails
- D. A CloudWatch Logs data protection policy attached directly to the SNS topic

**Answer: C.** AWS recommends a Lambda function with Bedrock Guardrails for new customers. SNS message data protection is not available to new customers. CloudWatch Logs policies apply to log groups. Dead-letter queues do not redact data.

**72.** A company needs the same KMS key in two Regions so that data encrypted in one Region can be decrypted in the other without re-encryption. What should it use? _(skill 5.3.5)_

- A. Two single-Region keys that have the same alias name in both Regions
- B. A multi-Region key with a replica in the second Region
- C. One key in us-east-1 that is called from the second Region
- D. An AWS managed key that is shared across Regions

**Answer: B.** Multi-Region keys share key material and key ID, so ciphertext from one Region can be decrypted in the other. Keys with the same alias still have different material. Calling across Regions adds latency and dependency. AWS managed keys are not multi-Region.


## Domain 6: Security Foundations and Governance

**1.** Why should the management account of an organization not run workloads? _(skill 6.1.1)_

- A. The management account cannot create EC2 instances or S3 buckets
- B. The management account does not support CloudTrail logging
- C. SCPs do not apply to it, so guardrails cannot limit its users
- D. The management account is closed automatically by AWS after 90 days without any workloads

**Answer: C.** SCPs never apply to the management account, so a compromise there is not limited by organization guardrails; keeping it minimal reduces risk. It can run resources and keep logs, and it is not deleted.

**2.** A company wants to move an account from one OU to another. Which TWO effects should the security team expect? (Choose TWO) _(skill 6.1.1)_

- A. CloudTrail logs of the account are deleted
- B. The account stops inheriting the policies of the old OU and starts inheriting those of the new OU
- C. The account's IAM users are deleted and recreated in the new OU
- D. StackSets with automatic deployment may delete stack instances for the old OU and create them for the new OU
- E. The account's resources are moved to a new account ID

**Answer: B, D.** Policy inheritance follows the OU, and service-managed StackSets with automatic deployment run deletes and creates when accounts move between targeted OUs. IAM users, account IDs and logs are not changed by a move.

**3.** An SCP strategy uses deny lists. The FullAWSAccess policy is attached at the root. What is the effect of attaching a new SCP that denies ec2:DeleteFlowLogs to an OU? _(skill 6.1.1)_

- A. Everything IAM allows except deleting flow logs
- B. All actions in the OU are denied until an allow-list SCP is attached to the OU as well
- C. Accounts in the OU can now delete flow logs only
- D. The SCP grants ec2:DeleteFlowLogs to all accounts outside the OU

**Answer: A.** With FullAWSAccess in place, a deny-list SCP removes only the named actions. SCPs never grant permissions, and the deny does not block other actions.

**4.** A company runs development and production in one AWS account, separated by VPCs. An attacker used a developer's leaked access keys to read production data. The security architect must contain a future compromise of the development environment, even if a developer later grants themselves broad IAM permissions inside that environment. Which design meets this requirement? _(skill 6.1.1)_

- A. Keep one account and scope development roles to development resources with ABAC conditions on environment tags.
- B. Keep one account, split development and production into separate VPCs, and add permissions boundaries to development roles.
- C. Move to separate accounts, but have both accounts trust one shared administrator role in the development account.
- D. Move development and production into separate accounts in different OUs, with SCP guardrails on each OU.

**Answer: D.** Account boundaries hold even when IAM inside the development account is loosened: production resources stay unreachable unless the production side explicitly grants cross-account access, and OU-level SCPs cap what the development account can do. Why the others are wrong: "Keep one account, split development and production into separate VPCs, and add permissions boundaries to development roles.": Both controls live inside the shared account. A developer who can administer IAM there can remove or widen the boundary, and VPCs do not separate IAM-authorized API access to production data. "Move to separate accounts, but have both accounts trust one shared administrator role in the development account.": The separate accounts are undone by the shared trust: a compromise of the development account can assume the role that production trusts, which recreates the single blast radius. "Keep one account and scope development roles to development resources with ABAC conditions on environment tags.": Tag-based conditions are written into IAM policies in the same account, so the self-granted broad permissions the stem anticipates would bypass them. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**5.** In AWS Control Tower, which control behavior uses CloudFormation hooks to check resources before they are provisioned? _(skill 6.1.2)_

- A. Preventive controls
- B. Detective controls
- C. Proactive controls
- D. Elective controls

**Answer: C.** Proactive controls run before provisioning through CloudFormation hooks. Detective controls use AWS Config rules after resources exist. Preventive controls use SCPs or RCPs. Elective describes guidance level, not behavior.

**6.** An existing account must be enrolled in AWS Control Tower. What must exist in the account? _(skill 6.1.2)_

- A. An IAM user named ControlTowerAdmin with access keys
- B. The AWSControlTowerExecution role
- C. A CloudTrail trail named aws-controltower-BaselineCloudTrail
- D. A Config conformance pack with all Control Tower rules

**Answer: B.** Enrolling an existing account requires the AWSControlTowerExecution role, which Control Tower uses to deploy its baseline. IAM users and pre-made conformance packs are not required. Control Tower creates its own logging setup.

**7.** A company uses AWS Control Tower. Which TWO statements about controls are correct? (Choose TWO) _(skill 6.1.2)_

- A. Controls are applied to OUs, and every account in the OU is subject to them
- B. Disabling a control deletes the accounts in the OU
- C. The management account root user is subject to all preventive controls
- D. Controls can only be applied to single accounts, never to OUs
- E. Detective controls are implemented with AWS Config rules

**Answer: A, E.** Controls apply at the OU level, and detective controls rely on Config rules. The management account root and admins are exempt, though their actions are logged. Disabling a control does not delete accounts.

**8.** A company wants to make sure that S3 buckets and KMS keys in member accounts can never be accessed by principals outside its organization, even if a bucket policy allows it. Which policy type should it use? _(skill 6.1.3)_

- A. A service control policy (SCP)
- B. A tag policy with enforcement
- C. A resource control policy (RCP)
- D. An AI services opt-out policy at the root

**Answer: C.** RCPs set maximum permissions on resources in member accounts, including for external principals, so they can block access from outside the organization. SCPs limit principals in the organization, not outsiders. Tag and AI opt-out policies do not control access.

**9.** Which statement about resource control policies is correct? _(skill 6.1.3)_

- A. They grant permissions on resources that the bucket and key policies themselves cannot grant
- B. They replace the need for any bucket or key policies
- C. They apply to every AWS service without exceptions
- D. They do not affect the management account or AWS managed keys

**Answer: D.** RCPs do not apply to the management account, service-linked roles or AWS managed KMS keys, and they never grant permissions. Only supported services are covered. Resource policies are still needed to grant access.

**10.** A company wants to ensure that no EBS snapshot or AMI in any account can be made public, even by an administrator using a new API, and the setting must apply to new accounts automatically. What should it use? _(skill 6.1.3)_

- A. An EC2 declarative policy
- B. A tag policy that requires a Public=false tag on every snapshot and image
- C. A Config rule that reports public snapshots every 24 hours
- D. An SCP that denies ec2:ModifySnapshotAttribute for all principals

**Answer: A.** Declarative policies set EC2 attributes such as snapshot and image block public access in the service control plane, apply to new accounts and are not bypassed by new APIs. An SCP blocks specific actions and does not cover service-linked roles. Config only detects. Tags do not block sharing.

**11.** A company wants to use EC2 declarative policies across its organization. Which TWO settings can these policies enforce? (Choose TWO) _(skill 6.1.3)_

- A. S3 Object Lock retention for all buckets
- B. Instance metadata defaults, such as requiring IMDSv2 for new instances
- C. The maximum number of IAM users per account
- D. VPC Block Public Access
- E. The KMS key rotation period

**Answer: B, D.** EC2 declarative policies cover attributes such as IMDS defaults, VPC Block Public Access, serial console access, allowed images and block public access for AMIs and snapshots. IAM user counts, KMS rotation and S3 Object Lock are not EC2 declarative attributes.

**12.** A company wants every new EC2 instance to have a CostCenter tag with an approved value, and wants noncompliant tagging operations blocked. What should it use? _(skill 6.1.3)_

- A. An AWS Config rule that deletes untagged instances
- B. A service catalog portfolio shared with all accounts
- C. A tag policy with enforcement for EC2 instances
- D. An SCP that allows ec2:RunInstances for all principals

**Answer: C.** Tag policies define allowed keys and values, and enforcement blocks noncompliant tagging operations on the specified resource types. The Allow SCP does nothing extra. A Config rule that deletes instances is disruptive and reactive. Service Catalog does not enforce tags on all launches.

**13.** An SCP denies all actions outside us-east-1 and eu-west-1. Global services such as IAM stop working in member accounts. What is the best fix? _(skill 6.1.3)_

- A. Attach the SCP to the management account as well
- B. Remove the SCP and rely on each account's IAM policies
- C. Exclude global services from the deny with NotAction
- D. Add us-west-2 to the list of allowed Regions

**Answer: C.** Global services are served from us-east-1 endpoints or are Region-independent, so Region-restriction SCPs usually exempt them with NotAction. Removing the SCP drops the guardrail. Adding another Region does not fix global services. SCPs do not apply to the management account.

**14.** A security team needs a preventive guardrail that stops anyone in member accounts from disabling GuardDuty or deleting CloudTrail trails. What should it use? _(skill 6.1.3)_

- A. A Config rule that alerts when GuardDuty is disabled
- B. A tag policy that requires a protected tag on the detector
- C. An RCP that denies those actions on the trail bucket
- D. An SCP that denies those actions

**Answer: D.** An SCP denying guardduty:DeleteDetector, cloudtrail:StopLogging and similar actions prevents principals in member accounts from performing them. An RCP on a bucket does not cover these APIs. Tags do not block actions. Config only detects.

**15.** A company wants its security tooling account, not the management account, to manage GuardDuty for the whole organization. What should it configure? _(skill 6.1.4)_

- A. Share GuardDuty detectors with the tooling account through AWS RAM
- B. Enable GuardDuty only in the security tooling account and nowhere else
- C. Make the tooling account GuardDuty's delegated administrator
- D. Create IAM users in the management account for the security team

**Answer: C.** A delegated administrator manages the service for all member accounts without using the management account. GuardDuty detectors are not shared through RAM. IAM users in the management account increase risk. Enabling only one account leaves others unprotected.

**16.** Which TWO of these services support a delegated administrator in AWS Organizations? (Choose TWO) _(skill 6.1.4)_

- A. Amazon Macie
- B. AWS Control Tower
- C. AWS Artifact
- D. IAM Access Analyzer
- E. AWS Resource Access Manager

**Answer: A, D.** Macie and IAM Access Analyzer support delegated administrators. Control Tower and Artifact do not, and RAM supports trusted access only.

**17.** A company uses Security Hub CSPM central configuration. Which statement about AWS's current guidance is correct? _(skill 6.1.4)_

- A. Central configuration replaced declarative policies in 2026
- B. It is legacy; declarative policies are recommended and cannot coexist with it
- C. Declarative policies and central configuration can be used together if they target different OUs
- D. Central configuration is the only way to manage Security Hub across accounts

**Answer: B.** AWS now describes central configuration as legacy and recommends Security Hub declarative policies; attaching any such declarative policy disables central configuration for the whole organization, so they cannot be mixed.

**18.** With centralized root access management enabled, a member account's S3 bucket policy accidentally denies all principals. How can the bucket policy be removed? _(skill 6.1.5)_

- A. Sign in as the member account's root user with the original password
- B. Run a privileged root task centrally
- C. Delete the member account and recreate it
- D. Ask AWS Support to edit the bucket policy

**Answer: B.** Centralized root access lets the management account or a delegated administrator perform privileged tasks such as deleting a bucket policy that denies all principals, without root credentials in the member account. With centralized management, member root credentials may not exist. Support does not edit policies. Deleting the account is drastic.

**19.** A company has enabled centralized root access management. What is true for new accounts created in the organization? _(skill 6.1.5)_

- A. They require a hardware MFA device for root before use
- B. They cannot perform any privileged task
- C. They have no root user credentials by default
- D. They get a root password emailed to the security team

**Answer: C.** New member accounts created through Organizations have no root credentials by default when root access is centralized. No password is emailed, no MFA setup is needed for nonexistent credentials, and privileged tasks are run centrally.

**20.** A large enterprise runs more than 200 accounts in AWS Organizations. The security team is spending significant effort tracking a separate root user password and MFA device for every member account, and worries these credentials are an unmanaged attack surface. They still need a way to perform the rare root-only tasks. Which approach best addresses this? _(skill 6.1.5)_

- A. Attach an SCP that denies all actions to the root user in every member account, eliminating the need to manage root credentials.
- B. Configure IAM Identity Center permission sets to replace each member account's root user with a federated administrator.
- C. Store each member account's root credentials in AWS Secrets Manager and rotate them automatically on a schedule.
- D. Use centralized root access management, with short-lived privileged root sessions run centrally.

**Answer: D.** Centralized root access management deletes long-term root credentials from member accounts entirely — a credential that does not exist cannot be phished — while still allowing the handful of genuine root-only tasks via short-lived privileged sessions initiated centrally. Why the others are wrong: "Store each member account's root credentials in AWS Secrets Manager and rotate them automatically on a schedule.": Rotating and vaulting root credentials still leaves them existing and reachable; it manages the surface rather than removing it, which is exactly the pain the team wants to eliminate. "Attach an SCP that denies all actions to the root user in every member account, eliminating the need to manage root credentials.": An SCP that denies everything to root would block even the legitimate root-only tasks (like recovering from a resource policy lockout) and does not remove or centralize the credentials, which still exist and must be secured. "Configure IAM Identity Center permission sets to replace each member account's root user with a federated administrator.": Permission sets provision IAM roles for workforce access; they neither remove the root user nor perform root-only tasks, which no IAM role can do. Root and Identity Center solve different problems. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**21.** A security team must deploy the same IAM roles and Config rules to all existing and future accounts in two OUs, with the least ongoing effort. What should it use? _(skill 6.2.1)_

- A. A script that runs every night and creates the resources with the CLI
- B. A service-managed StackSet with automatic deployment to the OUs
- C. A CloudFormation stack deployed by hand in each account through the console
- D. A self-managed StackSet that targets account IDs, updated whenever an account is added

**Answer: B.** Service-managed StackSets with automatic deployment add stacks when accounts join the target OUs. Self-managed StackSets need manual updates for new accounts. Manual stacks and scripts are error-prone.

**22.** A StackSet using the default service-managed execution role fails to deploy a template that uses a macro. What should be done? _(skill 6.2.1)_

- A. Convert the macro into an AWS Config rule
- B. Deploy the template while signed in as the management account's root user
- C. Use the default role with a larger concurrency setting
- D. Use a custom execution role

**Answer: D.** The default stacksets-exec role cannot deploy nested stacks, transforms or macros, while a custom execution role can. Concurrency settings and root use do not fix this. A Config rule is not a template macro.

**23.** A pipeline must stop CloudFormation templates that create S3 buckets without encryption or with public access. Which TWO approaches can enforce this? (Choose TWO) _(skill 6.2.1)_

- A. Run CloudFormation Guard rules on the templates in the pipeline
- B. Rely on developers to review templates by hand
- C. Enable S3 Versioning on all buckets after deployment
- D. Use a CloudFormation hook that checks resources before provisioning
- E. Add a CloudWatch dashboard for bucket counts

**Answer: A, D.** Guard evaluates templates against policy rules in the pipeline, and hooks evaluate resources before CloudFormation provisions them. Versioning, dashboards and manual reviews do not enforce the rule before deployment.

**24.** A company uses Terraform for most infrastructure. The security team wants the same guardrail checks used for CloudFormation to apply. Which option supports policy checks for Terraform plans? _(skill 6.2.1)_

- A. CloudFormation Guard rules on the Terraform plan JSON
- B. AWS Config conformance packs on the Terraform modules
- C. IAM Access Analyzer policy generation for Terraform
- D. cfn-lint on the Terraform state file

**Answer: A.** CloudFormation Guard can evaluate JSON or YAML data, including Terraform plan output, against rules. cfn-lint checks CloudFormation templates. Conformance packs evaluate deployed resources. Policy generation creates IAM policies from activity.

**25.** A security team finds that the baseline security groups and IAM roles in 40 member accounts were set up by hand and no longer match. Leadership now requires that every change to this baseline is peer reviewed, attributable to an author, and revertible to the last approved version. Which approach meets these requirements? _(skill 6.2.1)_

- A. Use Firewall Manager security group policies to audit the groups and remediate groups that drift from a reference group.
- B. Deploy an AWS Config conformance pack that reports security groups and roles differing from the baseline.
- C. Keep the baseline templates in a versioned S3 bucket, and deploy each new object version with StackSets.
- D. Keep the baseline templates in a Git repository, merge changes by pull request, and deploy them with StackSets.

**Answer: D.** The repository gives peer review (pull requests), authorship and history (commits), and a known-good version to roll back to; StackSets push the same reviewed template to every account. Why the others are wrong: "Deploy an AWS Config conformance pack that reports security groups and roles differing from the baseline.": A conformance pack evaluates and reports resources after they exist. It detects differences but gives no review step before a change and no approved version to revert to. "Keep the baseline templates in a versioned S3 bucket, and deploy each new object version with StackSets.": S3 Versioning keeps earlier template versions so a revert is possible, but nothing reviews a change before it is uploaded and the object version does not record who wrote it. "Use Firewall Manager security group policies to audit the groups and remediate groups that drift from a reference group.": Firewall Manager can enforce security groups, but it does not manage IAM roles, and its policies do not provide a peer-reviewed, versioned change history for the baseline. (Adapted from the SaveMyCert SCS-C03 Study Guide, https://www.savemycert.com/, licensed CC BY 4.0.)

**26.** A company uses tags for access control. Which TWO measures stop users from removing or changing tags to gain access? (Choose TWO) _(skill 6.2.2)_

- A. Store tags only in a spreadsheet
- B. Use tag names that contain random characters
- C. Allow all users the TagResource and UntagResource actions
- D. Deny tagging actions on protected tag keys except for administrators
- E. Use aws:TagKeys and aws:RequestTag conditions on tag and untag actions

**Answer: D, E.** Restricting who can change protected tags, and conditioning tag actions on keys and values, keeps attributes trustworthy. Allowing everyone to tag, obscure names and spreadsheets do not protect the tags.

**27.** A company must apply the same AWS WAF rules to every Application Load Balancer in all accounts, including new ones, automatically. What should it use? _(skill 6.2.3)_

- A. A StackSet that creates a web ACL in one account only
- B. AWS Firewall Manager with a WAF policy
- C. Manual web ACL creation by each application team
- D. An SCP that requires WAF on load balancers

**Answer: B.** Firewall Manager applies WAF policies to in-scope resources across accounts and automatically to new resources. A single-account web ACL does not cover others. Manual work misses resources. SCPs cannot attach web ACLs.

**28.** What must be in place before AWS Firewall Manager can manage policies across an organization? _(skill 6.2.3)_

- A. AWS Control Tower with all strongly recommended controls enabled
- B. An Enterprise Support plan for every member account
- C. Organizations, an administrator account and AWS Config
- D. A Shield Advanced subscription in every account, for every Firewall Manager policy type

**Answer: C.** Firewall Manager requires Organizations, a designated administrator account and AWS Config in member accounts; RAM sharing is needed for Network Firewall and DNS Firewall policies. Control Tower, Enterprise Support and Shield Advanced for all policy types are not prerequisites.

**29.** Which TWO policy types can AWS Firewall Manager manage centrally? (Choose TWO) _(skill 6.2.3)_

- A. S3 Lifecycle policies
- B. Security group policies
- C. KMS key rotation policies
- D. Route 53 Resolver DNS Firewall policies
- E. IAM password policies

**Answer: B, D.** Firewall Manager manages WAF, Shield Advanced, security group, Network Firewall and DNS Firewall policies, among others. IAM password policies, lifecycle and key rotation are not Firewall Manager policy types.

**30.** A company enabled trusted access for RAM in the Organizations console, but sharing with the organization does not work. What is the likely cause? _(skill 6.2.4)_

- A. Sharing was not enabled from the RAM side
- B. RAM can share only with individual accounts, never with an organization
- C. The management account must be a delegated administrator for RAM first
- D. RAM requires AWS Control Tower to be enabled before it can share any resources

**Answer: A.** Enabling trusted access from the Organizations side does not create the RAM service-linked role; sharing must be enabled from RAM. RAM can share with the organization or OUs, does not support delegated administrators and does not need Control Tower.

**31.** A central team wants application teams in other accounts to launch only approved, preconfigured architectures, without giving them broad IAM permissions. Which TWO Service Catalog features help? (Choose TWO) _(skill 6.2.4)_

- A. Allowing users to edit the product templates in the shared portfolio
- B. Granting AdministratorAccess to all users of the portfolio
- C. Portfolios shared with other accounts or the organization
- D. Launch constraints that use a specified IAM role to provision products
- E. Copying templates into each account's S3 bucket for manual use

**Answer: C, D.** Shared portfolios give approved products to other accounts, and launch constraints provision with a defined role so users need fewer permissions. Admin access and editable templates defeat control. Manual copies drift.

**32.** A company wants all S3 buckets without default encryption to be fixed automatically and the security team notified. What should it configure? _(skill 6.3.1)_

- A. An Amazon Inspector scan of the buckets
- B. A Config rule with automatic remediation, plus EventBridge alerts
- C. A Trusted Advisor check that is refreshed once a week by the team
- D. A CloudTrail trail with data events for all of the buckets in the account

**Answer: B.** Config rules detect noncompliance, automatic remediation runs an Automation document to fix it, and EventBridge can notify on compliance changes. CloudTrail records calls. Inspector does not scan bucket settings. Trusted Advisor is not automatic remediation.

**33.** A company must check its accounts against PCI DSS controls and wants findings to appear centrally. Which TWO actions help? (Choose TWO) _(skill 6.3.1)_

- A. Use AWS Artifact to enable PCI controls in the accounts
- B. Enable the PCI DSS standard in Security Hub CSPM
- C. Enable Shield Advanced for PCI compliance
- D. Use Amazon Macie to run PCI controls on EC2
- E. Deploy a PCI-related Config conformance pack to the accounts

**Answer: B, E.** The Security Hub PCI DSS standard runs automated control checks, and conformance packs deploy sets of Config rules for frameworks. Artifact provides reports, not controls. Shield and Macie do not run PCI controls.

**34.** A Config rule reports an EC2 instance as noncompliant because it has a public IP. The team wants remediation to run only after manual approval. What should it configure? _(skill 6.3.1)_

- A. A manual remediation action
- B. A GuardDuty suppression rule
- C. An automatic remediation action with retries set to 0
- D. An SCP that denies ec2:RunInstances for all of the member accounts

**Answer: A.** Config supports manual remediation, which a user starts after review, and automatic remediation. Retries do not add approval. An SCP prevents launches entirely. GuardDuty suppression is unrelated.

**35.** A company needs to accept a Business Associate Addendum (BAA) with AWS for HIPAA workloads in all accounts of its organization. Where can this be done? _(skill 6.3.2)_

- A. In the AWS Support Center by email only
- B. In the IAM console for each account
- C. In AWS Audit Manager frameworks for HIPAA
- D. In AWS Artifact agreements

**Answer: D.** Artifact lets you review, accept and track agreements such as the BAA for an account or for all accounts in an organization. Audit Manager does not handle agreements. Support and IAM are not where agreements are accepted.

**36.** A company wants to review its generative AI workload with additional best-practice questions beyond the main framework. What can it do in the Well-Architected Tool? _(skill 6.3.3)_

- A. Add a Lens Catalog lens or a custom lens
- B. Delete the Well-Architected Framework lens from the workload
- C. Import Security Hub findings as lens questions
- D. Create a new pillar that replaces the Security pillar for the workload

**Answer: A.** Workloads can use extra lenses from the AWS Lens Catalog or custom lenses, alongside the Framework lens, which is applied automatically. Pillars are fixed, findings are not lens questions, and the Framework lens remains.

**37.** A company is designing its AWS Organizations structure. Security tools, logs and workloads must be separated, and different guardrails must apply to production and sandbox workloads. Which design follows AWS guidance? _(skill 6.1.1)_

- A. All workloads in the management account, with sandbox resources separated by tags and IAM conditions
- B. A Security OU for log archive and tooling accounts, and workload OUs split by environment
- C. One account per Region, with production and sandbox workloads mixed together in each account
- D. One OU for all accounts, with every guardrail written into each account's IAM policies by its own administrators

**Answer: B.** A Security OU holds the log archive and security tooling accounts, and separate production and sandbox OUs let different SCPs and controls apply. A flat structure loses OU-level policy. Workloads should not run in the management account. Region-based accounts do not separate environments.

**38.** A security team wants a central account to receive CloudTrail logs and Config data from all accounts, where only a few people have access. Which account is this in AWS guidance? _(skill 6.1.1)_

- A. The log archive account
- B. A sandbox account in the Sandbox OU
- C. The management account
- D. A production workload account

**Answer: A.** A dedicated log archive account in the Security OU stores logs centrally with tightly restricted access. The management account should stay minimal. Sandbox and workload accounts are where activity is produced, not where evidence is kept.

**39.** A company wants to set up a multi-account environment with a log archive account, an audit account, preconfigured guardrails and a way to provision new accounts. Which service provides this? _(skill 6.1.2)_

- A. AWS Systems Manager Quick Setup
- B. AWS Control Tower
- C. AWS Config conformance packs
- D. AWS Service Catalog

**Answer: B.** Control Tower sets up a landing zone with shared accounts, controls and Account Factory for new accounts. Service Catalog shares products. Conformance packs deploy rules. Quick Setup configures Systems Manager features.

**40.** A company wants to apply its own custom SCPs and CloudFormation templates to accounts every time Account Factory creates an account in Control Tower. Which solution is designed for this? _(skill 6.1.2)_

- A. Amazon Inspector delegated administration
- B. AWS Config aggregators
- C. Customizations for AWS Control Tower
- D. IAM Access Analyzer archive rules

**Answer: C.** Customizations for AWS Control Tower deploys custom templates and SCPs when accounts are created or updated. The other options do not deploy resources to new accounts.

**41.** A company does not want AWS AI services to store or use its content to improve the services, in any account or Region. What should it use? _(skill 6.1.3)_

- A. A backup policy with no rules defined for AI services
- B. A tag policy that requires a NoAI tag on every resource
- C. An SCP that denies all Amazon Bedrock API calls
- D. An AI services opt-out policy at the organization root

**Answer: D.** An AI services opt-out policy opts accounts out of content use for service improvement, recorded in every Region. Denying Bedrock calls blocks use entirely. Tag and backup policies do not control content use.

**42.** The security team wants Amazon Inspector enabled automatically for every new account that joins the organization. What should it do? _(skill 6.1.4)_

- A. Ask each new account owner to enable Inspector manually
- B. Enable Inspector only in the management account
- C. Create a Lambda function that runs daily and enables Inspector in all accounts
- D. Turn on auto-enable in the Inspector delegated administrator account

**Answer: D.** The delegated administrator can enable Inspector automatically for new member accounts. Manual steps and custom functions are slower and error-prone. The management account alone does not cover members.

**43.** Why do organizations use a delegated administrator for security services rather than the management account? _(skill 6.1.4)_

- A. Because security services cannot be enabled in the management account
- B. To keep daily security work out of the management account
- C. Because delegated administrators can bypass all SCPs
- D. Because delegated administrator accounts are free of charge, while the management account is billed

**Answer: B.** Delegation limits use of the highly privileged management account. Billing does not depend on it, services can run in the management account, and delegated administrators are member accounts that are subject to SCPs.

**44.** A standalone account still uses its root user. Which TWO practices protect the root user? (Choose TWO) _(skill 6.1.5)_

- A. Enable MFA on the root user
- B. Share the root password with all administrators
- C. Delete any root user access keys
- D. Store the root password in the application code
- E. Use the root user for daily administration

**Answer: A, C.** MFA protects the root sign-in, and removing root access keys removes long-term credentials. Daily use, sharing and storing the password in code all increase risk.

**45.** Which task still requires the root user credentials of an account? _(skill 6.1.5)_

- A. Creating an IAM role for an application
- B. Creating an S3 bucket with versioning
- C. Reopening a closed standalone account
- D. Launching an EC2 instance from an AMI

**Answer: C.** Some tasks, such as reopening a closed account or changing a standalone account's email and password, still need root credentials. Creating roles, instances and buckets can be done by IAM principals.

**46.** A company wants to group resources by cost center and environment for reporting and for ABAC. Which tagging practice helps most? _(skill 6.2.2)_

- A. Tags written only in resource names, such as prod-db-finance
- B. Standard tag keys and values enforced by tag policies
- C. Free-form tags chosen by each team, without any naming rules or allowed values
- D. One tag per account with the account owner's email address

**Answer: B.** Standard keys and values make grouping, reporting and ABAC reliable, and tag policies enforce them. Free-form tags drift. Names are not tags. One account tag does not group resources.

**47.** Developers often misspell tag keys, for example costcenter and CostCentre. What can detect and prevent this across accounts? _(skill 6.2.2)_

- A. Tag policies that define each key exactly
- B. A KMS key policy that requires the tags on every request
- C. S3 Lifecycle rules filtered by tags
- D. Resource groups created by each developer for their own resources

**Answer: A.** Tag policies define allowed tag keys with capitalization and values, and report or enforce compliance. Resource groups use existing tags. KMS key policies and lifecycle rules do not standardize tags.

**48.** Which statement about tag policies is correct? _(skill 6.2.2)_

- A. Untagged resources are not evaluated
- B. They apply to the management account only
- C. They block the creation of all untagged resources by default
- D. They automatically add any missing tags to all resources in the member accounts

**Answer: A.** Tag policies check tags they define on specified resource types; resources without the tag are not evaluated, and policies do not add tags automatically or block untagged creation by default. They apply to member accounts in the organization.

**49.** A Firewall Manager security group policy is set to audit only. What happens to noncompliant security groups? _(skill 6.2.3)_

- A. They are reported but not changed
- B. They are deleted automatically
- C. They are replaced by the policy's primary security group
- D. They are shared with the administrator account

**Answer: A.** Audit-only policies report noncompliance without remediation; automatic remediation must be enabled for Firewall Manager to change resources. Deletion, replacement and sharing do not happen in audit mode.

**50.** A central networking account wants to share subnets of a VPC with workload accounts so they can launch resources there. What should it use? _(skill 6.2.4)_

- A. AWS Resource Access Manager
- B. Amazon S3 Access Points for the VPC
- C. AWS Directory Service
- D. AWS Service Catalog portfolio sharing

**Answer: A.** RAM shares resources such as subnets, transit gateways and Resolver rules with other accounts or the organization. Service Catalog shares products. Access points and Directory Service are unrelated.

**51.** A shared Service Catalog portfolio is imported by another account. The central team updates a product. What happens? _(skill 6.2.4)_

- A. The importing account sees the update
- B. The importing account must import the portfolio again to see the new version
- C. Updates are never propagated to shared portfolios
- D. The importing account can edit the product in the shared portfolio

**Answer: A.** Shared portfolios are references that stay in sync with the original, and recipients cannot change products or constraints in them. No re-import is needed.

**52.** A security team wants one view of Config compliance across all accounts and Regions. What should it set up? _(skill 6.3.1)_

- A. A Security Lake subscriber for the AWS Config data
- B. A Config rule in each account with an SNS topic
- C. A CloudWatch dashboard in every Region
- D. A Config aggregator

**Answer: D.** A Config aggregator collects configuration and compliance data from multiple accounts and Regions into one view. Per-account notifications are not a combined view. Security Lake and Region dashboards do not aggregate Config compliance.

**53.** An auditor needs AWS's SOC 2 report and ISO 27001 certificate for the company's compliance file. Where can they be downloaded? _(skill 6.3.2)_

- A. AWS Audit Manager
- B. AWS Security Hub CSPM
- C. AWS Config
- D. AWS Artifact

**Answer: D.** AWS Artifact provides on-demand access to AWS compliance reports and certifications, and to agreements. Audit Manager collects evidence from the customer's own environment. Config and Security Hub evaluate customer resources.

**54.** An architect wants to review a workload against AWS security best practices and record improvement plans for it. Which service supports this? _(skill 6.3.3)_

- A. AWS Artifact with the SOC 2 Type II report
- B. AWS Trusted Advisor cost checks
- C. Amazon Detective investigations for the workload
- D. The AWS Well-Architected Tool

**Answer: D.** The Well-Architected Tool reviews workloads against the framework, including the Security pillar, and tracks improvement plans. Artifact provides AWS reports. Trusted Advisor cost checks and Detective do not review architecture.
