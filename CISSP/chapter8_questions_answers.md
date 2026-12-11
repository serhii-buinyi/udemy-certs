# Chapter 8: Software Development Security (Domain 8) — Questions, Answers, Explanations

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition" — Chapter 8 questions (book pages 176-201) + Appendix answers (book pages 393-404).
Note: Questions that depend on an embedded image (e.g. a diagram, chart, or screenshot) are skipped per instruction and listed at the end.

---

## Q1
**Question:** When designing an object-oriented model, which of the following situations is ideal?

A. High cohesion, high coupling
B. High cohesion, low coupling
C. Low cohesion, low coupling
D. Low cohesion, high coupling

**Correct Answer:** B

**Explanation:** Coupling is a description of the level of interaction between objects. Cohesion is the strength of the relationship between the purposes of methods within the same class. When you are developing an object-oriented model, it is desirable to have high cohesion and low coupling.

---

## Q2
**Question:** Which of the following is a common way that attackers leverage botnets?

A. Sending spam messages
B. Conducting brute-force attacks
C. Scanning for vulnerable systems
D. All of the above

**Correct Answer:** D

**Explanation:** Botnets are used for a wide variety of malicious purposes, including scanning the network for vulnerable systems, conducting brute-force attacks against other systems, and sending out spam messages.

---

## Q3
**Question:** Which one of the following statements is not true about code review?

A. Code review should be a peer-driven process that includes multiple developers.
B. Code review may be automated.
C. Code review occurs during the design phase.
D. Code reviewers may expect to review several hundred lines of code per hour.

**Correct Answer:** C

**Explanation:** Code review takes place after code has been developed, which occurs after the design phase of the system's development lifecycle (SDLC). Code review may use a combination of manual and automated techniques, or rely solely on one or the other. It should be a peer-driven process that includes developers who did not write the code. Developers should expect to complete the review of around 300 lines per hour, on average (not "several hundred," which is the false statement).

---

## Q4
**Question:** Harold's company has a strong password policy that requires a minimum length of 12 characters and the use of both alphanumeric characters and symbols. What technique would be the most effective way for an attacker to compromise passwords in Harold's organization?

A. Brute-force attack
B. Dictionary attack
C. Rainbow table attack
D. Social engineering attack

**Correct Answer:** D

**Explanation:** A social engineering attack may trick a user into revealing their password to the attacker. Other attacks that depend on guessing passwords, such as brute-force attacks, rainbow table attacks, and dictionary attacks, are unlikely to be successful in light of the organization's strong password policy.

---

## Q5
**Question:** Which process is responsible for ensuring that changes to software include acceptance testing?

A. Request control
B. Change control
C. Release control
D. Configuration control

**Correct Answer:** C

**Explanation:** One of the responsibilities of the release control process is ensuring that the process includes acceptance testing that confirms that any alterations to end-user work tasks are understood and functional prior to code release. The request control, change control, and configuration control processes do not include acceptance testing.

---

## Q6
**Question:** Which one of the following attack types attempts to exploit the trust relationship that a user's browser has with other websites by forcing the submission of an authenticated request to a third-party site?

A. XSS
B. CSRF
C. SQL injection
D. Session hijacking

**Correct Answer:** B

**Explanation:** Cross-site request forgery (XSRF or CSRF) attacks exploit the trust that sites have in a user's browser by attempting to force the submission of authenticated requests to third-party sites. Session hijacking attacks attempt to steal previously authenticated sessions but do not force the browser to submit requests. SQL injection directly attacks a database through a web application. Cross-site scripting uses reflected input to trick a user's browser into executing untrusted code from a trusted site.

---

## Q7
**Question:** When using the SDLC, which one of these steps should you take before the others?

A. Functional requirements determination
B. Control specifications development
C. Code review
D. Design review

**Correct Answer:** A

**Explanation:** The SDLC consists of seven phases, in the following order: conceptual definition, functional requirements determination, control specifications development, design review, code review, system test review, and maintenance and change management.

---

## Q9
**Question:** Which one of the following is not a goal of software threat modeling?

A. To reduce the number of security-related design flaws
B. To reduce the number of security-related coding flaws
C. To reduce the severity of non-security-related flaws
D. To reduce the number of threat vectors

**Correct Answer:** D

**Explanation:** Software threat modeling is designed to reduce the number of security-related design and coding flaws as well as the severity of other flaws. The developer or evaluator of software has no control over the threat environment, because it is external to the organization.

---

## Q11
**Question:** Which one of the following is considered primary storage?

A. Memory
B. Hard disk
C. Flash drive
D. DVD

**Correct Answer:** A

**Explanation:** Primary storage is a technical term used to refer to the memory that is directly available to the CPU. Nonvolatile storage mechanisms, such as flash drives, DVDs, and hard drives, are classified as secondary storage.

---

## Q12
**Question:** Which one of the following testing methodologies typically works without access to source code?

A. Dynamic testing
B. Static testing
C. White box testing
D. Code review

**Correct Answer:** A

**Explanation:** Dynamic testing of software typically occurs in a black box environment where the tester does not have access to the source code. Static testing, white box testing, and code review approaches all require access to the source code of the application.

---

## Q13
**Question:** The web application that Lucca built has a flaw that causes users who are logged in to be able to take actions they should not be able to in their role. What type of security vulnerability should this be classified as?

A. Data validation
B. Session management
C. Authorization
D. Error handling

**Correct Answer:** C

**Explanation:** Given the list of options here, the root cause is most likely an issue with an authorization check that does not properly limit users to the authorization that they should have. Data validation issues are more likely to allow injection attacks or to allow bad data to be input, while session management issues would allow session hijacking or might actually cause them to be logged in as another user. Finally, error handling would show up as a problem when errors occurred, which this problem does not indicate.

---

## Q14
**Question:** Bobby is investigating how an authorized database user is gaining access to information outside his normal clearance level. Bobby believes that the user is making use of a type of function that summarizes data. What term describes this type of function?

A. Inference
B. Polymorphic
C. Aggregate
D. Modular

**Correct Answer:** C

**Explanation:** Aggregate functions summarize large amounts of data and provide only summary information as a result. When carefully crafted, aggregate functions may unintentionally reveal sensitive information.

---

## Q15
**Question:** Which one of the following controls would best protect an application against buffer overflow attacks?

A. Encryption
B. Input validation
C. Firewall
D. Intrusion prevention system

**Correct Answer:** B

**Explanation:** The best protection against buffer overflow attacks is server-side input validation. This technique limits user input to approved ranges of values that fit within allocated buffers. While firewalls and intrusion prevention systems may contain controls that limit buffer overflows, it would be more effective to perform filtering on the application server. Encryption cannot protect against buffer overflow attacks.

