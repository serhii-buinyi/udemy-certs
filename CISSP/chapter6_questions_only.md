# Chapter 6: Security Assessment and Testing (Domain 6) — Questions

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition".

---

## Q1
During a port scan, Susan discovers a system running services on TCP and UDP 137-139 and TCP 445, as well as TCP 1433. What type of system is she likely to find if she connects to the machine?

A. A Linux email server
B. A Windows SQL server
C. A Linux file server
D. A Windows workstation

---

## Q2
Which of the following is a method used to design new software tests and to ensure the quality of tests?

A. Code auditing
B. Static code analysis
C. Regression testing
D. Mutation testing

---

## Q3
During a port scan, Lauren found TCP port 443 open on a system. Which tool is best suited to scanning the service that is most likely running on that port?

A. zzuf
B. Nikto
C. Metasploit
D. sqlmap

---

## Q4
What message logging standard is commonly used by network devices, Linux and Unix systems, and many other enterprise devices?

A. Syslog
B. Netlog
C. Eventlog
D. Remote Log Protocol (RLP)

---

## Q5
Alex wants to use an automated tool to fill web application forms to test for format string vulnerabilities. What type of tool should he use?

A. A black box
B. A brute-force tool
C. A fuzzer
D. A static analysis tool

---

## Q6
Susan needs to scan a system for vulnerabilities, and she wants to use an open-source tool to test the system remotely. Which of the following tools will meet her requirements and allow vulnerability scanning?

A. Nmap
B. OpenVAS
C. MBSA
D. Nessus

---

## Q7
NIST Special Publication 800-53A describes four major types of assessment objects that can be used to identify items being assessed. If the assessment covers IPS devices, which type of assessment objects is being assessed?

A. A specification
B. A mechanism
C. An activity
D. An individual

---

## Q8
Jim has been contracted to perform a penetration test of a bank's primary branch. In order to make the test as real as possible, he has not been given any information about the bank other than its name and address. What type of penetration test has Jim agreed to perform?

A. A crystal box penetration test
B. A gray box penetration test
C. A black box penetration test
D. A white box penetration test

---

## Q9
Alex is using nmap to perform port scanning of a system, and he receives three different port status messages in the results. Match each of the numbered status messages with the appropriate lettered description. You should use each item exactly once.

Status message:
1. Open
2. Closed
3. Filtered

Description:
A. The port is accessible on the remote system, but no application is accepting connections on that port.
B. The port is not accessible on the remote system.
C. The port is accessible on the remote system, and an application is accepting connections on that port.

---

## Q10
In a response to a Request for Proposal, Susan receives an SSAE 18 SOC 1 report. If she wants a report that includes operating effectiveness detail, what should Susan ask for as follow-up and why?

A. A SOC 2 Type II report, because Type I does not cover operating effectiveness
B. A SOC 1 Type I report, because SOC 2 does not cover operating effectiveness
C. A SOC 2 Type I report, because SOC 2 Type II does not cover operating effectiveness
D. A SOC 3 report, because SOC 1 and SOC 2 reports are outdated

---

## Q11
During a wireless network penetration test, Susan runs aircrack-ng against the network using a password file. What might cause her to fail in her password-cracking efforts?

A. Use of WPA2 encryption
B. Running WPA2 in Enterprise mode
C. Use of WEP encryption
D. Running WPA2 in PSK mode

---

## Q12
A zero-day vulnerability is announced for the popular Apache web server in the middle of a workday. In Jacob's role as an information security analyst, he needs to quickly scan his network to determine what servers are vulnerable to the issue. What is Jacob's best route to quickly identify vulnerable systems?

A. Immediately run Nessus against all of the servers to identify which systems are vulnerable.
B. Review the CVE database to find the vulnerability information and patch information.
C. Create a custom IDS or IPS signature.
D. Identify affected versions and check systems for that version number using an automated scanner.

---

## Q13
What type of testing is used to ensure that separately developed software modules properly exchange data?

A. Fuzzing
B. Dynamic testing
C. Interface testing
D. API checksums

---

## Q14
Which of the following is not a potential problem with active wireless scanning?

A. Accidently scanning apparent rogue devices that actually belong to guests
B. Causing alarms on the organization's wireless IPS
C. Scanning devices that belong to nearby organizations
D. Misidentifying rogue devices