---

## Q16
**Question:** Berta is analyzing the logs of the Windows Firewall on one of her servers and comes across the entries shown in this figure. What type of attack do these entries indicate?

```
2016-04-21 05:14:52 DROP TCP 192.168.250.4 192.168.42.14 4004 21  - - - - - - RECEIVE
2016-04-21 05:14:53 DROP TCP 192.168.250.4 192.168.42.14 4005 22  - - - - - - RECEIVE
2016-04-21 05:14:54 DROP TCP 192.168.250.4 192.168.42.14 4006 23  - - - - - - RECEIVE
2016-04-21 05:14:56 DROP TCP 192.168.250.4 192.168.42.14 4007 25  - - - - - - RECEIVE
2016-04-21 05:14:59 DROP TCP 192.168.250.4 192.168.42.14 4008 53  - - - - - - RECEIVE
2016-04-21 05:15:02 DROP TCP 192.168.250.4 192.168.42.14 4009 80  - - - - - - RECEIVE
2016-04-21 05:15:03 DROP TCP 192.168.250.4 192.168.42.14 4010 110 - - - - - - RECEIVE
2016-04-21 05:15:04 DROP TCP 192.168.250.4 192.168.42.14 4011 111 - - - - - - RECEIVE
```

A. SQL injection
B. Port scan
C. Teardrop
D. Land

**Correct Answer:** B

**Explanation:** The log entries show the characteristic pattern of a port scan. The attacking system sends connection attempts to the target system against a series of commonly used ports.

---

**Scenario for Q17–20:** Robert is a consultant who helps organizations create and develop mature software development practices. He prefers to use the Software Capability Maturity Model (SW-CMM) to evaluate the current and future status of organizations using both independent review and self-assessments. He is currently working with two different clients.

Acme Widgets is not very well organized with their software development practices. They have a dedicated team of developers who do "whatever it takes" to get software out the door, but they do not have any formal processes.

Beta Particles is a company with years of experience developing software using formal, documented software development processes. They use a standard model for software development but do not have quantitative management of those processes.

---

## Q17
**Question:** (Robert/SW-CMM scenario) What phase of the SW-CMM should Robert report as the current status of Acme Widgets?

A. Defined
B. Repeatable
C. Initial
D. Managed

**Correct Answer:** C

**Explanation:** Acme Widgets is clearly in the initial stage of the SW-CMM. This stage is characterized by the absence of formal process. The company may still produce working code, but they do so in a disorganized fashion.

---

## Q18
**Question:** (Robert/SW-CMM scenario) Robert is working with Acme Widgets on a strategy to advance their software development practices. What SW-CMM stage should be their next target milestone?

A. Defined
B. Repeatable
C. Initial
D. Managed

**Correct Answer:** B

**Explanation:** The Repeatable stage is the second stage in the SW-CMM, following the Initial stage. It should be the next milestone goal for Acme Widgets. The Repeatable stage is characterized by basic lifecycle management processes.

---

## Q19
**Question:** (Robert/SW-CMM scenario) What phase of the SW-CMM should Robert report as the current status of Beta Particles?

A. Defined
B. Repeatable
C. Optimizing
D. Managed

**Correct Answer:** A

**Explanation:** The Defined stage of the SW-CMM is marked by the presence of basic lifecycle management processes and reuse of code. It includes the use of requirements management, software project planning, quality assurance, and configuration management practices.

---

## Q20
**Question:** (Robert/SW-CMM scenario) Robert is also working with Beta Particles on a strategy to advance their software development practices. What SW-CMM stage should be their next target milestone?

A. Defined
B. Repeatable
C. Optimizing
D. Managed

**Correct Answer:** D

**Explanation:** The Managed stage is the fourth stage in the SW-CMM, following the Defined stage. It should be the next milestone goal for Beta Particles. The Managed stage is characterized by the use of quantitative software development measures.

---

## Q21
**Question:** Which one of the following database keys is used to enforce referential integrity relationships between tables?

A. Primary key
B. Candidate key
C. Foreign key
D. Master key

**Correct Answer:** C

**Explanation:** Referential integrity ensures that records exist in a secondary table when they are referenced with a foreign key from another table. Foreign keys are the mechanism used to enforce referential integrity.

---

## Q22
**Question:** Which one of the following files is most likely to contain a macro virus?

A. projections.doc
B. command.com
C. command.exe
D. loopmaster.exe

**Correct Answer:** A

**Explanation:** Macro viruses are most commonly found in office productivity documents, such as Microsoft Word documents that end in the .doc or .docx extension. They are not commonly found in executable files with the .com or .exe extensions.

---

## Q23
**Question:** Victor created a database table that contains information on his organization's employees. The table contains the employee's user ID, three different telephone number fields (home, work, and mobile), the employee's office location, and the employee's job title. There are 16 records in the table. What is the degree of this table?

A. 3
B. 4
C. 6
D. 16

**Correct Answer:** C

**Explanation:** The degree of a database table is the number of attributes in the table. Victor's table has six attributes: the employee's user ID, home telephone, office telephone, mobile telephone, office location, and job title.

---

## Q24
**Question:** Carrie is analyzing the application logs for her web-based application and comes across the following string:

`../../../../../../../../etc/passwd`

What type of attack was likely attempted against Carrie's application?

A. Command injection
B. Session hijacking
C. Directory traversal
D. Brute force

**Correct Answer:** C

**Explanation:** The string shown in the logs is characteristic of a directory traversal attack where the attacker attempts to force the web application to navigate up the file hierarchy and retrieve a file that should not normally be provided to a web user, such as the password file. The series of "double dots" is indicative of a directory traversal attack because it is the character string used to reference the directory one level up in a hierarchy.

---

## Q25
**Question:** When should a design review take place when following an SDLC approach to software development?

A. After the code review
B. After user acceptance testing
C. After the development of functional requirements
D. After the completion of unit testing

**Correct Answer:** C

**Explanation:** Design reviews should take place after the development of functional and control specifications but before the creation of code. The code review, unit testing, and functional testing all take place after the creation of code and, therefore, after the design review.

---

## Q26
**Question:** Tracy is preparing to apply a patch to her organization's enterprise resource planning system. She is concerned that the patch may introduce flaws that did not exist in prior versions, so she plans to conduct a test that will compare previous responses to input with those produced by the newly patched application. What type of testing is Tracy planning?

A. Unit testing
B. Acceptance testing
C. Regression testing
D. Vulnerability testing

**Correct Answer:** C

**Explanation:** Regression testing is software testing that runs a set of known inputs against an application and then compares the results to those produced by an earlier version of the software. It is designed to capture unanticipated consequences of deploying new code versions prior to introducing them into a production environment.

---

## Q27
**Question:** What term is used to describe the level of confidence that software is free from vulnerabilities, either intentionally designed into the software or accidentally inserted at any time during its life cycle, and that the software functions in the intended manner?

A. Validation
B. Accreditation
C. Confidence interval
D. Assurance

**Correct Answer:** D

**Explanation:** Assurance, when it comes to software, is the level of confidence that software is free from vulnerabilities, either intentionally designed into the software or accidentally inserted at any time during its lifecycle, and that the software functions in the intended manner. It is a term typically used in military and defense environments.

---

## Q28
**Question:** Victor recently took a new position at an online dating website and is responsible for leading a team of developers. He realized quickly that the developers are having issues with production code because they are working on different projects that result in conflicting modifications to the production code. What process should Victor invest in improving?

A. Request control
B. Release control
C. Change control
D. Configuration control

**Correct Answer:** C

**Explanation:** The change control process is responsible for providing an organized framework within which multiple developers can create and test a solution prior to rolling it out in a production environment. Request control provides a framework for user requests. Release control manages the deployment of code into production. Configuration control ensures that changes to software versions are made in accordance with the change and configuration management policies.

---

## Q29
**Question:** What type of database security issue exists when a collection of facts has a higher classification than the classification of any of those facts standing alone?

A. Inference
B. SQL injection
C. Multilevel security
D. Aggregation

**Correct Answer:** D

**Explanation:** Aggregation is a security issue that arises when a collection of facts has a higher classification than the classification of any of those facts standing alone. An inference problem occurs when an attacker can pull together pieces of less sensitive information and use them to derive information of greater sensitivity. SQL injection is a web application exploit. Multilevel security is a system control that allows the simultaneous processing of information at different classification levels.

---

## Q30
**Question:** What are the two types of covert channels that are commonly exploited by attackers seeking to surreptitiously exfiltrate information?

A. Timing and storage
B. Timing and firewall
C. Storage and memory
D. Firewall and storage

**Correct Answer:** A

**Explanation:** The two major classifications of covert channels are timing and storage. A covert timing channel conveys information by altering the performance of a system component or modifying a resource's timing in a predictable manner. A covert storage channel conveys information by writing data to a common storage area where another process can read it. There is no such thing as a covert firewall channel. Memory is a type of storage, so a memory-based covert channel would fit into the covert storage channel category.

---

## Q31
**Question:** Vivian would like to hire a software tester to come in and evaluate a new web application from a user's perspective. Which of the following tests best simulates that perspective?

A. Black box
B. Gray box
C. Blue box
D. White box

**Correct Answer:** A

**Explanation:** Black box testing begins with no prior knowledge of the system implementation, simulating a user perspective. White box and gray box testing provide full and partial knowledge of the system, respectively, in advance of the test. Blue boxes are a phone hacking tool and are not used in software testing.

---

## Q32
**Question:** Referring to the database transaction shown here, what would happen if no account exists in the Accounts table with account number 1001?

```
BEGIN TRANSACTION
UPDATE accounts
SET balance = balance + 250
WHERE account_number = 1001;

UPDATE accounts
SET balance = balance - 250
WHERE account_number = 2002;

END TRANSACTION
```

A. The database would create a new account with this account number and give it a $250 balance.
B. The database would ignore that command and still reduce the balance of the second account by $250.
C. The database would roll back the transaction, ignoring the results of both commands.
D. The database would generate an error message.

**Correct Answer:** B

**Explanation:** In this example, the two SQL commands are indeed bundled in a transaction, but it is not an error to issue an update command that does not match any rows. Therefore, the first command would "succeed" in updating zero rows and not generate an error or cause the transaction to roll back. The second command would then execute, reducing the balance of the second account by $250.

---

## Q33
**Question:** What type of malware is characterized by spreading from system to system under its own power by exploiting vulnerabilities that do not require user intervention?

A. Trojan horse
B. Virus
C. Logic bomb
D. Worm

**Correct Answer:** D

**Explanation:** Worms have built-in propagation mechanisms that do not require user interaction, such as scanning for systems containing known vulnerabilities and then exploiting those vulnerabilities to gain access. Viruses and Trojan horses typically require user interaction to spread. Logic bombs do not spread from system to system but lie in wait until certain conditions are met, triggering the delivery of their payload.

---

## Q34
**Question:** Kim is troubleshooting an application firewall that serves as a supplement to the organization's network and host firewalls and intrusion prevention system, providing added protection against web-based attacks. The issue the organization is experiencing is that the firewall technology suffers somewhat frequent restarts that render it unavailable for 10 minutes at a time. What configuration might Kim consider to maintain availability during that period at the lowest cost to the company?

A. High availability cluster
B. Failover device
C. Fail open
D. Redundant disks

**Correct Answer:** C

**Explanation:** A fail open configuration may be appropriate in this case. In this configuration, the firewall would continue to pass traffic without inspection while it is restarting. This would minimize downtime, and the traffic would still be protected by the other security controls described in the scenario. Failover devices and high availability clusters would indeed increase availability, but at potentially significant expense. Redundant disks would not help in this scenario because no disk failure is described.

---

## Q35
**Question:** What type of security issue arises when an attacker can deduce a more sensitive piece of information by analyzing several pieces of information classified at a lower level?

A. SQL injection
B. Multilevel security
C. Aggregation
D. Inference

**Correct Answer:** D

**Explanation:** An inference problem occurs when an attacker can pull together pieces of less sensitive information and use them to derive information of greater sensitivity. Aggregation is a security issue that arises when a collection of facts has a higher classification than the classification of any of those facts standing alone. SQL injection is a web application exploit. Multilevel security is a system control that allows the simultaneous processing of information at different classification levels.

---

## Q36
**Question:** Greg is battling a malware outbreak in his organization. He used specialized malware analysis tools to capture samples of the malware from three different systems and noticed that the code is changing slightly from infection to infection. Greg believes that this is the reason that antivirus software is having a tough time defeating the outbreak. What type of malware should Greg suspect is responsible for this security incident?

A. Stealth virus
B. Polymorphic virus
C. Multipartite virus
D. Encrypted virus

**Correct Answer:** B

**Explanation:** Polymorphic viruses mutate each time they infect a system by making adjustments to their code that assists them in evading signature detection mechanisms. Encrypted viruses also mutate from infection to infection but do so by encrypting themselves with different keys on each device.

---

**Scenario for Q37–40:** Linda is reviewing posts to a user forum on her company's website and, when she browses a certain post, a message pops up in a dialog box on her screen reading "Alert." She reviews the source code for the post and finds the following code snippet:

`<script>alert('Alert');</script>`

---