---

## Q15
Ben uses a fuzzing tool that tests an application by developing data models and creating fuzzed data based on information about how the application uses data. What type of fuzzing is Ben doing?

A. Mutation
B. Parametric
C. Generational
D. Derivative

---

## Q16
Saria wants to log and review traffic information between parts of her network. What type of network logging should she enable on her routers to allow her to perform this analysis?

A. Audit logging
B. Flow logging
C. Trace logging
D. Route logging

---

## Q17
Jim has been contracted to conduct a gray box penetration test, and his clients have provided him with the following information about their networks so that he can scan them:

Data center: 10.10.10.0/24
Sales: 10.10.11.0/24
Billing: 10.10.12.0/24
Wireless: 192.168.0.0/16

What problem will Jim encounter if he is contracted to conduct a scan from offsite?

A. The IP ranges are too large to scan efficiently.
B. The IP addresses provided cannot be scanned.
C. The IP ranges overlap and will cause scanning issues.
D. The IP addresses provided are RFC 1918 addresses.

---

## Q18
Karen's organization has been performing system backups for years but has not used the backups frequently. During a recent system outage, when administrators tried to restore from backups, they found that the backups had errors and could not be restored. Which of the following options should Karen avoid when selecting ways to ensure that her organization's backups will work next time?

A. Log review
B. MTD verification
C. Hashing
D. Periodic testing

---

**Scenario for Q19-21:** The company that Jennifer works for has implemented a central logging infrastructure. The accompanying diagram shows a Corporate Network containing wireless Access Points and Windows Desktop Systems, both of which send traffic through a Data Center Firewall into a Data Center. Inside the data center, a Linux Web Server and a Linux Database Server, along with the firewall itself, all feed log data into a central SIEM Appliance.

---