## Q37
**Question:** (Linda scenario) What vulnerability definitely exists on Linda's message board?

A. Cross-site scripting
B. Cross-site request forgery
C. SQL injection
D. Improper authentication

**Correct Answer:** A

**Explanation:** The message forum is clearly susceptible to a cross-site scripting (XSS) attack. The code that Linda discovered in the message is a definitive example of an attempt to conduct cross-site scripting, and the alert box that she received demonstrates that the vulnerability exists. The website may also be vulnerable to cross-site request forgery, SQL injection, improper authentication, and other attacks, but there is no evidence of this provided in the scenario.

---

## Q38
**Question:** (Linda scenario) What was the likely motivation of the user who posted the message on the forum containing this code?

A. Reconnaissance
B. Theft of sensitive information
C. Credential stealing
D. Social engineering

**Correct Answer:** A

**Explanation:** The script that Linda discovered merely pops up a message on a user's screen and does not perform any more malicious action. This type of script, using an alert() call, is commonly used to probe websites for cross-site scripting vulnerabilities (i.e., reconnaissance).

---

## Q39
**Question:** (Linda scenario) Linda communicates with the vendor and determines that no patch is available to correct this vulnerability. Which one of the following devices would best help her defend the application against further attack?

A. VPN
B. WAF
C. DLP
D. IDS

**Correct Answer:** B

**Explanation:** Web application firewalls (WAFs) sit in front of web applications and watch for potentially malicious web attacks, including cross-site scripting. They then block that traffic from reaching the web application. An intrusion detection system (IDS) may detect the attack but is unable to take action to prevent it. DLP and VPN solutions are unable to detect web application attacks.

---

## Q40
**Question:** (Linda scenario) In further discussions with the vendor, Linda finds that they are willing to correct the issue but do not know how to update their software. What technique would be most effective in mitigating the vulnerability of the application to this type of attack?

A. Bounds checking
B. Peer review
C. Input validation
D. OS patching

**Correct Answer:** C

**Explanation:** Input validation verifies that user-supplied input does not violate security conditions and is the most effective defense against cross-site scripting attacks. Bounds checking is a form of input validation, but it is used to ensure that numeric input falls within an acceptable range and is not applicable against cross-site scripting attacks. Peer review and OS patching are both good security practices but are unlikely to be effective against a cross-site scripting attack.

---

## Q41
**Question:** What property of relational databases ensures that once a database transaction is committed to the database, it is preserved?

A. Atomicity
B. Consistency
C. Durability
D. Isolation

**Correct Answer:** C

**Explanation:** Durability requires that once a transaction is committed to the database it must be preserved. Atomicity ensures that if any part of a database transaction fails, the entire transaction must be rolled back as if it never occurred. Consistency ensures that all transactions are consistent with the logical rules of the database, such as having a primary key. Isolation requires that transactions operate separately from each other.

---

## Q42
**Question:** Lauren wants to use software review process for the application she is working on. Which of the following processes would work best if she is a remote worker who works different hours from the rest of her team?

A. Pass around
B. Pair programming
C. Team review
D. Fagan inspection

**Correct Answer:** A

**Explanation:** Pass-around reviews are often done via email or using a central code review system, allowing developers to review code asynchronously. Pair programming requires two programmers to work together, with one writing code and the other reviewing and tracking progress. Team reviews are typically done in a group, and Fagan inspection is a formal review process that would involve both the developer and a team to review the code using a formal process.

---

## Q43
**Question:** Which one of the following is not a technique used by virus authors to hide the existence of their virus from antimalware software?

A. Stealth
B. Multipartitism
C. Polymorphism
D. Encryption

**Correct Answer:** B

**Explanation:** Multipartite viruses use multiple propagation mechanisms to defeat system security controls but do not necessarily include techniques designed to hide the malware from antivirus software. Stealth viruses tamper with the operating system to hide their existence. Polymorphic viruses alter their code on each system they infect to defeat signature detection. Encrypted viruses use a similar technique, employing encryption to alter their appearance and avoid signature detection mechanisms.

---

## Q44
**Question:** Which one of the following types of software testing usually occurs last and is executed against test scenarios?

A. Unit testing
B. Integration testing
C. User acceptance testing
D. System testing

**Correct Answer:** C

**Explanation:** User acceptance testing (UAT) is typically the last phase of the testing process. It verifies that the solution developed meets user requirements and validates it against use cases. Unit testing, integration testing, and system testing are all conducted earlier in the process leading up to UAT.

---

## Q45
**Question:** What type of requirement specifies what software must do by describing the inputs, behavior, and outputs of software?

A. Derived requirements
B. Structural requirements
C. Behavioral requirements
D. Functional requirements

**Correct Answer:** D

**Explanation:** Functional requirements specify the inputs, behavior, and outputs of software. Derived requirements are requirements developed from other requirement definitions. Structural and behavioral requirements focus on the overall structure of a system and the behaviors it displays.

---

## Q46
**Question:** Which of the following organizations is widely considered as the definitive source for information on web-based attack vectors?

A. (ISC)²
B. ISACA
C. OWASP
D. Mozilla Foundation

**Correct Answer:** C

**Explanation:** The Open Web Application Security Project (OWASP) is widely considered as the most authoritative source on web application security issues. They publish the OWASP Top Ten list that publicizes the most critical web application security issues.

---

## Q47
**Question:** If Chris is writing code for an application, what phase of the Agile process is he in?

A. Planning
B. Sprints
C. Deployment
D. Development

**Correct Answer:** B

**Explanation:** Chris is in an Agile sprint phase and is likely developing code based on user stories. Planning includes stakeholder stories, as well as design and test case preparation. Deployment includes the actual deployment of the application, as well as additional verification and testing.

---

## Q48
**Question:** Lisa is attempting to prevent her network from being targeted by IP spoofing attacks as well as preventing her network from being the source of those attacks. Which one of the following rules is NOT a best practice that Lisa can configure at her network border?

A. Block packets with internal source addresses from entering the network.
B. Block packets with external source addresses from leaving the network.
C. Block packets with private IP addresses from exiting the network.
D. Block packets with public IP addresses from entering the network.

**Correct Answer:** D

**Explanation:** This question is asking you to identify the blocking rule that should NOT be set on the firewall. Packets with public IP addresses will routinely be allowed to enter the network, so you should not create a rule to block them, making this the correct answer. Packets with internal source addresses should never originate from outside the network, so they should be blocked from entering the network. Packets with external source addresses should never be found on the internal network, so they should be blocked from leaving the network. Finally, private IP addresses should never be used on the Internet, so packets containing private IP addresses should be blocked from leaving the network.

---

## Q49
**Question:** What type of attack is demonstrated in the following C programming language example?

```
int myarray[10];
myarray[10] = 8;
```

A. Mismatched data types
B. Overflow
C. SQL injection
D. Covert channel

**Correct Answer:** B

**Explanation:** This is an example of a specific type of buffer overflow known as an off-by-one error. The first line of the code defines an array of 10 elements, which would be numbered 0 through 9. The second line of code tries to place a value in the 11th element of the array (remember, array counting begins at 0!), which would cause an overflow.

---

## Q50
**Question:** Which one of the following database issues occurs when one transaction writes a value to the database that overwrites a value that was needed by transactions with earlier precedence?

A. Dirty read
B. Incorrect summary
C. Lost update
D. SQL injection

**Correct Answer:** C

**Explanation:** Lost updates occur when one transaction writes a value to the database that overwrites a value needed by transactions that have earlier precedence, causing those transactions to read an incorrect value. Dirty reads occur when one transaction reads a value from a database that was written by another transaction that did not commit. Incorrect summaries occur when one transaction is using an aggregate function to summarize data stored in a database while a second transaction is making modifications to the database, causing the summary to include incorrect information. SQL injection is a web application security flaw, not a database concurrency problem.

---

## Q51
**Question:** Which one of the following is the most effective control against session hijacking attacks?

A. TLS
B. Complex session cookies
C. SSL
D. Expiring cookies frequently

**Correct Answer:** A

**Explanation:** Transport Layer Security (TLS) provides the most effective defense against session hijacking because it encrypts all traffic between the client and server, preventing the attacker from stealing session credentials. Secure Sockets Layer (SSL) also encrypts traffic, but it is vulnerable to attacks against its encryption technology. Complex and expiring cookies are a good idea, but they are not sufficient protection against session hijacking.

---

## Q52
**Question:** Faith is looking at the /etc/passwd file on a system configured to use shadowed passwords. When she examines a line in the file for a user with interactive login permissions, what should she expect to see in the password field?

A. Plaintext password
B. Hashed password
C. x
D. *

**Correct Answer:** C

**Explanation:** When a system uses shadowed passwords, the hashed password value is stored in /etc/shadow instead of /etc/passwd. The /etc/passwd file would not contain the password in plaintext or hashed form. Instead, it would contain an x to indicate that the password hash is in the shadow file. The * character is normally used to disable interactive logins to an account.

---

## Q53
**Question:** What type of vulnerability does a TOCTOU attack target?

A. Lack of input validation
B. Race condition
C. Injection flaw
D. Lack of encryption

**Correct Answer:** B

**Explanation:** Time of check to time of use (TOCTOU) attacks target situations where there is a race condition, meaning that a dependence on the timing of actions allows impermissible actions to take place.

---

## Q54
**Question:** While evaluating a potential security incident, Harry comes across a log entry from a web server request showing that a user entered the following input into a form field:

`CARROT'&1=1;--`

What type of attack was attempted?

A. Buffer overflow
B. Cross-site scripting
C. SQL injection
D. Cross-site request forgery

**Correct Answer:** C

**Explanation:** The single quotation mark in the input field is a telltale sign that this is a SQL injection attack. The quotation mark is used to escape outside the SQL code's input field, and the text following is used to directly manipulate the SQL command sent from the web application to the database.

---

## Q55
**Question:** Which one of the following is not an effective control against SQL injection attacks?

A. Escaping
B. Client-side input validation
C. Parameterization
D. Limiting database permissions

**Correct Answer:** B

**Explanation:** Client-side input validation is not an effective control against any type of attack because the attacker can easily bypass the validation by altering the code on the client. Escaping restricted characters prevents them from being passed to the database, as does parameterization. Limiting database permissions prevents dangerous code from executing.

---

## Q57
**Question:** In what software testing technique does the evaluator retest a large number of scenarios each time that the software changes to verify that the results are consistent with a standard baseline?

A. Orthogonal array testing
B. Pattern testing
C. Matrix testing
D. Regression testing

**Correct Answer:** D

**Explanation:** Regression testing is performed after developers make changes to an application. It reruns a number of test cases and compares the results to baseline results. Orthogonal array testing is a method for generating test cases based on statistical analysis. Pattern testing uses records of past software bugs to inform the analysis. Matrix testing develops a matrix of all possible inputs and outputs to inform the test plan.

---

## Q58
**Question:** Which one of the following conditions may make an application most vulnerable to a cross-site scripting (XSS) attack?

A. Input validation
B. Reflected input
C. Unpatched server
D. Promiscuous firewall rules

**Correct Answer:** B

**Explanation:** Cross-site scripting (XSS) attacks may take advantage of the use of reflected input in a web application where input provided by one user is displayed to another user. Input validation is a control used to prevent XSS attacks. XSS does not require an unpatched server or any firewall rules beyond those permitting access to the web application.

---

## Q59
**Question:** Roger is conducting a software test for a tax preparation application developed by his company. End users will access the application over the Web, but Roger is conducting his test on the back end, evaluating the source code on the web server. What type of test is Roger conducting?

A. White box
B. Gray box
C. Blue box
D. Black box

**Correct Answer:** A

**Explanation:** In a white box test, the attacker has access to full implementation details of the system, including source code, prior to beginning the test. In gray box testing, the attacker has partial knowledge. In black box testing, the attacker has no knowledge of the system and tests it from a user perspective. Blue boxes are a phone hacking tool and are not used in software testing.

---

## Q60
**Question:** Which of the following statements is true about heuristic-based antimalware software?

A. It has a lower false positive rate than signature detection.
B. It requires frequent definition updates to detect new malware.
C. It has a higher likelihood of detecting zero-day exploits than signature detection.
D. It monitors systems for files with content known to be viruses.

**Correct Answer:** C

**Explanation:** Heuristic-based antimalware software has a higher likelihood of detecting a zero-day exploit than signature-based methods. Heuristic-based software does not require frequent signature updates because it does not rely upon monitoring systems for the presence of known malware. The trade-off with this approach is that it has a higher false positive rate than signature detection methods.

---

## Q61
**Question:** Martin is inspecting a system where the user reported unusual activity, including disk activity when the system is idle and abnormal CPU and network usage. He suspects that the machine is infected by a virus but scans come up clean. What malware technique might be in use here that would explain the clean scan results?

A. File infector virus
B. MBR virus
C. Service injection virus
D. Stealth virus

**Correct Answer:** D

**Explanation:** One possibility for the clean scan results is that the virus is using stealth techniques, such as intercepting read requests from the antivirus software and returning a correct-looking version of the infected file. The system may also be the victim of a zero-day attack, using a virus that is not yet included in the signature definition files provided by the antivirus vendor.

---