## Q19
(Jennifer's central logging scenario) Jennifer needs to ensure that all Windows systems provide identical logging information to the SIEM. How can she best ensure that all Windows desktops have the same log settings?

A. Perform periodic configuration audits.
B. Use Group Policy.
C. Use Local Policy.
D. Deploy a Windows syslog client.

---

## Q20
(Jennifer's central logging scenario) During normal operations, Jennifer's team uses the SIEM appliance to monitor for exceptions received via syslog. What system shown does not natively have support for syslog events?

A. Enterprise wireless access points
B. Windows desktop systems
C. Linux web servers
D. Enterprise firewall devices

---

## Q21
(Jennifer's central logging scenario) What technology should an organization use for each of the devices shown in the diagram to ensure that logs can be time sequenced across the entire infrastructure?

A. Syslog
B. NTP
C. Logsync
D. SNAP

---

## Q22
During a penetration test, Danielle needs to identify systems, but she hasn't gained sufficient access on the system she is using to generate raw packets. What type of scan should she run to verify the most open services?

A. A TCP connect scan
B. A TCP SYN scan
C. A UDP scan
D. An ICMP scan

---

## Q23
During a port scan using nmap, Joseph discovers that a system shows two ports open that cause him immediate worry: port 21 open and port 23 open. What services are likely running on those ports?

A. SSH and FTP
B. FTP and Telnet
C. SMTP and Telnet
D. POP3 and SMTP

---

## Q24
Saria's team is working to persuade their management that their network has extensive vulnerabilities that attackers could exploit. If she wants to conduct a realistic attack as part of a penetration test, what type of penetration test should she conduct?

A. Crystal box
B. Gray box
C. White box
D. Black box

---

## Q25
What method is commonly used to assess how well software testing covered the potential uses of an application?

A. A test coverage analysis
B. A source code review
C. A fuzz analysis
D. A code review report

---

## Q26
Testing that is focused on functions that a system should not allow are an example of what type of testing?

A. Use case testing
B. Manual testing
C. Misuse case testing
D. Dynamic testing

---

## Q27
What type of monitoring uses simulated traffic to a website to monitor performance?

A. Log analysis
B. Synthetic monitoring
C. Passive monitoring
D. Simulated transaction analysis

---

## Q28
Which of the following vulnerabilities is unlikely to be found by a web vulnerability scanner?

A. Path disclosure
B. Local file inclusion
C. Race condition
D. Buffer overflow

---

## Q29
Jim uses a tool that scans a system for available services and then connects to them to collect banner information to determine what version of the service is running. It then provides a report detailing what it gathers, basing results on service fingerprinting, banner information, and similar details it gathers combined with CVE information. What type of tool is Jim using?

A. A port scanner
B. A service validator
C. A vulnerability scanner
D. A patch management tool

---

## Q30
Emily builds a script that sends data to a web application that she is testing. Each time the script runs, it sends a series of transactions with data that fits the expected requirements of the web application to verify that it responds to typical customer behavior. What type of transactions is she using, and what type of test is this?

A. Synthetic, passive monitoring
B. Synthetic, use case testing
C. Actual, dynamic monitoring
D. Actual, fuzzing

---

## Q31
What passive monitoring technique records all user interaction with an application or website to ensure quality and performance?

A. Client/server testing
B. Real user monitoring
C. Synthetic user monitoring
D. Passive user recording

---

## Q32
Earlier this year, the information security team at Jim's employer identified a vulnerability in the web server that Jim is responsible for maintaining. He immediately applied the patch and is sure that it installed properly, but the vulnerability scanner has continued to incorrectly flag the system as vulnerable due to the version number it is finding even though Jim is sure the patch is installed. Which of the following options is Jim's best choice to deal with the issue?

A. Uninstall and reinstall the patch.
B. Ask the information security team to flag the system as patched and not vulnerable.
C. Update the version information in the web server's configuration.
D. Review the vulnerability report and use alternate remediation options.

---

## Q33
Angela wants to test a web browser's handling of unexpected data using an automated tool. What tool should she choose?

A. Nmap
B. zzuf
C. Nessus
D. Nikto

---

## Q34
STRIDE, which stands for Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege, is useful in what part of application threat modeling?

A. Vulnerability assessment
B. Misuse case testing
C. Threat categorization
D. Penetration test planning

---

## Q35
Why should passive scanning be conducted in addition to implementing wireless security technologies like wireless intrusion detection systems?

A. It can help identify rogue devices.
B. It can test the security of the wireless network via scripted attacks.
C. Their short dwell time on each wireless channel can allow them to capture more packets.
D. They can help test wireless IDS or IPS systems.

---

## Q36
During a penetration test, Lauren is asked to test the organization's Bluetooth security. Which of the following is not a concern she should explain to her employers?

A. Bluetooth scanning can be time-consuming.
B. Many devices that may be scanned are likely to be personal devices.
C. Bluetooth passive scans may require multiple visits at different times to identify all targets.
D. Bluetooth active scans can't evaluate the security mode of Bluetooth devices.

---

## Q37
What term describes software testing that is intended to uncover new bugs introduced by patches or configuration changes?

A. Nonregression testing
B. Evolution testing
C. Smoke testing
D. Regression testing

---

## Q38
Which of the tools cannot identify a target's operating system for a penetration tester?

A. Nmap
B. Nessus
C. Nikto
D. sqlmap

---

## Q39
Susan needs to predict high-risk areas for her organization and wants to use metrics to assess risk trends as they occur. What should she do to handle this?

A. Perform yearly risk assessments.
B. Hire a penetration testing company to regularly test organizational security.
C. Identify and track key risk indicators.
D. Monitor logs and events using a SIEM device.

---

## Q40
What major difference separates synthetic and passive monitoring?

A. Synthetic monitoring only works after problems have occurred.
B. Passive monitoring cannot detect functionality issues.
C. Passive monitoring only works after problems have occurred.
D. Synthetic monitoring cannot detect functionality issues.

---

**Scenario for Q41-43:** Chris uses the standard penetration testing methodology shown here. The diagram is a cycle of five phases arranged clockwise around a circle: Planning, then Information Gathering and Discovery, then Vulnerability Scanning, then Exploitation, then Reporting, which loops back to Planning.

---

## Q41
(Chris's penetration testing methodology scenario) What task is the most important during Phase 1, Planning?

A. Building a test lab
B. Getting authorization
C. Gathering appropriate tools
D. Determining if the test is white, black, or gray box

---

## Q42
(Chris's penetration testing methodology scenario) Which of the following tools is most likely to be used during discovery?

A. Nessus
B. john
C. Nmap
D. Nikto

---

## Q43
(Chris's penetration testing methodology scenario) Which of these concerns is the most important to address during planning to ensure that the reporting phase does not cause problems?

A. Which CVE format to use
B. How the vulnerability data will be stored and sent
C. Which targets are off-limits
D. How long the report should be

---

## Q44
What four types of coverage criteria are commonly used when validating the work of a code testing suite?

A. Input, statement, branch, and condition coverage
B. Function, statement, branch, and condition coverage
C. API, branch, bounds, and condition coverage
D. Bounds, branch, loop, and condition coverage

---

## Q45
As part of his role as a security manager, Jacob provides his organization's management team with a line chart titled "Time to Remediate in Days vs. Number of Vulnerabilities," which plots the number of vulnerabilities against the days taken to remediate them and shows the remediation time trending downward over the tracked period. What type of measurement is he providing for them?

A. A coverage rate measure
B. A key performance indicator
C. A time to live metric
D. A business criticality indicator

---

## Q46
What does using unique user IDs for all users provide when reviewing logs?

A. Confidentiality
B. Integrity
C. Availability
D. Accountability

---

## Q47
Which of the following is not an interface that is typically tested during the software testing process?

A. APIs
B. Network interfaces
C. UIs
D. Physical interfaces

---

## Q48
Alan's organization uses the Security Content Automation Protocol (SCAP) to standardize its vulnerability management program. Which component of SCAP can Alan use to reconcile the identity of vulnerabilities generated by different security assessment tools?

A. OVAL
B. XCCDF
C. CVE
D. SCE

---

## Q49
Misconfiguration, logical and functional flaws, and poor programming practices are all causes of what common security issue?

A. Fuzzing
B. Security vulnerabilities
C. Buffer overflows
D. Race conditions

---

## Q50
Which of the following strategies is not a reasonable approach for remediating a vulnerability identified by a vulnerability scanner?

A. Install a patch.
B. Use a workaround fix.
C. Update the banner or version number.
D. Use an application layer firewall or IPS to prevent attacks against the identified vulnerability.

---

## Q51
During a penetration test Saria calls her target's help desk claiming to be the senior assistant to an officer of the company. She requests that the help desk reset the officer's password because of an issue with his laptop while traveling and persuades them to do so. What type of attack has she successfully completed?

A. Zero knowledge
B. Help desk spoofing
C. Social engineering
D. Black box

---

## Q52
In a Windows Log Properties dialog for the Application log, logging is enabled with a maximum log size of 20480 KB, and the option selected for when the maximum event log size is reached is "Archive the log when full, do not overwrite events" (rather than "Overwrite events as needed" or "Do not overwrite events"). What issue may occur due to these log handling settings?

A. Log data may be lost when the log is archived.
B. Log data may be overwritten.
C. Log data may not include needed information.
D. Log data may fill the system disk.

---

## Q53
Which of the following is not a hazard associated with penetration testing?

A. Application crashes
B. Denial of service
C. Exploitation of vulnerabilities
D. Data corruption

---

## Q54
Which NIST special publication covers the assessment of security and privacy controls?

A. 800-12
B. 800-53A
C. 800-34
D. 800-86

---

## Q55
Match each of the numbered scanning types with the appropriate lettered description shown. You should use each item exactly once.

Scanning types:
1. TCP Connect
2. TCP ACK
3. TCP SYN
4. Xmas

Scanning descriptions:
A. Sends a request to open a new connection
B. Completes a three-way handshake
C. Sends a packet disguised as part of an active control
D. Sends a packet with the FIN, PSH, and URG flags set

---

**Scenario for Q56-57:** Kara used nmap to perform a scan of a system under her control and received the results shown here. The scan report for the host 192.168.107.9 shows the host is up, 997 ports are filtered, and three ports are open: 22/tcp open ssh, 80/tcp open http, and 443/tcp open https.

---

## Q56
(Kara's nmap scan scenario) If Kara's primary concern is preventing eavesdropping attacks, which port should she block?

A. 22
B. 80
C. 443
D. 1433

---

## Q57
(Kara's nmap scan scenario) If Kara's primary concern is preventing administrative connections to the server, which port should she block?

A. 22
B. 80
C. 443
D. 1433

---

## Q58
During a third-party audit, Jim's company receives a finding that states, "The administrator should review backup success and failure logs on a daily basis, and take action in a timely manner to resolve reported exceptions." What is the biggest issue that is likely to result if Jim's IT staff need to restore from a backup?

A. They will not know if the backups succeeded or failed.
B. The backups may not be properly logged.
C. The backups may not be usable.
D. The backup logs may not be properly reviewed.

---

## Q59
Jim is helping his organization decide on audit standards for use throughout their international organization. Which of the following is not an IT standard that Jim's organization is likely to use as part of its audits?

A. COBIT
B. SSAE-18
C. ITIL
D. ISO 27002

---

## Q60
Which of the following best describes a typical process for building and implementing an Information Security Continuous Monitoring program as described by NIST Special Publication 800-137?

A. Define, establish, implement, analyze and report, respond, review, and update
B. Design, build, operate, analyze, respond, review, revise
C. Prepare, detect and analyze, contain, respond, recover, report
D. Define, design, build, monitor, analyze, react, revise

---

## Q61
Lauren's team conducts regression testing on each patch that they release. What key performance measure should they maintain to measure the effectiveness of their testing?

A. Time to remediate vulnerabilities
B. A measure of the rate of defect recurrence
C. A weighted risk trend
D. A measure of the specific coverage of their testing

---

## Q62
Which of the following types of code review is not typically performed by a human?

A. Software inspections
B. Code review
C. Static program analysis
D. Software walkthroughs

---

**Scenario for Q63-65:** Susan is the lead of a Quality Assurance team at her company. The team has been tasked with the testing for a major release of their company's core software product.

---

## Q63
(Susan's QA team scenario) Susan's team of software testers are required to test every code path, including those that will only be used when an error condition occurs. What type of testing environment does her team need to ensure complete code coverage?

A. White box
B. Gray box
C. Black box
D. Dynamic

---

## Q64
(Susan's QA team scenario) As part of the continued testing of their new application, Susan's quality assurance team has designed a set of test cases for a series of black box tests. These functional tests are then run, and a report is prepared explaining what has occurred. What type of report is typically generated during this testing to indicate test metrics?

A. A test coverage report
B. A penetration test report
C. A code coverage report
D. A line coverage report

---

## Q65
(Susan's QA team scenario) As part of their code coverage testing, Susan's team runs the analysis in a nonproduction environment using logging and tracing tools. Which of the following types of code issues is most likely to be missed during testing due to this change in the operating environment?

A. Improper bounds checking
B. Input validation
C. A race condition
D. Pointer manipulation

---

## Q66
Robin recently conducted a vulnerability scan and found a critical vulnerability on a server that handles sensitive information. What should Robin do next?

A. Patching
B. Reporting
C. Remediation
D. Validation

---

## Q67
Kathleen is reviewing the code for an application. She first plans the review, conducts an overview session with the reviewers and assigns roles, and then works with the reviewers to review materials and prepare for their roles. Next, she intends to review the code, rework it, and ensure that all defects found have been corrected. What type of review is Kathleen conducting?

A. A dynamic test
B. Fagan inspection
C. Fuzzing
D. A Roth-Parker review

---

## Q68
Danielle wants to compare vulnerabilities she has discovered in her data center based on how exploitable they are, if exploit code exists, and how hard they are to remediate. What scoring system should she use to compare vulnerability metrics like these?

A. CSV
B. NVD
C. VSS
D. CVSS

---

## Q69
During a port scan of his network, Alex finds that a number of hosts respond on TCP ports 80, 443, 515, and 9100 in offices throughout his organization. What type of devices is Alex likely discovering?

A. Web servers
B. File servers
C. Wireless access points
D. Printers

---

## Q70
Nikto, Burp Suite, and Wapiti are all examples of what type of tool?

A. Web application vulnerability scanners
B. Code review tools
C. Vulnerability scanners
D. Port scanners

---

## Q71
Place the following elements of a Fagan inspection code review in the correct order.

A. Follow-up
B. Inspection
C. Overview
D. Planning
E. Preparation
F. Rework

---

## Q72
Jim is working with a penetration testing contractor who proposes using Metasploit as part of her penetration testing effort. What should Jim expect to occur when Metasploit is used?

A. Systems will be scanned for vulnerabilities.
B. Systems will have known vulnerabilities exploited.
C. Services will be probed for buffer overflow and other unknown flaws.
D. Systems will be tested for zero-day exploits.

---

## Q73
Susan needs to ensure that the interactions between the components of her e-commerce application are all handled properly. She intends to verify communications, error handling, and session management capabilities throughout her infrastructure. What type of testing is she planning to conduct?

A. Misuse case testing
B. Fuzzing
C. Regression testing
D. Interface testing

---

## Q74
Jim is designing his organization's log management systems and knows that he needs to carefully plan to handle the organization's log data. Which of the following is not a factor that Jim should be concerned with?

A. The volume of log data
B. A lack of sufficient log sources
C. Data storage security requirements
D. Network bandwidth

---

## Q75
Ken is having difficulty correlating information from different security teams in his organization. Specifically, he would like to find a way to describe operating systems in a consistent fashion. What SCAP component can assist him?

A. CVE
B. CPE
C. CWE
D. OVAL

---

## Q76
When a Windows system is rebooted, what type of log is generated?

A. Error
B. Warning
C. Information
D. Failure audit

---

## Q77
During a review of access logs, Alex notices that Danielle logged into her workstation in New York at 8 a.m. daily but that she was recorded as logging into her department's main web application shortly after 3 a.m. daily. What common logging issue has Alex likely encountered?

A. Inconsistent log formatting
B. Modified logs
C. Inconsistent timestamps
D. Multiple log sources

---

## Q78
What type of vulnerability scan accesses configuration information from the systems it is run against as well as information that can be accessed via services available via the network?

A. Authenticated scans
B. Web application scans
C. Unauthenticated scans
D. Port scans

---

**Scenario for Q79-81:** Ben's organization has begun to use STRIDE to assess its software and has identified threat agents and the business impacts that these threats could have. Now they are working to identify appropriate controls for the issues they have identified.

---

## Q79
(Ben's STRIDE scenario) Ben's development team needs to address an authorization issue, resulting in an elevation of privilege threat. Which of the following controls is most appropriate to this type of issue?

A. Auditing and logging is enabled.
B. Role-based access control is used for specific operations.
C. Data type and format checks are enabled.
D. User input is tested against a whitelist.

---

## Q80
(Ben's STRIDE scenario) Ben's team is attempting to categorize a transaction identification issue that is caused by use of a symmetric key shared by multiple servers. What STRIDE category should this fall into?

A. Information disclosure
B. Denial of service
C. Tampering
D. Repudiation

---

## Q81
(Ben's STRIDE scenario) Ben wants to prevent or detect tampering with data. Which of the following is not an appropriate solution?

A. Hashes
B. Digital signatures
C. Filtering
D. Authorization controls

---

## Q82
Chris is troubleshooting an issue with his organization's SIEM reporting. After analyzing the issue, he believes that the timestamps on log entries from different systems are inconsistent. What protocol can he use to resolve this issue?

A. SSH
B. FTP
C. TLS
D. NTP

---

## Q83
Ryan is considering the use of fuzz testing in his web application testing program. Which one of the following limitations of fuzz testing should Ryan consider when making his decision?

A. They often find only simple faults.
B. Testers must manually generate input.
C. Fuzzers may not fully cover the code.
D. Fuzzers can't reproduce errors.

---

## Q84
Ken is designing a testing process for software developed by his team. He is designing a test that verifies that every line of code was executed during the test. What type of analysis is Ken performing?

A. Branch coverage
B. Condition coverage
C. Function coverage
D. Statement coverage

---

**Scenario for Q85-87:** During a port scan, Ben uses nmap's default settings and sees the following results. The scan report for host 192.168.184.130 shows the host is up, 977 ports closed, and the following ports open: 21/tcp ftp, 22/tcp ssh, 23/tcp telnet, 25/tcp smtp, 53/tcp domain, 80/tcp http, 111/tcp rpcbind, 139/tcp netbios-ssn, 445/tcp microsoft-ds, 512/tcp exec, 513/tcp login, 514/tcp shell, 1099/tcp rmiregistry, 1524/tcp ingreslock, 2049/tcp nfs, 2121/tcp ccproxy-ftp, 3306/tcp mysql, 5432/tcp postgresql, 5900/tcp vnc, 6000/tcp X11, 6667/tcp irc, 8009/tcp ajp13, and 8180/tcp unknown.

---

## Q85
(Ben's nmap default scan scenario) If Ben is conducting a penetration test, what should his next step be after receiving these results?

A. Connect to the web server using a web browser.
B. Connect via Telnet to test for vulnerable accounts.
C. Identify interesting ports for further scanning.
D. Use sqlmap against the open databases.

---

## Q86
(Ben's nmap default scan scenario) Based on the scan results, what operating system (OS) was the system that was scanned most likely running?

A. Windows Desktop
B. Linux
C. Network device
D. Windows Server

---

## Q87
(Ben's nmap default scan scenario) Ben's manager expresses concern about the coverage of his scan. Why might his manager have this concern?

A. Ben did not test UDP services.
B. Ben did not discover ports outside the "well-known ports."
C. Ben did not perform OS fingerprinting.
D. Ben tested only a limited number of ports.

---

## Q88
What technique relies on reviewing code without running it?

A. Fuzzing
B. Black box analysis
C. Static analysis
D. Gray box analysis

---

## Q89
Saria needs to write a request for proposal for code review and wants to ensure that the reviewers take the business logic behind her organization's applications into account. What type of code review should she specify in the RFP?

A. Static
B. Fuzzing
C. Manual
D. Dynamic

---

## Q90
What type of diagram used in application threat modeling includes malicious users as well as descriptions like mitigates and threatens?

A. Threat trees
B. STRIDE charts
C. Misuse case diagrams
D. DREAD diagrams

---

## Q91
What is the first step that should occur before a penetration test is performed?

A. Data gathering
B. Port scanning
C. Getting permission
D. Planning

---

## Q92
Kevin is a database administrator and would like to use a tool designed to test the security of his databases. Which one of the following tools is best suited for this purpose?

A. sqlmap
B. nmap
C. sqlthrash
D. Nessus

---

## Q93
During a penetration test of her organization, Kathleen's IPS detects a port scan that has the URG, FIN, and PSH flags set and produces an alarm. What type of scan is the penetration tester attempting?

A. A SYN scan
B. A TCP flag scan
C. An Xmas scan
D. An ACK scan

---

## Q94
Nmap is an example of what type of tool?

A. Vulnerability scanner
B. Web application fuzzer
C. Network design and layout
D. Port scanner

---

## Q95
What type of vulnerabilities will not be found by a vulnerability scanner?

A. Local vulnerabilities
B. Service vulnerabilities
C. Zero-day vulnerabilities
D. Vulnerabilities that require authentication

---

## Q96
MITRE's CVE database provides what type of information?

A. Current versions of software
B. Patching information for applications
C. Vulnerability information
D. A list of costs versus effort required for common processes

---

## Q97
When designing an assessment following NIST SP 800-53A, which assessment component includes policies and procedures?

A. Specifications
B. Mechanisms
C. Activities
D. Individuals

---

**Scenario for Q98-100:** NIST Special Publication 800-115, the Technical Guide to Information Security Testing and Assessment, provides NIST's process for penetration testing. The accompanying diagram shows four phases: Planning flows into Discovery, Discovery flows into Attack, and an Additional Discovery feedback arrow loops from Attack back into Discovery. Both Planning and Attack also flow into Reporting.

---

## Q98
(NIST SP 800-115 penetration testing scenario) Which of the following is not a part of the discovery phase?

A. Hostname and IP address information gathering
B. Service information capture
C. Dumpster diving
D. Privilege escalation

---

## Q99
(NIST SP 800-115 penetration testing scenario) NIST specifies four attack phase steps: gaining access, escalating privileges, system browsing, and installing additional tools. Once attackers install additional tools, what phase will a penetration tester typically return to?

A. Discovery
B. Gaining access
C. Escalating privileges
D. System browsing

---

## Q100
(NIST SP 800-115 penetration testing scenario) Which of the following is not a typical part of a penetration test report?

A. A list of identified vulnerabilities
B. All sensitive data that was gathered during the test
C. Risk ratings for each issue discovered
D. Mitigation guidance for issues identified

---