## Q62
**Question:** Tomas discovers a line in his application log that appears to correspond with an attempt to conduct a directory traversal attack. He believes the attack was conducted using URL encoding. The line reads:

`%252E%252E%252F%252E%252E%252Fetc/passwd`

What character is represented by the %252E value?

A. .
B. ,
C. ;
D. /

**Correct Answer:** A

**Explanation:** In URL encoding, the . character is replaced by %252E and the / character is replaced by %252F. You can see this in the log entry, where the expected pattern of ../../ is replaced by %252E%252E%252F%252E%252E%252F.

---

## Q63
**Question:** An attacker posted a message to a public discussion forum that contains an embedded malicious script that is not displayed to the user but executes on the user's system when read. What type of attack is this?

A. Persistent XSRF
B. Nonpersistent XSRF
C. Persistent XSS
D. Nonpersistent XSS

**Correct Answer:** C

**Explanation:** Attacks where the malicious user tricks the victim's web browser into executing a script through the use of a third-party site are known as cross-site scripting (XSS) attacks. This particular attack is a persistent XSS attack because it remains on the discussion forum until an administrator discovers and deletes it, giving it the ability to affect many users.

---

## Q64
**Question:** Which one of the following is not a principle of the Agile software development process?

A. Welcome changing requirements, even late in the development process.
B. Maximizing the amount of work not done is essential.
C. Clear documentation is the primary measure of progress.
D. Build projects around motivated individuals.

**Correct Answer:** C

**Explanation:** The Agile Manifesto includes 12 principles for software development. Three of those are listed as answer choices: maximizing the amount of work not done is essential, build projects around motivated individuals, and welcome changing requirements throughout the development process. Agile does not, however, consider clear documentation the primary measure of progress. Instead, working software is the primary measure of progress.

---

## Q65
**Question:** Match the numbered code testing methods to their lettered definition:

Code testing methods:
1. Regression testing
2. Integration testing
3. Unit testing
4. System testing

Definitions:
A. Testing on a complete integrated product
B. A testing method that focuses on modules or smaller sections of code for testing
C. A testing method that is used to verify that previously tested software performs the same way after changes are made
D. A testing method used to validate how software modules work together

**Correct Answer:** 1=C, 2=D, 3=B, 4=A

**Explanation:** Regression testing: C. A testing method that is used to verify that previously tested software performs the same way after changes are made. Integration testing: D. A testing method used to validate how software modules work together. Unit testing: B. A testing method that focuses on modules or smaller sections of code for testing. System testing: A. Testing on a complete integrated product.

---

## Q66
**Question:** What are the two components of an expert system?

A. Decision support system and neural network
B. Inference engine and neural network
C. Neural network and knowledge bank
D. Knowledge bank and inference engine

**Correct Answer:** D

**Explanation:** Expert systems have two components: a knowledge bank that contains the collected wisdom of human experts and an inference engine that allows the expert systems to draw conclusions about new situations based on the information contained within the knowledge bank.

---

## Q67
**Question:** Neal is working with a DynamoDB database. The database is not structured like a relational database but allows Neal to store data using a key-value store. What type of database is DynamoDB?

A. Relational database
B. Graph database
C. Hierarchical database
D. NoSQL database

**Correct Answer:** D

**Explanation:** A key-value store is an example of a NoSQL database that does not follow a relational or hierarchical model like traditional databases. A graph database is another example of a NoSQL database, but it uses nodes and edges to store data rather than keys and values.

---

## Q68
**Question:** In the transaction shown here, what would happen if the database failed in between the first and second update statements?

```
BEGIN TRANSACTION

UPDATE accounts
SET balance = balance + 250
WHERE account_number = 1001;

UPDATE accounts
SET balance = balance - 250
WHERE account_number = 2002;

COMMIT TRANSACTION
```

A. The database would credit the first account with $250 in funds but then not reduce the balance of the second account.
B. The database would ignore the first command and only reduce the balance of the second account by $250.
C. The database would roll back the transaction, ignoring the results of both commands.
D. The database would successfully execute both commands.

**Correct Answer:** C

**Explanation:** A database failure in the middle of a transaction causes the rollback of the entire transaction. In this scenario, the database would not execute either command.

---

## Q70
**Question:** Which one of the following statements is true about software testing?

A. Static testing works on runtime environments.
B. Static testing performs code analysis.
C. Dynamic testing uses automated tools, but static testing does not.
D. Static testing is a more important testing technique than dynamic testing.

**Correct Answer:** B

**Explanation:** Static testing performs code analysis in an offline fashion, without actually executing the code. Dynamic testing evaluates code in a runtime environment. Both static and dynamic testing may use automated tools, and both are important security testing techniques.

---

## Q72
**Question:** Barry is a software tester who is working with a new gaming application developed by his company. He is playing the game on a smartphone to conduct his testing in an environment that best simulates a normal end user, but he is referencing the source code as he conducts his test. What type of test is Barry conducting?

A. White box
B. Black box
C. Blue box
D. Gray box

**Correct Answer:** D

**Explanation:** In a gray box test, the tester evaluates the software from a user perspective but has access to the source code as the test is conducted. White box tests also have access to the source code but perform testing from a developer's perspective. Black box tests work from a user's perspective but do not have access to source code. Blue boxes are a telephone hacking tool and not a software testing technique.

---

## Q73
**Question:** Miguel recently completed a penetration test of the applications that his organization uses to handle sensitive information. During his testing, he discovered a condition where an attacker can exploit a timing condition to manipulate software into allowing him to perform an unauthorized action. Which one of the following attack types fits this scenario?

A. SQL injection
B. Cross-site scripting
C. Pass the hash
D. TOC/TOU

**Correct Answer:** D

**Explanation:** The Time of Check to Time of Use (TOCTOU) attack exploits timing differences between when a system verifies authorization and software uses that authorization to perform an action. It is an example of a race condition attack. The other three attacks mentioned do not depend on precise timing.

---

## Q75
**Question:** What application security process can be described in these three major steps?

1. Decomposing the application
2. Determining and ranking threats
3. Determining countermeasures and mitigation

A. Fagan inspection
B. Threat modeling
C. Penetration testing
D. Code review

**Correct Answer:** B

**Explanation:** Threat modeling commonly involves decomposing the application to understand it and how it interacts with other components or users. Next, identifying and ranking threats allows you to focus on the threats that should be prioritized. Finally, identifying how to mitigate those threats finishes the process. Once complete, an organization can take action to handle the threats that were identified with appropriate controls.

---

## Q76
**Question:** Which one of the following approaches to failure management is the most conservative from a security perspective?

A. Fail open
B. Fail mitigation
C. Fail clear
D. Fail closed

**Correct Answer:** D

**Explanation:** The fail closed approach prevents any activity from taking place during a system security failure and is the most conservative approach to failure management. Fail open takes the opposite philosophy, allowing all activity in the event of a security control failure. Fail clear and fail mitigation are not failure management approaches.

---

## Q78
**Question:** Which of the following database keys is used by an RDBMS to uniquely identify each row in a database table?

A. Foreign key
B. Primary key
C. Candidate key
D. Referential key

**Correct Answer:** B

**Explanation:** Relational databases use the primary key to uniquely identify each of the rows in a table. The primary key is selected by the database designer from the set of candidate keys that are able to uniquely identify each row, but the RDBMS only uses the primary key for this purpose. Foreign keys are used to establish relationships between tables. Referential keys are not a type of database key.

---

## Q79
**Question:** Which one of the following change management processes is initiated by users rather than developers?

A. Request control
B. Change control
C. Release control
D. Design review

**Correct Answer:** A

**Explanation:** The request process begins with a user-initiated request for a feature. Change and release control are initiated by developers seeking to implement changes. Design review is a phase of the change approval process initiated by developers when they have a completed design.

---

## Q80
**Question:** Which one of the following techniques is an effective countermeasure against some inference attacks?

A. Input validation
B. Parameterization
C. Polyinstantiation
D. Server-side validation

**Correct Answer:** C

**Explanation:** Polyinstantiation allows the storage of multiple different pieces of information in a database at different classification levels to prevent attackers from inferring anything about the absence of information. Input validation, server-side validation, and parameterization are all techniques used to prevent web application attacks and are not effective against inference attacks.

---

## Q81
**Question:** Ursula is a government web developer who recently created a public application that offers property records. She would like to make it available for other developers to integrate into their applications. What can Ursula create to make it easiest for developers to call her code directly and integrate the output into their applications?

A. Object model
B. Data dictionary
C. API
D. Primary key

**Correct Answer:** C

**Explanation:** While Ursula may certainly use an object model, data dictionary, and primary key in her development effort, external developers cannot directly use them to access her code. An application programming interface (API) allows other developers to call Ursula's code from within their own without knowing the details of Ursula's implementation.

---

## Q82
**Question:** During what phase of the IDEAL model do organizations develop a specific plan of action for implementing change?

A. Initiating
B. Diagnosing
C. Establishing
D. Acting

**Correct Answer:** C

**Explanation:** In the Establishing phase of the IDEAL model, the organization takes the general recommendations from the Diagnosing phase and develops a specific plan of action that achieves those changes.

---

## Q84
**Question:** Charles is developing a mission-critical application that has a direct impact on human safety. Time and cost are less important than correctly functioning software. Which of the following software development methodologies should he choose given these requirements?

A. Agile
B. DevOps
C. Spiral
D. Waterfall

**Correct Answer:** D

**Explanation:** Despite many organizations moving to Agile, DevOps, or other more responsive development methodologies, waterfall remains a strong contender when clear objectives and stable requirements are combined with a need to prevent flaws and to have a high level of control over the development process and output.

---

## Q85
**Question:** Which one of the following types of artificial intelligence attempts to use complex computations to replicate the partial function of the human mind?

A. Decision support systems
B. Expert systems
C. Knowledge bank
D. Neural networks

**Correct Answer:** D

**Explanation:** Neural networks attempt to use complex computational techniques to model the behavior of the human mind. Knowledge banks are a component of expert systems, which are designed to capture and reapply human knowledge. Decision support systems are designed to provide advice to those carrying out standard procedures and are often driven by expert systems.

---

## Q86
**Question:** At which level of the Software Capability Maturity Model (SW-CMM) does an organization introduce basic life-cycle management processes?

A. Initial
B. Repeatable
C. Defined
D. Managed

**Correct Answer:** B

**Explanation:** In level 2, the Repeatable level of the SW-CMM, an organization introduces basic lifecycle management processes. Reuse of code in an organized fashion begins, and repeatable results are expected from similar projects. The key process areas for this level include Requirements Management, Software Project Planning, Software Project Tracking and Oversight, Software Subcontract Management, Software Quality Assurance, and Software Configuration Management.

---

## Q87
**Question:** Lucas runs the accounting systems for his company. The morning after a key employee was fired, systems began mysteriously losing information. Lucas suspects that the fired employee tampered with the systems prior to his departure. What type of attack should Lucas suspect?

A. Privilege escalation
B. SQL injection
C. Logic bomb
D. Remote code execution

**Correct Answer:** C

**Explanation:** The key to this question is that Lucas suspects the tampering took place before the employee departed. This is the signature of a logic bomb: malicious code that lies dormant until certain conditions are met. The other attack types listed here—privilege escalation, SQL injection, and remote code execution—would more likely take place in real time.

---

## Q88
**Question:** Which one of the following principles would not be favored in an Agile approach to software development?

A. Processes and tools over individuals and interactions
B. Working software over comprehensive documentation
C. Customer collaboration over contract negotiations
D. Responding to change over following a plan

**Correct Answer:** A

**Explanation:** The Agile approach to software development embraces four principles. It values individuals and interactions over processes and tools, working software over comprehensive documentation, customer collaboration over contract negotiation, and responding to change over following a plan.

---

## Q89
**Question:** What technique do API developers most commonly use to limit access to an API to authorized individuals and applications?

A. Encryption
B. Input validation
C. API keys
D. IP filters

**Correct Answer:** C

**Explanation:** API developers commonly use API keys to limit access to authorized users and applications. Encryption provides for confidentiality of information exchanged using an API but does not provide authentication. Input validation is an application security technique used to protect against malicious input. IP filters may be used to limit access to an API, but they are not commonly used because it is difficult to deploy an API with IP filters since the filters require constant modification and maintenance as endpoints change.

---

## Q90
**Question:** Which one of the following statements about malware is correct?

A. Malware authors do not target Macintosh or Linux systems.
B. The most reliable way to detect known malware is watching for unusual system activity.
C. Signature detection is the most effective technique to combat known malware.
D. APT attackers typically use malware designed to exploit vulnerabilities identified in security bulletins.

**Correct Answer:** C

**Explanation:** Signature detection is extremely effective against known strains of malware because it uses a very reliable pattern matching technique to identify known malware. Signature detection is, therefore, the most reliable way to detect known malware. This technique is not, however, effective against the zero-day malware typically used by advanced persistent threats (APTs) that does not exploit vulnerabilities identified in security bulletins. While malware authors once almost exclusively targeted Windows systems, malware now exists for all major platforms.

---

## Q91
**Question:** Which one of the following is the proper order of steps in the waterfall model of software development?

A. Requirements, Design, Testing, Coding, Maintenance
B. Requirements, Design, Coding, Testing, Maintenance
C. Design, Requirements, Coding, Testing, Maintenance
D. Design, Requirements, Testing, Coding, Maintenance

**Correct Answer:** B

**Explanation:** In the waterfall model, the software development process follows five sequential steps that are, in order: Requirements, Design, Coding, Testing, and Maintenance.

---

## Q92
**Question:** Which component of the database ACID model ensures that database transactions are an "all or nothing" affair?

A. Atomicity
B. Consistency
C. Isolation
D. Durability

**Correct Answer:** A

**Explanation:** Atomicity ensures that database transactions execute either completely or not at all. Consistency ensures that all transactions must begin operating in an environment that is consistent with all of the database's rules. The isolation principle requires that transactions operate separately from each other. Durability ensures that database transactions, once committed, are permanent.

---

## Q93
**Question:** Tom is writing a software program that calculates the sales tax for online orders placed from various jurisdictions. The application includes a user-defined field that allows the entry of the total sale amount. Tom would like to ensure that the data entered in this field is a properly formatted dollar amount. What technique should he use?

A. Limit check
B. Fail open
C. Fail secure
D. Input validation

**Correct Answer:** D

**Explanation:** Input validation ensures that the data provided to a program as input matches the expected parameters. Limit checks are a special form of input validation that ensure that the value remains within an expected range, but there was no range specified in this scenario. Fail open and fail secure are options when planning for possible system failures.

---

## Q94
**Question:** Match the following numbered terms to their lettered definitions:

Terms:
1. Session hijacking
2. Cross-site scripting
3. Cross-site request forgery
4. SQL injection

Definitions:
A. An attack that injects a malicious script into otherwise trusted websites
B. An attack that is designed to execute commands against a database via an insecure web application
C. An exploitation method that often involves cookies or keys to gain unauthorized access to a computer or service
D. An attack that forces a user to execute unwanted actions in a website or application they are currently logged in to

**Correct Answer:** 1=C, 2=A, 3=D, 4=B

**Explanation:** Session hijacking: C. An exploitation method that often involves cookies or keys to gain unauthorized access to a computer or service. Cross-site scripting: A. An attack that injects a malicious script into otherwise trusted websites. Cross-site request forgery: D. An attack that forces a user to execute unwanted actions in a website or application they are currently logged in to. SQL injection: B. An attack that is designed to execute commands against a database via an insecure web application.

---

## Q95
**Question:** Which of the following vulnerabilities might be discovered during a penetration test of a web-based application?

A. Cross-site scripting
B. Cross-site request forgery
C. SQL injection
D. All of the above

**Correct Answer:** D

**Explanation:** Penetration tests of web-based systems may detect any possible web application security flaw, including cross-site request forgery (XSRF), cross-site scripting (XSS), and SQL injection vulnerabilities.

---

## Q97
**Question:** Which one of the following tools might an attacker use to best identify vulnerabilities in a targeted system?

A. Nmap
B. Nessus
C. ipconfig
D. traceroute

**Correct Answer:** B

**Explanation:** Nessus is a vulnerability testing tool designed for use by security professionals but also available to attackers. nmap may also assist attackers, but it only shows open ports and has limited capability to identify vulnerabilities. ipconfig displays network configuration information about a system, whereas traceroute identifies the network path between two systems.

---

## Q98
**Question:** Which one of the following database concurrency issues occurs when one transaction reads information that was written to a database by a second transaction that never committed?

A. Lost update
B. SQL injection
C. Incorrect summary
D. Dirty read

**Correct Answer:** D

**Explanation:** Dirty reads occur when one transaction reads a value from a database that was written by another transaction that did not commit. Lost updates occur when one transaction writes a value to the database that overwrites a value needed by transactions that have earlier precedence, causing those transactions to read an incorrect value. Incorrect summaries occur when one transaction is using an aggregate function to summarize data stored in a database while a second transaction is making modifications to the database, causing the summary to include incorrect information. SQL injection is a web application security flaw, not a database concurrency problem.

---

## Q99
**Question:** What type of virus works by altering the system boot process to redirect the BIOS or UEFI firmware to load malware before the operating system loads?

A. File infector
B. MBR
C. Polymorphic
D. Service injection

**Correct Answer:** B

**Explanation:** A master boot record (MBR) virus redirects the boot process to load malware during the operating system loading process. File infector viruses infect one or more normal files stored on the system. Polymorphic viruses alter themselves to avoid detection. Service injection viruses compromise trusted components of the operating system.

---

## Q100
**Question:** What type of virus is characterized by the use of two or more different propagation mechanisms to improve its likelihood of spreading between systems?

A. Stealth virus
B. Polymorphic virus
C. Multipartite virus
D. Encrypted virus

**Correct Answer:** C

**Explanation:** Multipartite viruses use multiple propagation mechanisms to spread between systems. This improves their likelihood of successfully infecting a system because it provides alternative infection mechanisms that may be successful against systems that are not vulnerable to the primary infection mechanism.

---

## Q101
**Question:** What root security issue causes the following issues?

- Cross-site scripting
- SQL injection
- Buffer overflows
- Cross-site request forgery

A. Lack of API security
B. Improper error handling
C. Improper or missing input validation
D. Source code design issues

**Correct Answer:** C

**Explanation:** Each of these problems is caused by improper or missing input validation and can be resolved by handling inputs properly. In many cases, this can be done using libraries or methods already built into the language or framework that the developer is using.

---

## Q103
**Question:** Kathleen is reviewing the Ruby code shown here. What security technique is this code using?

```
insert_new_user = db.prepare "INSERT INTO users (name, userid, gender,
usertype) VALUES (?, ? ,?,?)"
insert_new_user.execute 'davids', '194567', 'male', 'admin'
```

A. Parameterization
B. Typecasting
C. Gem cutting
D. Stored procedures

**Correct Answer:** A

**Explanation:** This code is an example of parameterization, which can help avoid SQL injection. Note that each parameter has a placeholder, which is then passed to the query.

---

## Q104
**Question:** Susan provides a public RESTful API for her organization's data but wants to limit its use to trusted partners. She intends to use API keys. What other recommendation would you give Susan to limit the potential abuse of the service?

A. Limit request rates
B. Force HTTP-only requests
C. Avoid tokens due to bandwidth constraints
D. Blacklist HTTP methods such as GET, POST, and PUT

**Correct Answer:** A

**Explanation:** Limiting request rates can prevent abuse of APIs like this one. The other suggestions are all poor recommendations. In general, requests should require HTTPS, tokens are used for security using tools like JSON web tokens (JWT), and HTTP methods may be restricted, but GET, POST, and PUT are some of the most common methods used for API access and are far more typically whitelisted.

---
