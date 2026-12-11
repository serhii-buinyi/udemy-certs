# Chapter 10: Practice Test 2 — Questions, Answers, Explanations

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition" — Chapter 10 questions (book pages 232-257) + Appendix answers (book pages 418-431).
Note: Questions that depend on an embedded image (e.g. a diagram or screenshot) are skipped per instruction and listed at the end.

---

## Q1
**Question:** James is building a disaster recovery plan for his organization and would like to determine the amount of acceptable data loss after an outage. What variable is James determining?

A. SLA
B. RTO
C. MTD
D. RPO

**Correct Answer:** D

**Explanation:** The recovery point objective (RPO) identifies the maximum amount of data, measured in time, that may be lost during a recovery effort. The recovery time objective (RTO) is the amount of time expected to return an IT service or component to operation after a failure. The maximum tolerable downtime (MTD) is the longest amount of time that an IT service or component may be unavailable without causing serious damage to the organization. Service level agreements (SLAs) are written contracts that document service expectations.

---

## Q2
**Question:** Fred needs to deploy a network device that can connect his network to other networks while controlling traffic on his network. What type of device is Fred's best choice?

A. A switch
B. A bridge
C. A gateway
D. A router

**Correct Answer:** D

**Explanation:** Fred should choose a router. Routers are designed to control traffic on a network while connecting to other similar networks. If the networks are very different, a bridge can help connect them. Gateways are used to connect to networks that use other protocols by transforming traffic to the appropriate protocol or format as it passes through them. Switches are often used to create broadcast domains and to connect endpoint systems or other devices.

---

## Q3
**Question:** Alex is preparing to solicit bids for a penetration test of his company's network and systems. He wants to maximize the effectiveness of the testing rather than the realism of the test. What type of penetration test should he require in his bidding process?

A. Black box
B. Crystal box
C. Gray box
D. Zero box

**Correct Answer:** B

**Explanation:** Crystal box penetration testing, which is also sometimes called white box penetration testing, provides the tester with information about networks, systems, and configurations, allowing highly effective testing. It doesn’t simulate an actual attack like black and gray box testing can and thus does not have the same realism, and it can lead to attacks succeeding that would fail in a zero- or limited-knowledge attack.

---

## Q4
**Question:** Application banner information is typically recorded during what penetration testing phase?

A. Planning
B. Attack
C. Reporting
D. Discovery

**Correct Answer:** D

**Explanation:** The discovery phase includes activities like gathering IP addresses, network ranges, and hostnames, as well as gathering information about employees, locations, systems, and of course, the services those systems provide. Banner information is typically gathered as part of discovery to provide information about what version and type of service is being provided.

---

## Q5
**Question:** What is the default subnet mask for a Class B network?

A. 255.0.0.0
B. 255.255.0.0
C. 255.254.0.0
D. 255.255.255.0

**Correct Answer:** B

**Explanation:** A class B network holds 2^16 systems, and its default network mask is 255.255.0.0.

---

## Q6
**Question:** Jim has been asked to individually identify devices that users are bringing to work as part of a new BYOD policy. The devices will not be joined to a central management system like Active Directory, but he still needs to uniquely identify the systems. Which of the following options will provide Jim with the best means of reliably identifying each unique device?

A. Record the MAC address of each system.
B. Require users to fill out a form to register each system.
C. Scan each system using a port scanner.
D. Use device fingerprinting via a web-based registration system.

**Correct Answer:** D

**Explanation:** Device fingerprinting via a web portal can require user authentication and can gather data like operating systems, versions, software information, and many other factors that can uniquely identify systems. Using an automated fingerprinting system is preferable to handling manual registration, and pairing user authentication with data gathering provides more detail than a port scan. MAC addresses can be spoofed, and systems may have more than one depending on how many network interfaces they have, which can make unique identification challenging.

---

## Q7
**Question:** David works in an organization that uses a formal data governance program. He is consulting with an employee working on a project that created an entirely new class of data and wants to work with the appropriate individual to assign a classification level to that information. Who is responsible for the assignment of information to a classification level?

A. Data creator
B. Data owner
C. CISO
D. Data custodian

**Correct Answer:** B

**Explanation:** The data owner is normally responsible for classifying information at an appropriate level. This role is typically filled by a senior manager or director, who then delegates operational responsibility to a data custodian.

---

## Q8
**Question:** What type of inbound packet is characteristic of a ping flood attack?

A. ICMP echo request
B. ICMP echo reply
C. ICMP destination unreachable
D. ICMP route changed

**Correct Answer:** A

**Explanation:** The ping flood attack sends echo requests at a targeted system. These pings use inbound ICMP echo request packets, causing the system to respond with an outbound ICMP echo reply.

---

## Q9
**Question:** Gabe is concerned about the security of passwords used as a cornerstone of his organization's information security program. Which one of the following controls would provide the greatest improvement in Gabe's ability to authenticate users?

A. More complex passwords
B. User education against social engineering
C. Multifactor authentication
D. Addition of security questions based on personal knowledge

**Correct Answer:** C

**Explanation:** While all of the listed controls would improve authentication security, most simply strengthen the use of knowledge-based authentication. The best way to improve the authentication process would be to add a factor not based on knowledge through the use of multifactor authentication. This may include the use of biometric controls or token-based authentication.

---

## Q10
**Question:** The separation of network infrastructure from the control layer, combined with the ability to centrally program a network design in a vendor-neutral, standards-based implementation, is an example of what important concept?

A. MPLS, a way to replace long network addresses with shorter labels and support a wide range of protocols
B. FCoE, a converged protocol that allows common applications over Ethernet
C. SDN, a converged protocol that allows network virtualization
D. CDN, a converged protocol that makes common network designs accessible

**Correct Answer:** C

**Explanation:** Software-defined networking (SDN) is a converged protocol that allows virtualization concepts and practices to be applied to networks. MPLS handles a wide range of protocols like ATM, DSL, and others, but isn’t intended to provide the centralization capabilities that SDN does. Content Distribution Network (CDN) is not a converged protocol, and FCoE is Fibre Channel over Ethernet, a converged protocol for storage.

---

## Q11
**Question:** Susan is preparing to decommission her organization's archival DVD-ROMs that contain Top Secret data. How should she ensure that the data cannot be exposed?

A. Degauss
B. Zero wipe
C. Pulverize
D. Secure erase

**Correct Answer:** C

**Explanation:** The best way to ensure that data on DVDs is fully gone is to destroy them, and pulverizing DVDs is an appropriate means of destruction. DVD-ROMs are write-only media, meaning that secure erase and zero wipes won’t work. Degaussing only works on magnetic media and cannot guarantee that there will be zero data remanence.

---

## Q12
**Question:** What is the final stage of the Software Capability Maturity Model (SW-CMM)?

A. Repeatable
B. Defined
C. Managed
D. Optimizing

**Correct Answer:** D

**Explanation:** The five stages of the SW-CMM are, in order, Initial, Repeatable, Defined, Managed, and Optimizing. In the Optimizing stage, a process of continuous improvement occurs.

---

## Q13
**Question:** Angie is configuring egress monitoring on her network to provide added security. Which one of the following packet types should Angie allow to leave the network headed for the Internet?

A. Packets with a source address from Angie's public IP address block
B. Packets with a destination address from Angie's public IP address block
C. Packets with a source address outside Angie's address block
D. Packets with a source address from Angie's private address block

**Correct Answer:** A

**Explanation:** All packets leaving Angie’s network should have a source address from her public IP address block. Packets with a destination address from Angie’s network should not be leaving the network. Packets with source addresses from other networks are likely spoofed and should be blocked by egress filters. Packets with private IP addresses as sources or destinations should never be routed onto the Internet.

---

## Q14
**Question:** Matt is conducting a penetration test against a Linux server and successfully gained access to an administrative account. He would now like to obtain the password hashes for use in a brute-force attack. Where is he likely to find the hashes, assuming the system is configured to modern security standards?

A. /etc/passwd
B. /etc/hash
C. /etc/secure
D. /etc/shadow

**Correct Answer:** D

**Explanation:** Security best practices dictate the use of shadowed password files that move the password hashes from the widely accessible /etc/passwd file to the more restricted /etc/shadow file.

---

## Q15
**Question:** Theresa is implementing a new access control system and wants to ensure that developers do not have the ability to move code from development systems into the production environment. What information security principle is she most directly enforcing?

A. Separation of duties
B. Two-person control
C. Least privilege
D. Job rotation

**Correct Answer:** A

**Explanation:** While developers may feel like they have a business need to be able to move code into production, the principle of separation of duties dictates that they should not have the ability to both write code and place it on a production server. The deployment of code is often performed by change management staff.

---

## Q16
**Question:** Which one of the following tools may be used to achieve the goal of nonrepudiation?

A. Digital signature
B. Symmetric encryption
C. Firewall
D. IDS

**Correct Answer:** A

**Explanation:** Applying a digital signature to a message allows the sender to achieve the goal of nonrepudiation. This allows the recipient of a message to prove to a third party that the message came from the purported sender. Symmetric encryption does not support nonrepudiation. Firewalls and IDS are network security tools that are not used to provide nonrepudiation.

---

## Q17
**Question:** In this diagram of the TCP three-way handshake, what should system A send to system B in step 3? (Diagram shows: Step 1, System A sends a packet to System B; Step 2, System B sends a packet back to System A; Step 3, System A sends a packet to System B.)

A. ACK
B. SYN
C. FIN
D. RST

**Correct Answer:** A

**Explanation:** System A should send an ACK to end the three-way handshake. The TCP three-way handshake is SYN, SYN/ACK, ACK.

---

## Q18
**Question:** What RADIUS alternative is commonly used for Cisco network gear and supports two-factor authentication?

A. RADIUS+
B. TACACS+
C. XTACACS
D. Kerberos

**Correct Answer:** B

**Explanation:** TACACS+ is the most modern version of TACACS, the Terminal Access Controller Access-Control System. It is a Cisco proprietary protocol with added features beyond what RADIUS provides, meaning it is commonly used on Cisco networks. XTACACS is an earlier version, Kerberos is a network authentication protocol rather than a remote user authentication protocol, and RADIUS+ is a made-up term.

---

## Q19
**Question:** What two types of attacks are VoIP call managers and VoIP phones most likely to be susceptible to?

A. DoS and malware
B. Worms and Trojans
C. DoS and host OS attacks
D. Host OS attacks and buffer overflows

**Correct Answer:** C

**Explanation:** Call managers and VoIP phones can be thought of as servers or appliances and embedded or network devices. That means that the most likely threats that they will face are denial of service (DoS) attacks and attacks against the host operating system. Malware and Trojans are less likely to be effective against a server or embedded system that doesn’t browse the Internet or exchange data files; buffer overflows are usually aimed at specific applications or services.

---

## Q20
**Question:** Vivian works for a chain of retail stores and would like to use a software product that restricts the software used on point-of-sale terminals to those packages on a preapproved list. What approach should Vivian use?

A. Antivirus
B. Heuristic
C. Whitelist
D. Blacklist

**Correct Answer:** C

**Explanation:** The blacklist approach to application control blocks certain prohibited packages but allows the installation of other software on systems. The whitelist approach uses the reverse philosophy and only allows approved software. Antivirus software would only detect the installation of malicious software after the fact. Heuristic detection is a variant of antivirus software.

---

**Scenario for Q21–23:** Hunter is the facilities manager for DataTech, a large data center management firm. He is evaluating the installation of a flood prevention system at one of DataTech's facilities. The facility and contents are valued at $100 million. Installing the new flood prevention system would cost $10 million. Hunter consulted with flood experts and determined that the facility lies within a 200-year flood plain and that, if a flood occurred, it would likely cause $20 million in damage to the facility.

---

## Q21
**Question:** (DataTech scenario) Based on the information in this scenario, what is the exposure factor for the effect of a flood on DataTech's data center?

A. 2%
B. 20%
C. 100%
D. 200%

**Correct Answer:** B

**Explanation:** The exposure factor is the percentage of the facility that risk managers expect will be damaged if a risk materializes. It is calculated by dividing the amount of damage by the asset value. In this case, that is $20 million in damage divided by the $100 million facility value, or 20%.

---

## Q22
**Question:** (DataTech scenario) Based on the information in this scenario, what is the annualized rate of occurrence for a flood at DataTech's data center?

A. 0.002
B. 0.005
C. 0.02
D. 0.05

**Correct Answer:** B

**Explanation:** The annualized rate of occurrence is the number of times each year that risk analysts expect a risk to happen in any given year. In this case, the analysts expect floods once every 200 years, or 0.005 times per year.

---

## Q23
**Question:** (DataTech scenario) Based on the information in this scenario, what is the annualized loss expectancy for a flood at DataTech's data center?

A. $40,000
B. $100,000
C. $400,000
D. $1,000,000

**Correct Answer:** B

**Explanation:** The annualized loss expectancy is calculated by multiplying the single loss expectancy (SLE) by the annualized rate of occurrence (ARO). In this case, the SLE is $20 million and the ARO is 0.005. Multiplying these numbers together gives you the ALE of $100,000.

---

## Q24
**Question:** Which accounts are typically assessed during an account management assessment?

A. A random sample
B. Highly privileged accounts
C. Recently generated accounts
D. Accounts that have existed for long periods of time

**Correct Answer:** B

**Explanation:** The most frequent target of account management reviews are highly privileged accounts, as they create the greatest risk. Random samples are the second most likely choice. Accounts that have existed for a longer period of time are more likely to have a problem due to privilege creep than recently created accounts, but neither of these choices is likely unless there is a specific organizational reason to choose them.

---

## Q25
**Question:** Cloud computing uses a shared responsibility model for security, where the vendor and customer each bear some responsibility for security. The division of responsibility depends upon the type of service used. Place the cloud service offerings listed here in order from the case where the customer bears the least responsibility to where the customer bears the most responsibility.

A. IaaS
B. SaaS
C. PaaS
D. TaaS

**Correct Answer:** B, C, A

**Explanation:** The cloud service offerings in order from the case where the customer bears the least responsibility to where the customer bears the most responsibility are B.   SaaS C.   PaaS A. IaaS In an infrastructure as a service (IaaS) cloud computing model, the customer retains responsibility for managing operating system and application security while the vendor manages security at the hypervisor level and below. In a platform as a service (PaaS) environment, the vendor takes on responsibility for the operating system, but the customer writes and configures any applications. In a software as a service (SaaS) environment, the vendor takes on responsibility for the development and implementation of the application while the customer merely configures security settings within the application. TaaS is not a cloud service model.

---

## Q26
**Question:** What type of error occurs when a valid subject using a biometric authenticator is not authenticated?

A. A Type 1 error
B. A Type 2 error
C. A Type 3 error
D. A Type 4 error

**Correct Answer:** A

**Explanation:** Type 1 errors occur when a valid subject is not authenticated. Type 2 errors occur when an invalid subject is incorrectly authenticated. Type 3 and Type 4 errors are not associated with biometric authentication.

---

## Q27
**Question:** Jackie is creating a database that contains the Customers table, shown here. She is designing a new table to contain Orders and plans to use the Company ID in that table to uniquely identify the customer associated with each order. What role does the Company ID field play in the Orders table?

Customers table (columns): Company ID, Company Name, Address, City, State, ZIP Code, Telephone, Sales Rep. Example rows: 1, Acme Widgets, 234 Main Street, Columbia, MD, 21040, (301) 555-1212, 14; 2, Abrams Consulting, 1024 Sample Street, Miami, FL, 33131, (305) 555-1995, 14; 3, Dome Widgets, 913 Sorin Street, South Bend, IN, 46556, (574) 555-5863, 26.

A. Primary key
B. Foreign key
C. Candidate key
D. Referential key

**Correct Answer:** B

**Explanation:** The Company ID is a field used to identify the corresponding record in another table. This makes it a foreign key. Each customer may place more than one order, making Company ID unsuitable for use as a primary or candidate key in this table. Referential keys are not a type of database key.

---

## Q28
**Question:** What three types of interfaces are typically tested during software testing?

A. Network, physical, and application interfaces
B. APIs, UIs, and physical interfaces
C. Network interfaces, APIs, and UIs
D. Application, programmatic, and user interfaces

**Correct Answer:** B

**Explanation:** Application programming interfaces (APIs), user interfaces (UIs), and physical interfaces are all tested during the software testing process. Network interfaces are not typically tested, and programmatic interfaces is another term for APIs.

---

## Q29
**Question:** George is assisting a prosecutor with a case against a hacker who attempted to break into the computer systems at George's company. He provides system logs to the prosecutor for use as evidence, but the prosecutor insists that George testify in court about how he gathered the logs. What rule of evidence requires George's testimony?

A. Testimonial evidence rule
B. Parol evidence rule
C. Best evidence rule
D. Hearsay rule

**Correct Answer:** D

**Explanation:** The hearsay rule says that a witness cannot testify about what someone else told them, except under very specific exceptions. The courts have applied the hearsay rule to include the concept that attorneys may not introduce logs into evidence unless they are authenticated by the system administrator. The best evidence rule states that copies of documents may not be submitted into evidence if the originals are available. The parol evidence rule states that if two parties enter into a written agreement, that written document is assumed to contain all of the terms of the agreement. Testimonial evidence is a type of evidence, not a rule of evidence.

---

## Q30
**Question:** Which of the following is not a valid use for key risk indicators?

A. Provide warnings before issues occur.
B. Provide real-time incident response information.
C. Provide historical views of past risks.
D. Provide insight into risk tolerance for the organization.

**Correct Answer:** B

**Explanation:** While key risk indicators can provide useful information for organizational planning and a deeper understanding of how organizations view risk, KRIs are not a great way to handle a real-time security response. Monitoring and detection systems like IPS, SIEM, and other tools are better suited to handling actual attacks.

---

## Q31
**Question:** Which one of the following malware types uses built-in propagation mechanisms that exploit system vulnerabilities to spread?

A. Trojan horse
B. Worm
C. Logic bomb
D. Virus

**Correct Answer:** B

**Explanation:** Worms have built-in propagation mechanisms that do not require user interaction, such as scanning for systems containing known vulnerabilities and then exploiting those vulnerabilities to gain access. Viruses and Trojan horses typically require user interaction to spread. Logic bombs do not spread from system to system but lie in wait until certain conditions are met, triggering the delivery of their payload.

---

## Q32
**Question:** Don's company is considering the use of an object-based storage system where data is placed in a vendor-managed storage environment through the use of API calls. What type of cloud computing service is in use?

A. IaaS
B. PaaS
C. CaaS
D. SaaS

**Correct Answer:** A

**Explanation:** In this scenario, the vendor is providing object-based storage, a core infrastructure service. Therefore, this is an example of infrastructure as a service (IaaS).

---

## Q33
**Question:** In what model of cloud computing do two or more organizations collaborate to build a shared cloud computing environment that is for their own use?

A. Public cloud
B. Private cloud
C. Community cloud
D. Shared cloud

**Correct Answer:** C

**Explanation:** In the community cloud computing model, two or more organizations pool their resources to create a cloud environment that they then share.

---

## Q34
**Question:** Which one of the following is not a principle of the Agile approach to software development?

A. The most efficient method of conveying information is electronic.
B. Working software is the primary measure of progress.
C. Simplicity is essential.
D. Businesspeople and developers must work together daily.

**Correct Answer:** A

**Explanation:** The Agile approach to software development states that working software is the primary measure of progress, that simplicity is essential, and that businesspeople and developers must work together daily. It also states that the most efficient method of conveying information is face-to-face, not electronic.

---

## Q35
**Question:** Harry is concerned that accountants within his organization will use data diddling attacks to cover up fraudulent activity in accounts that they normally access. Which one of the following controls would best defend against this type of attack?

A. Encryption
B. Access controls
C. Integrity verification
D. Firewalls

**Correct Answer:** C

**Explanation:** Encryption, access controls, and firewalls would not be effective in this example because the accountants have legitimate access to the data. Integrity verification software would protect against this attack by identifying unexpected changes in protected data.

---

## Q36
**Question:** What class of fire extinguisher is capable of fighting electrical fires?

A. Class A
B. Class B
C. Class C
D. Class D

**Correct Answer:** C

**Explanation:** Class C fire extinguishers use carbon dioxide or halon suppressants and are useful against electrical fires. Water-based extinguishers should never be used against electrical fires due to the risk of electrocution.

---

## Q37
**Question:** What important factor differentiates Frame Relay from X.25?

A. Frame Relay supports multiple PVCs over a single WAN carrier connection.
B. Frame Relay is a cell switching technology instead of a packet switching technology like X.25.
C. Frame Relay does not provide a Committed Information Rate (CIR).
D. Frame Relay only requires a DTE on the provider side.

**Correct Answer:** A

**Explanation:** Frame Relay supports multiple private virtual circuits (PVCs), unlike X.25. It is a packet switching technology that provides a Committed Information Rate, which is a minimum bandwidth guarantee provided by the service provider to customers. Finally, Frame Relay requires a DTE/DCE at each connection point, with the DTE providing access to the Frame Relay network, and a provider-supplied DCE that transmits the data over the network.

---

**Scenario for Q38-40:** These questions reference a table describing SOC report types: SOC 1 (Report Content: Internal controls for financial reporting; Audience: Users and auditors); SOC 2 (Report Content: Confidentiality, integrity, availability, security, and privacy controls; Audience: Auditors, regulators, management, partners, and others under NDA); SOC 3 (Report Content: Confidentiality, integrity, availability, security, and privacy controls; Audience: Publicly available, often used for a website seal).

---

## Q38
**Question:** (SOC report scenario) As they prepare to migrate their data center to an infrastructure as a service (IaaS) provider, Susan's company wants to understand the effectiveness of their new provider's security, integrity, and availability controls. What SOC report would provide them with the most detail, including input from the auditor on the effectiveness of controls at the IaaS provider?

A. SOC 1.
B. SOC 2.
C. SOC 3.
D. None of the SOC reports are suited to this, and they should request another form of report.

**Correct Answer:** B

**Explanation:** SOC 2 reports are released under NDA to select partners or customers and can provide detail on the controls and any issues they may have. A SOC 1 report would only provide financial control information, and a SOC 3 report provides less information since it is publicly available.

---

## Q39
**Question:** (SOC report scenario) Susan wants to ensure that the audit report that her organization requested includes input from an external auditor. What type of report should she request?

A. SOC 2, Type 1
B. SOC 3, Type 1
C. SOC 2, Type 2
D. SOC 3, Type 2

**Correct Answer:** C

**Explanation:** A SOC 2, Type 2 report includes information about a data center’s security, availability, processing integrity, confidentiality, and privacy, and includes an auditor’s opinion on the operational effectiveness of the controls. SOC 3 does not have types, and an SOC 2 Type 1 only requires the organization’s own attestation.

---

## Q40
**Question:** (SOC report scenario) When Susan requests a SOC 2 report, she receives a SAS 70 report. What issue should Susan raise?

A. SAS 70 does not include Type 2 reports, so control evaluation is only point in time.
B. SAS 70 has been replaced.
C. SAS 70 is a financial reporting standard and does not cover data centers.
D. SAS 70 only uses a 3-month period for testing.

**Correct Answer:** B

**Explanation:** SAS 70 was superseded in 2010 by the SSAE 16 standard with three SOC levels for reporting. SAS 70 included Type 2 reports, covered data centers, and used 6-month testing periods for Type 2 reports.

---

## Q41
**Question:** What two logical network topologies can be physically implemented as a star topology?

A. A bus and a mesh.
B. A ring and a mesh.
C. A bus and a ring.
D. It is not possible to implement other topologies as a star.

**Correct Answer:** C

**Explanation:** Both a logical bus and a logical ring can be implemented as a physical star. Ethernet is commonly deployed as a physical star but placing a switch as the center of a star, but Ethernet still operates as a bus. Similarly, Token Ring deployments using a multistation access unit (MAU) were deployed as physical stars, but operated as rings.

---

## Q42
**Question:** Bell-LaPadula is an example of what type of access control model?

A. DAC
B. RBAC
C. MAC
D. ABAC

**Correct Answer:** C

**Explanation:** Bell-LaPadula uses security labels on objects and clearances for subjects and is therefore a MAC model. It does not use discretionary, rule-based, role-based, or attribute-based access control.

---

## Q43
**Question:** Martha is the information security officer for a small college and is responsible for safeguarding the privacy of student records. What law most directly applies to her situation?

A. HIPAA
B. HITECH
C. COPPA
D. FERPA

**Correct Answer:** D

**Explanation:** The Family Educational Rights and Privacy Act (FERPA) protects the privacy of students in any educational institution that accepts any form of federal funding.

---

## Q44
**Question:** What US law mandates the protection of protected health information?

A. FERPA
B. SAFE Act
C. GLBA
D. HIPAA

**Correct Answer:** D

**Explanation:** The Health Insurance Portability and Accountability Act (HIPAA) mandates the protection of protected health information (PHI). The SAFE Act deals with mortgages, the Graham-Leach-Bliley Act (GLBA) covers financial institutions, and FERPA deals with student data.

---

## Q45
**Question:** Which one of the following techniques can an attacker use to exploit a TOC/TOU vulnerability?

A. File locking
B. Exception handling
C. Algorithmic complexity
D. Concurrency control

**Correct Answer:** C

**Explanation:** Attackers may use algorithmic complexity as a tool to exploit a TOC/TOU race condition. By varying the workload on the CPU, attackers may exploit the amount of time required to process requests and use that variance to effectively schedule the exploit’s execution. File locking, exception handling, and concurrency controls are all methods used to defend against TOC/TOU attacks.

---

## Q46
**Question:** Susan is configuring her network devices to use syslog. What should she set to ensure that she is notified about issues but does not receive normal operational issue messages?

A. The facility code
B. The log priority
C. The security level
D. The severity level

**Correct Answer:** D

**Explanation:** Implementations of syslog vary, but most provide a setting for severity level, allowing configuration of a value that determines what messages are sent. Typical severity levels include debug, informational, notice, warning, error, critical, alert, and emergency. The facility code is also supported by syslog, but is associated with which services are being logged. Security level and log priority are not typical syslog settings.

---

## Q47
**Question:** What RAID level is also known as disk mirroring?

A. RAID 0
B. RAID 1
C. RAID 3
D. RAID 5

**Correct Answer:** B

**Explanation:** In RAID 1, also known as disk mirroring, systems contain two physical disks. Each disk contains copies of the same data, and either one may be used in the event the other disk fails.

---

## Q48
**Question:** What type of firewall uses multiple proxy servers that filter traffic based on analysis of the protocols used for each service?

A. A static packet filtering firewall
B. An application-level gateway firewall
C. A circuit-level gateway firewall
D. A stateful inspection firewall

**Correct Answer:** B

**Explanation:** An application-level gateway firewall uses proxies for each service it filters. Each proxy is designed to analyze traffic for its specific traffic type, allowing it to better understand valid traffic and to prevent attacks. Static packet filters and circuit-level gateways simply look at the source, destination, and ports in use, whereas a stateful packet inspection firewall can track the status of communication and allow or deny traffic based on that understanding.

---

## Q49
**Question:** Surveys, interviews, and audits are all examples of ways to measure what important part of an organization's security posture?

A. Code quality
B. Service vulnerabilities
C. Awareness
D. Attack surface

**Correct Answer:** C

**Explanation:** Interviews, surveys, and audits are all useful for assessing awareness. Code quality is best judged by code review, service vulnerabilities are tested using vulnerability scanners and related tools, and the attack surface of an organization requires both technical and administrative review.

---

## Q50
**Question:** Tom is the general counsel for an Internet service provider, and he recently received notice of a lawsuit against the firm because of copyrighted content illegally transmitted over the provider's circuits by a customer. What law protects Tom's company in this case?

A. Computer Fraud and Abuse Act
B. Digital Millennium Copyright Act
C. Wiretap Act
D. Copyright Code

**Correct Answer:** B

**Explanation:** The Digital Millennium Copyright Act extends common carrier protection to Internet service providers, who are not liable for the “transitory activities” of their customers.

---

## Q51
**Question:** A Type 2 authentication factor that generates dynamic passwords based on a time- or algorithm-based system is what type of authenticator?

A. A PIV
B. A smart card
C. A token
D. A CAC

**Correct Answer:** C

**Explanation:** Tokens are hardware devices (something you have) that generate a onetime password based on time or an algorithm. They are typically combined with another factor like a password to authenticate users. CAC and PIV cards are US government–issued smartcards.

---

## Q52
**Question:** Fred's new employer has hired him for a position with access to their trade secrets and confidential internal data. What legal tool should they use to help protect their data if he chooses to leave to work at a competitor?

A. A stop-loss order
B. An NDA
C. An AUP
D. Encryption

**Correct Answer:** B

**Explanation:** A nondisclosure agreement (NDA) is a legal agreement between two parties that specifies what data they will not disclose. NDAs are common in industries that have sensitive or trade secret information they do not want employees to take to new jobs. Encryption would only help in transit or at rest, and Fred will likely have access to the data in unencrypted form as part of his job. An AUP is an acceptable use policy, and a stop-loss order is used on the stock market.

---

## Q53
**Question:** Which one of the following computing models allows the execution of multiple processes on a single processor by having the operating system switch between them without requiring modification to the applications?

A. Multitasking
B. Multiprocessing
C. Multiprogramming
D. Multithreading

**Correct Answer:** A

**Explanation:** Multitasking handles multiple processes on a single processor by switching between them using the operating system. Multiprocessing uses multiple processors to perform multiple processes simultaneously. Multiprogramming requires modifications to the underlying applications. Multithreading runs multiple threads within a single process.

---

## Q54
**Question:** How many possible keys exist when using a cryptographic algorithm that has an 8-bit binary encryption key?

A. 16
B. 128
C. 256
D. 512

**Correct Answer:** C

**Explanation:** Binary keyspaces contain a number of keys equal to 2 raised to the power of the number of bits. Two to the eighth power is 256, so an 8-bit keyspace contains 256 possible keys.

---

## Q55
**Question:** What activity is being performed when you apply security controls based on the specific needs of the IT system that they will be applied to?

A. Standardizing
B. Baselining
C. Scoping
D. Tailoring

**Correct Answer:** C

**Explanation:** Scoping is the process of reviewing and selecting security controls based on the system that they will be applied to. Tailoring is the process of matching a list of security controls to the mission of an organization. Baselines are used as a base set of security controls, often from a third-party organization that creates them. Standardization isn’t a relevant term here.

---

## Q56
**Question:** During what phase of the electronic discovery process does an organization perform a rough cut of the information gathered to discard irrelevant information?

A. Preservation
B. Identification
C. Collection
D. Processing

**Correct Answer:** D

**Explanation:** During the preservation phase, the organization ensures that information related to the matter at hand is protected against intentional or unintentional alteration or deletion. The identification phase locates relevant information but does not preserve it. The collection phase occurs after preservation and gathers responsive information. The processing phase performs a rough cut of the collected information for relevance.

---

## Q57
**Question:** Ben's job is to ensure that data is labeled with the appropriate sensitivity label. Since Ben works for the US government, he has to apply the labels Unclassified, Confidential, Secret, and Top Secret to systems and media. If Ben is asked to label a system that handles Secret, Confidential, and Unclassified information, how should he label it?

A. Mixed classification
B. Confidential
C. Top Secret
D. Secret

**Correct Answer:** D

**Explanation:** Systems and media should be labeled with the highest level of sensitivity that they store or handle. In this case, based on the US government classification scheme, the highest classification level in use on the system is Secret. Mixed classification provides no useful information about the level, whereas Top Secret and Confidential are too high and too low, respectively.

---

## Q58
**Question:** Susan has discovered that the smart card-based locks used to keep the facility she works at secure are not effective because staff members are propping the doors open. She places signs on the doors reminding staff that leaving the door open creates a security issue, and she adds alarms that will sound if the doors are left open for more than five minutes. What type of controls has she put into place?

A. Physical
B. Administrative
C. Compensation
D. Recovery

**Correct Answer:** C

**Explanation:** She has placed compensation controls in place. Compensation controls are used when controls like the locks in this example are not sufficient. While the alarm is a physical control, the signs she posted are not. Similarly, the alarms are not administrative controls. None of these controls help to recover from an issue and are thus not recovery controls.

---

## Q59
**Question:** Ben is concerned about password cracking attacks against his system. He would like to implement controls that prevent an attacker who has obtained those hashes from easily cracking them. What two controls would best meet this objective?

A. Longer passwords and salting
B. Over-the-wire encryption and use of SHA1 instead of MD5
C. Salting and use of MD5
D. Using shadow passwords and salting

**Correct Answer:** A

**Explanation:** Rainbow tables rely on being able to use databases of precomputed hashes to quickly search for matches to known hashes acquired by an attacker. Making passwords longer can greatly increase the size of the rainbow table required to find the matching hash, and adding a salt to the password will make it nearly impossible for the attacker to generate a table that will match unless they can acquire the salt value. MD5 and SHA1 are both poor choices for password hashing compared to modern password hashes, which are designed to make hashing easy and recovery difficult. Rainbow tables are often used against lists of hashes acquired by attacks rather than over-the-wire attacks, so over-the-wire encryption is not particularly useful here. Shadow passwords simply make the traditionally world-readable list of password hashes on Unix and Linux systems available in a location readable only by root. This doesn’t prevent a rainbow table attack once the hashes are obtained.

---

## Q60
**Question:** Which group is best suited to evaluate and report on the effectiveness of administrative controls an organization has put in place to a third party?

A. Internal auditors
B. Penetration testers
C. External auditors
D. Employees who design, implement, and monitor the controls

**Correct Answer:** C

**Explanation:** External auditors can provide an unbiased and impartial view of an organization’s controls to third parties. Internal auditors are useful when reporting to senior management of the organization but are typically not asked to report to third parties. Penetration tests test technical controls but are not as well suited to testing many administrative controls. The employees who build and maintain controls are more likely to bring a bias to the testing of those controls and should not be asked to report on them to third parties.

---

## Q61
**Question:** Renee is using encryption to safeguard sensitive business secrets when in transit over the Internet. What risk metric is she attempting to lower?

A. Likelihood
B. RTO
C. MTO
D. Impact

**Correct Answer:** A

**Explanation:** Using encryption reduces risk by lowering the likelihood that an eavesdropper will be able to gain access to sensitive information.

---

## Q62
**Question:** As part of hiring a new employee, Kathleen's identity management team creates a new user object and ensures that the user object is available in the directories and systems where it is needed. What is this process called?

A. Registration
B. Provisioning
C. Population
D. Authenticator loading

**Correct Answer:** B

**Explanation:** Provisioning includes the creation, maintenance, and removal of user objects from applications, systems, and directories. Registration occurs when users are enrolled in a biometric system; population and authenticator loading are not common industry terms.

---

## Q63
**Question:** Ricky would like to access a remote file server through a VPN connection. He begins this process by connecting to the VPN and attempting to log in. Applying the subject/object model to this request, what is the subject of Ricky's login attempt?

A. Ricky
B. VPN
C. Remote file server
D. Files contained on the remote server

**Correct Answer:** A

**Explanation:** In the subject/object model of access control, the user or process making the request for a resource is the subject of that request. In this example, Ricky is requesting access to the VPN (the object of the request) and is, therefore, the subject.

---

## Q64
**Question:** Alice is designing a cryptosystem for use by six users and would like to use a symmetric encryption algorithm. She wants any two users to be able to communicate with each other without worrying about eavesdropping by a third user. How many symmetric encryption keys will she need to generate?

A. 6
B. 12
C. 15
D. 30

**Correct Answer:** C

**Explanation:** The formula for determining the number of encryption keys required by a symmetric algorithm is ((n*(n − 1))/2). With six users, you will need ((6*5)/2), or 15 keys.

---

## Q65
**Question:** Which one of the following intellectual property protection mechanisms has the shortest duration?

A. Copyright
B. Patent
C. Trademark
D. Trade secret

**Correct Answer:** B

**Explanation:** Patents have the shortest duration of the techniques listed: 20 years. Copyrights last for 70 years beyond the death of the author. Trademarks are renewable indefinitely and trade secrets are protected as long as they remain secret.

---

## Q66
**Question:** Gordon is developing a business continuity plan for a manufacturing company's IT operations. The company is located in North Dakota and currently evaluating the risk of earthquake. They choose to pursue a risk acceptance strategy. Which one of the following actions is consistent with that strategy?

A. Purchasing earthquake insurance
B. Relocating the data center to a safer area
C. Documenting the decision-making process
D. Reengineering the facility to withstand the shock of an earthquake

**Correct Answer:** C

**Explanation:** In a risk acceptance strategy, the organization chooses to take no action other than documenting the risk. Purchasing insurance would be an example of risk transference. Relocating the data center would be risk avoidance. Reengineering the facility is an example of a risk mitigation strategy.

---

## Q67
**Question:** Carol would like to implement a control that protects her organization from the momentary loss of power to the data center. Which control is most appropriate for her needs?

A. Redundant servers
B. RAID
C. UPS
D. Generator

**Correct Answer:** C

**Explanation:** Uninterruptible power supplies (UPSs) provide immediate, battery-driven power for a short period of time to cover momentary losses of power. Generators are capable of providing backup power for a sustained period of time in the event of a power loss, but they take time to activate. RAID and redundant servers are high-availability controls but do not cover power loss scenarios.

---

## Q68
**Question:** Ben has encountered problems with users in his organization reusing passwords, despite a requirement that they change passwords every 30 days. What type of password setting should Ben employ to help prevent this issue?

A. Longer minimum age
B. Increased password complexity
C. Implement password history
D. Implement password length requirements

**Correct Answer:** C

**Explanation:** Password histories retain a list of previous passwords, preferably a list of salted hashes for previous passwords, to ensure that users don’t reuse their previous passwords. Longer minimum age can help prevent users from changing their passwords and then changing them back but won’t prevent a determined user from eventually getting their old password back. Length requirements and complexity requirements tend to drive users to reuse passwords if they’re not paired with tools like single sign-on, password storage systems, or other tools that decrease the difficulty of password management.

---

## Q69
**Question:** Chris is conducting a risk assessment for his organization and has determined the amount of damage that a single flood could be expected to cause to his facilities. What metric has Chris identified?

A. ALE
B. SLE
C. ARO
D. AV

**Correct Answer:** B

**Explanation:** The Single Loss Expectancy (SLE) is the amount of damage that a risk is expected to cause each time that it occurs.

---

## Q70
**Question:** The removal of a hard drive from a PC before it is retired and sold as surplus is an example of what type of action?

A. Purging
B. Sanitization
C. Degaussing
D. Destruction

**Correct Answer:** B

**Explanation:** Sanitization includes steps like removing the hard drive and other local storage from PCs before they are sold as surplus. Degaussing uses magnetic fields to wipe media; purging is an intense form of clearing used to ensure that data is removed and unrecoverable from media; and removing does not necessarily imply destruction of the drive.

---

## Q71
**Question:** During which phase of the incident response process would an organization determine whether it is required to notify law enforcement officials or other regulators of the incident?

A. Detection
B. Recovery
C. Remediation
D. Reporting

**Correct Answer:** D

**Explanation:** During the Reporting phase, incident responders assess their obligations under laws and regulations to report the incident to government agencies and other regulators.

---

## Q72
**Question:** What OASIS standard markup language is used to generate provisioning requests both within organizations and with third parties?

A. SAML
B. SPML
C. XACML
D. SOA

**Correct Answer:** B

**Explanation:** Service Provisioning Markup Language (SPML) is an OASIS developed markup language designed to provide service, user, and resource provisioning between organizations. Security Assertion Markup Language (SAML) is used to exchange user authentication and authorization data. Extensible Access Control Markup Language (XACML) is used to describe access controls. Service-oriented architecture (SOA) is not a markup language.

---

## Q73
**Question:** Michelle is in charge of her organization's mobile device management efforts and handles lost and stolen devices. Which of the following recommendations will provide the most assurance to her organization that data will not be lost if a device is stolen?

A. Mandatory passcodes and application management
B. Full device encryption and mandatory passcodes
C. Remote wipe and GPS tracking
D. Enabling GPS tracking and full device encryption

**Correct Answer:** B

**Explanation:** While full device encryption doesn’t guarantee that data cannot be accessed, it provides Michelle’s best option for preventing data from being lost with a stolen device when paired with a passcode. Mandatory passcodes and application management can help prevent application-based attacks and unwanted access to devices, but won’t keep the data secure if the device is lost. Remote wipe and GPS location is useful if the thief allows the device to connect to a cellular or Wi-Fi network. Unfortunately, many modern thieves immediately take steps to ensure that the device will not be trackable or allowed to connect to a network before they capture data or wipe the device for resale.

---

## Q74
**Question:** Susan's SMTP server does not authenticate senders before accepting and relaying email. What is this security configuration issue known as?

A. An email gateway
B. An SMTP relay
C. An X.400-compliant gateway
D. An open relay

**Correct Answer:** D

**Explanation:** SMTP servers that don’t authenticate users before relaying their messages are known as open relays. Open relays that are Internet exposed are typically quickly exploited to send email for spammers.

---

**Scenario for Q75–77:** The large business that Jack works for has been using noncentralized logging for years. They have recently started to implement centralized logging, however, and as they reviewed logs, they discovered a breach that appeared to have involved a malicious insider.

---

## Q75
**Question:** (Jack's organization scenario) When the breach was discovered and the logs were reviewed, it was discovered that the attacker had purged the logs on the system that they compromised. How can this be prevented in the future?

A. Encrypt local logs
B. Require administrative access to change logs
C. Enable log rotation
D. Send logs to a bastion host

**Correct Answer:** D

**Explanation:** Sending logs to a secure log server, sometimes called a bastion host, is the most effective way to ensure that logs survive a breach. Encrypting local logs won’t stop an attacker from deleting them, and requiring administrative access won’t stop attackers who have breached a machine and acquired escalated privileges. Log rotation archives logs based on time or file size, and can also purge logs after a threshold is hit. Rotation won’t prevent an attacker from purging logs.

---

## Q76
**Question:** (Jack's organization scenario) How can Jack detect issues like this using his organization's new centralized logging?

A. Deploy and use an IDS
B. Send logs to a central logging server
C. Deploy and use a SIEM
D. Use syslog

**Correct Answer:** C

**Explanation:** A Security Information and Event Management (SIEM) tool is designed to provide automated analysis and monitoring of logs and security events. A SIEM tool that receives access to logs can help detect and alert on events like logs being purged or other breach indicators. An IDS can help detect intrusions, but IDSs are not typically designed to handle central logs. A central logging server can receive and store logs but won’t help with analysis without taking additional actions. Syslog is simply a log format.

---

## Q77
**Question:** (Jack's organization scenario) How can Jack best ensure accountability for actions taken on systems in his environment?

A. Log review and require digital signatures for each log.
B. Require authentication for all actions taken and capture logs centrally.
C. Log the use of administrative credentials and encrypt log data in transit.
D. Require authorization and capture logs centrally.

**Correct Answer:** B

**Explanation:** Requiring authentication can help provide accountability by ensuring that any action taken can be tracked back to a specific user. Storing logs centrally ensures that users can’t erase the evidence of actions that they have taken. Log review can be useful when identifying issues, but digital signatures are not a typical part of a logging environment. Logging the use of administrative credentials helps for those users but won’t cover all users, and encrypting the logs doesn’t help with accountability. Authorization helps, but being able to specifically identify users through authentication is more important.

---

## Q78
**Question:** Ed's organization has 5 IP addresses allocated to them by their ISP but needs to connect over 100 computers and network devices to the Internet. What technology can he use to connect his entire network via the limited set of IP addresses he can use?

A. IPsec
B. PAT
C. SDN
D. IPX

**Correct Answer:** B

**Explanation:** Port Address Translation (PAT) is used to allow a network to use any IP address set inside without causing a conflict with the public Internet. PAT is often confused with Network Address Translation (NAT), which maps one internal address to one external address. IPsec is a security protocol suite, software-defined networking (SDN) is a method of defining networks programmatically, and IPX is a non-IP network protocol.

---

## Q79
**Question:** What type of attack would the following precautions help prevent? Requesting proof of identity; Requiring callback authorizations on voice-only requests; Not changing passwords via voice communications.

A. DoS attacks
B. Worms
C. Social engineering
D. Shoulder surfing

**Correct Answer:** C

**Explanation:** Each of the precautions listed helps to prevent social engineering by helping prevent exploitation of trust. Avoiding voice-only communications is particularly important, since establishing identity over the phone is difficult. The other listed attacks would not be prevented by these techniques.

---

## Q80
**Question:** Fred's organization needs to use a non-IP protocol on their VPN. Which of the common VPN protocols should he select to natively handle non-IP protocols?

A. PPTP
B. L2F
C. L2TP
D. IPsec

**Correct Answer:** C

**Explanation:** L2TP is the only one of the four common VPN protocols that can natively support non-IP protocols. PPTP, L2F, and IPsec are all IP-only protocols.

---

## Q81
**Question:** Residual data is another term for what type of data left after attempts have been made to erase it?

A. Leftover data
B. MBR
C. Bitrot
D. Remnant data

**Correct Answer:** D

**Explanation:** Remnant data is data that is left after attempts have been made to remove or erase it. Bitrot is a term used to describe aging media that decays over time. MBR is the master boot record, a boot sector found on hard drives and other media. Leftover data is not an industry term.

---

## Q82
**Question:** Which one of the following disaster recovery test types involves the actual activation of the disaster recovery facility?

A. Simulation test
B. Tabletop exercise
C. Parallel test
D. Checklist review

**Correct Answer:** C

**Explanation:** During a parallel test, the team activates the disaster recovery site for testing but the primary site remains operational. A simulation test involves a roleplay of a prepared scenario overseen by a moderator. Responses are assessed to help improve the organization’s response process. The checklist review is the least disruptive type of disaster recovery test. During a checklist review, team members each review the contents of their disaster recovery checklists on their own and suggest any necessary changes. During a tabletop exercise, team members come together and walk through a scenario without making any changes to information systems.

---

## Q83
**Question:** What access control system lets owners decide who has access to the objects they own?

A. Role-based access control
B. Task-based access control
C. Discretionary access control
D. Rule-based access control

**Correct Answer:** C

**Explanation:** Discretionary access control gives owners the right to decide who has access to the objects they own. Role-based access control uses administrators to make that decision for roles or groups of people with a role, task-based access control uses lists of tasks for each user, and rule-based access control applies a set of rules to all subjects.

---

## Q84
**Question:** Using a trusted channel and link encryption are both ways to prevent what type of access control attack?

A. Brute force
B. Spoofed login screens
C. Man-in-the-middle attacks
D. Dictionary attacks

**Correct Answer:** C

**Explanation:** Trusted paths that secure network traffic from capture and link encryption are both ways to help prevent man-in-the-middle attacks. Brute-force and dictionary attacks can both be prevented using back-off algorithms that slow down repeated attacks. Log analysis tools can also create dynamic firewall rules, or an IPS can block attacks like these in real time. Spoofed login screens can be difficult to prevent, although user awareness training can help.

---

## Q85
**Question:** Which one of the following is not one of the canons of the (ISC)² Code of Ethics?

A. Protect society, the common good, necessary public trust and confidence, and the infrastructure.
B. Act honorably, honestly, justly, responsibly, and legally.
C. Provide diligent and competent service to principals.
D. Maintain competent records of all investigations and assessments.

**Correct Answer:** D

**Explanation:** The four canons of the (ISC)2 code of ethics are to protect society, the common good, necessary public trust and confidence, and the infrastructure; act honorably, honestly, justly, responsibly, and legally; provide diligent and competent service to principals; and advance and protect the profession.

---

## Q86
**Question:** Which one of the following components should be included in an organization's emergency response guidelines?

A. Immediate response procedures
B. Long-term business continuity protocols
C. Activation procedures for the organization's cold sites
D. Contact information for ordering equipment

**Correct Answer:** A

**Explanation:** The emergency response guidelines should include the immediate steps an organization should follow in response to an emergency situation. These include immediate response procedures, a list of individuals who should be notified of the emergency, and secondary response procedures for first responders. They do not include long-term actions such as activating business continuity protocols, ordering equipment, or activating DR sites.

---

## Q87
**Question:** Ben is working on integrating a federated identity management system and needs to exchange authentication and authorization information for browser-based single sign-on. What technology is his best option?

A. HTML
B. XACML
C. SAML
D. SPML

**Correct Answer:** C

**Explanation:** Security Assertion Markup Language (SAML) is the best choice for providing authentication and authorization information, particularly for browser-based SSO. HTML is primarily used for web pages, SPML is used to exchange user information for SSO, and XACML is used for access control policy markup.

---

## Q88
**Question:** What is the minimum interval at which an organization should conduct business continuity plan refresher training for those with specific business continuity roles?

A. Weekly
B. Monthly
C. Semiannually
D. Annually

**Correct Answer:** D

**Explanation:** Individuals with specific business continuity roles should receive training on at least an annual basis.

---

## Q89
**Question:** What is the minimum number of cryptographic keys necessary to achieve strong security when using the 3DES algorithm?

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** B

**Explanation:** Triple DES functions by using either two or three encryption keys. When used with only one key, 3DES produces weakly encrypted ciphertext that is the insecure equivalent of DES.

---

## Q90
**Question:** Match each of the numbered IP addresses with the best lettered description of that IP address. Each IP address in the numbered list should have one answer from the descriptions. Each description may be used once, more than once, or not at all.

IP address:
1. 10.14.124.240
2. 127.0.0.1
3. 129.74.250.100
4. 169.254.103.17
5. 192.168.15.10
6. 216.15.1.10

Description:
A. Public IP address
B. Private IP address
C. APIPA address
D. Loopback address

**Correct Answer:** 1=B, 2=D, 3=A, 4=C, 5=B, 6=A

**Explanation:** The IP addresses match with the descriptions as follows: 1.   10.14.124.240: B. Private IP address. 2.   127.0.0.1: D. Loopback address. 3.   129.74.250.100: A. Public IP address. 4.   169.254.103.17: C. APIPA address. 5.   192.168.15.10: B. Private IP address. 6.   216.15.1.10: A. Public IP address. Private (RFC 1918) addresses are in the range 10.0.0.0 to 10.255.255.255, 172.16.0.0 to 172.31.255.255, and 192.168.0.0 to 192.168.255.255. APIPA addresses are assigned between 169.254.0.01 and 169.254.255.254, and 127.0.0.1 is a loopback address (although technically the entire 127.x.x.x network is reserved for loopback). Public IP addresses are the rest of the addresses in the space.

---

## Q91
**Question:** Lauren wants to monitor her LDAP servers to identify what types of queries are causing problems. What type of monitoring should she use if she wants to be able to use the production servers and actual traffic for her testing?

A. Active
B. Real-time
C. Passive
D. Replay

**Correct Answer:** C

**Explanation:** Since Lauren wants to monitor her production server, she should use passive monitoring by employing a network tap, span port, or other means of copying actual traffic to a monitoring system that can identify performance and other problems. This will avoid introducing potentially problematic traffic on purpose while capturing actual traffic problems. Active monitoring relies on synthetic or previously recorded traffic, and both replay and real time are not common industry terms used to describe types of monitoring.

---

## Q92
**Question:** Steve is developing an input validation routine that will protect the database supporting a web application from SQL injection attack. Where should Steve place the input validation code?

A. JavaScript embedded in the web pages
B. Backend code on the web server
C. Stored procedure on the database
D. Code on the user's web browser

**Correct Answer:** B

**Explanation:** For web applications, input validation should always be performed on the web application server. By the time the input reaches the database, it is already part of a SQL command that is properly formatted and input validation would be far more difficult, if it is even possible. Input validation controls should never reside in the client’s browser, as is the case with JavaScript, because the user may remove or tamper with the validation code.

---

## Q93
**Question:** Ben is selecting an encryption algorithm for use in an organization with 10,000 employees. He must facilitate communication between any two employees within the organization. Which one of the following algorithms would allow him to meet this goal with the least time dedicated to key management?

A. RSA
B. IDEA
C. 3DES
D. Skipjack

**Correct Answer:** A

**Explanation:** RSA is an asymmetric encryption algorithm that requires only two keys for each user. IDEA, 3DES, and Skipjack are all symmetric encryption algorithms and would require a key for every unique pair of users in the system.

---

## Q96
**Question:** Which one of the following activities transforms a zero-day vulnerability into a less dangerous attack vector?

A. Discovery of the vulnerability
B. Implementation of transport-layer encryption
C. Reconfiguration of a firewall
D. Release of a security patch

**Correct Answer:** D

**Explanation:** Zero-day vulnerabilities remain in the dangerous zero-day category until the release of a patch that corrects the vulnerability. At that time, it becomes the responsibility of IT professionals to protect their systems by applying the patch. Implementation of other security controls, such as encryption or firewalls, does not change the nature of the zero-day vulnerability.

---

## Q97
**Question:** Which one of the following is an example of a hardening provision that might strengthen an organization's existing physical facilities and avoid implementation of a business continuity plan?

A. Patching a leaky roof
B. Reviewing and updating firewall access control lists
C. Upgrading operating systems
D. Deploying a network intrusion detection system

**Correct Answer:** A

**Explanation:** All of the techniques listed are hardening methods, but only patching the leaky roof is an example of physical infrastructure hardening.

---

## Q98
**Question:** Susan wants to monitor traffic between systems in a VMWare environment. What solution would be her best option to monitor that traffic?

A. Use a traditional hardware-based IPS.
B. Install Wireshark on each virtual system.
C. Set up a virtual span port and capture data using a VM IDS.
D. Use netcat to capture all traffic sent between VMs.

**Correct Answer:** C

**Explanation:** Using a virtual machine to monitor a virtual span port allows the same type of visibility that it would in a physical network if implemented properly. Installing Wireshark would allow monitoring on each system but doesn’t scale well. A physical appliance would require all traffic to be sent out of the VM environment, losing many of the benefits of the design. Finally, netcat is a network tool used to send or receive data, but it isn’t a tool that allows packet capture of traffic between systems.

---

**Scenario for Q99–102:** Matthew and Richard are friends located in different physical locations who would like to begin communicating with each other using cryptography to protect the confidentiality of their communications. They exchange digital certificates to begin this process and plan to use an asymmetric encryption algorithm for the secure exchange of email messages.

---

## Q99
**Question:** (Matthew and Richard scenario) When Matthew sends Richard a message, what key should he use to encrypt the message?

A. Matthew's public key
B. Matthew's private key
C. Richard's public key
D. Richard's private key

**Correct Answer:** C

**Explanation:** The sender of a message encrypts the message using the public key of the message recipient.

---

## Q100
**Question:** (Matthew and Richard scenario) When Richard receives the message from Matthew, what key should he use to decrypt the message?

A. Matthew's public key
B. Matthew's private key
C. Richard's public key
D. Richard's private key

**Correct Answer:** D

**Explanation:** The recipient of a message uses his or her own private key to decrypt messages that were encrypted with the recipient’s public key. This ensures that nobody other than the intended recipient can decrypt the message.

---

## Q101
**Question:** (Matthew and Richard scenario) Matthew would like to enhance the security of his communication by adding a digital signature to the message. What goal of cryptography are digital signatures intended to enforce?

A. Secrecy
B. Availability
C. Confidentiality
D. Nonrepudiation

**Correct Answer:** D

**Explanation:** Digital signatures enforce nonrepudiation. They prevent an individual from denying that he or she was the actual originator of the message.

---

## Q102
**Question:** (Matthew and Richard scenario) When Matthew goes to add the digital signature to the message, what encryption key does he use to create the digital signature?

A. Matthew's public key
B. Matthew's private key
C. Richard's public key
D. Richard's private key

**Correct Answer:** B

**Explanation:** An individual creates a digital signature by encrypting the message digest with his or her own private key.

---

## Q103
**Question:** When Jim logs into a system, his password is compared to a hashed value stored in a database. What is this process?

A. Identification
B. Hashing
C. Tokenization
D. Authentication

**Correct Answer:** D

**Explanation:** The comparison of a factor to validate an identity is known as authentication. Identification would occur when Jim presented his user ID. Tokenization is a process that converts a sensitive data element to a nonsensitive representation of that element. Hashing transforms a string of characters into a fixed-length value or key that represents the original string.

---

## Q104
**Question:** What is the primary advantage of decentralized access control?

A. It provides better redundancy.
B. It provides control of access to people closer to the resources.
C. It is less expensive.
D. It provides more granular control of access.

**Correct Answer:** B

**Explanation:** Decentralized access control empowers people closer to the resources to control access but does not provide consistent control. It does not provide redundancy, since it merely moves control points, the cost of access control depends on its implementation and methods, and granularity can be achieved in both centralized and decentralized models.

---

## Q105
**Question:** Which of the following types of controls does not describe a mantrap?

A. Deterrent
B. Preventive
C. Compensating
D. Physical

**Correct Answer:** C

**Explanation:** A mantrap, which is composed of a pair of doors with an access mechanism that allows only one door to open at a time, is an example of a preventive access control because it can stop unwanted access by keeping intruders from accessing a facility due to an opened door or following legitimate staff in. It can serve as a deterrent by discouraging intruders who would be trapped in it without proper access, and of course, doors with locks are an example of a physical control. A compensating control attempts to make up for problems with an existing control or to add additional controls to improve a primary control.

---

## Q106
**Question:** Sally's organization needs to be able to prove that certain staff members sent emails, and she wants to adopt a technology that will provide that capability without changing their existing email system. What is the technical term for the capability Sally needs to implement as the owner of the email system, and what tool could she use to do it?

A. Integrity; IMAP
B. Repudiation; encryption
C. Nonrepudiation; digital signatures
D. Authentication; DKIM

**Correct Answer:** C

**Explanation:** Sally needs to provide nonrepudiation, the ability to provably associate a given email with a sender. Digital signatures can provide nonrepudiation and are her best option. IMAP is a mail protocol, encryption can provide confidentiality, and DKIM is a tool for identifying domains that send email.

---

## Q107
**Question:** Which one of the following background checks is not normally performed during normal pre-hire activities?

A. Credit check
B. Reference verification
C. Criminal records check
D. Medical records check

**Correct Answer:** D

**Explanation:** In most situations, employers may not access medical information due to healthcare privacy laws. Reference checks, criminal records checks, and credit history reports are all typically found during pre-employment background checks.

---

## Q108
**Question:** Margot is investigating suspicious activity on her network and uses a protocol analyzer to sniff inbound and outbound traffic. She notices an unusual packet that has identical source and destination IP addresses. What type of attack uses this packet type?

A. Fraggle
B. Smurf
C. Land
D. Teardrop

**Correct Answer:** C

**Explanation:** In a land attack, the attacker sends a packet that has identical source and destination IP addresses in an attempt to crash systems that are not able to handle this out-of-specification traffic.

---

## Q109
**Question:** Jim is performing a security assessment of his company and would like to use appropriate testing tools. Match each of the numbered tools with the best lettered description of the tool's purpose. You should use each item exactly once.

Tools:
1. Nmap
2. QualysGuard
3. Metasploit
4. Nikto
5. aircrack-ng

Purpose:
A. Network vulnerability scanning
B. Port scanning
C. Wireless encryption assessment
D. Web vulnerability scanning
E. Exploitation framework

**Correct Answer:** 1=B, 2=A, 3=E, 4=D, 5=C

**Explanation:** The testing tools match with the descriptions of their purpose as follows: 1.   nmap: B. Port scanning. 2.   QualysGuard: A. Network vulnerability scanning. 3.   Metasploit: E. Exploitation framework. 4.   Nikto: D. Web vulnerability scanning. 5.   aircrack-ng: C. Wireless encryption assessment.

---

## Q110
**Question:** In the OSI model, when a packet changes from a datastream to a segment or a datagram, what layer has it traversed?

A. The Transport layer
B. The Application layer
C. The Data Link layer
D. The Physical layer

**Correct Answer:** A

**Explanation:** When a data stream is converted into a segment (TCP) or a datagram (UDP), it transitions from the Session layer to the Transport layer. This change from a message sent to an encoded segment allows it to then traverse the Network layer.

---

## Q111
**Question:** Tommy handles access control requests for his organization. A user approaches him and explains that he needs access to the human resources database in order to complete a headcount analysis requested by the CFO. What has the user demonstrated successfully to Tommy?

A. Clearance
B. Separation of duties
C. Need to know
D. Isolation

**Correct Answer:** C

**Explanation:** The user has successfully explained a valid need to know the data—completing the report requested by the CFO requires this access. However, the user has not yet demonstrated that he or she has appropriate clearance to access the information. A note from the CFO would meet this requirement.

---

## Q112
**Question:** Kathleen wants to set up a service to provide information about her organization's users and services using a central, open, vendor-neutral, standards-based system that can be easily queried. Which of the following technologies is her best choice?

A. RADIUS
B. LDAP
C. Kerberos
D. Active Directory

**Correct Answer:** B

**Explanation:** Kathleen’s needs point to a directory service, and the Lightweight Directory Access Protocol (LDAP) would meet her needs. LDAP is an open, industry-standard, and vendor-neutral protocol for directory services. Kerberos and RADIUS are both authentication protocols, and Active Directory is a Microsoft product and is not vendor neutral, although it does support a number of open standards.

---

## Q113
**Question:** What type of firewall is capable of inspecting traffic at layer 7 and performing protocol-specific analysis for malicious traffic?

A. Application firewall
B. Stateful inspection firewall
C. Packet filtering firewall
D. Bastion host

**Correct Answer:** A

**Explanation:** Application firewalls add layer 7 functionality to other firewall solutions. This includes the ability to inspect Application-layer details such as analyzing HTTP, DNS, FTP, and other application protocols.

---

## Q114
**Question:** Alice would like to add another object to a security model and grant herself rights to that object. Which one of the rules in the Take-Grant protection model would allow her to complete this operation?

A. Take rule
B. Grant rule
C. Create rule
D. Remove rule

**Correct Answer:** C

**Explanation:** The create rule allows a subject to create new objects and also creates an edge from the subject to that object, granting rights on the new object.

---

## Q115
**Question:** Which of the following concerns should not be on Lauren's list of potential issues when penetration testers suggest using Metasploit during their testing?

A. Metasploit can only test vulnerabilities it has plug-ins for.
B. Penetration testing only covers a point-in-time view of the organization's security.
C. Tools like Metasploit can cause denial of service issues.
D. Penetration testing cannot test process and policy.

**Correct Answer:** A

**Explanation:** Metasploit provides an extensible framework, allowing penetration testers to create their own exploits in addition to those that are built into the tool. Unfortunately, penetration testing can only cover the point in time when it is conducted. When conducting a penetration test, the potential to cause a denial of service due to a fragile service always exists, but it can test process and policy through social engineering and operational testing that validates how those processes and policies work.

---

## Q116
**Question:** Colin is reviewing a system that has been assigned the EAL7 evaluation assurance level under the Common Criteria. What is the highest level of assurance that he may have about the system?

A. It has been functionally tested.
B. It has been methodically tested and checked.
C. It has been methodically designed, tested, and reviewed.
D. It has been formally verified, designed, and tested.

**Correct Answer:** D

**Explanation:** EAL7 is the highest level of assurance under the Common Criteria. It applies when a system has been formally verified, designed, and tested.

---

## Q117
**Question:** Which ITU-T standard should Alex expect to see in use when he uses his smart card to provide a certificate to an upstream authentication service?

A. X.500
B. SPML
C. X.509
D. SAML

**Correct Answer:** C

**Explanation:** X.509 defines standards for public key certificates like those used with many smartcards. X.500 is a series of standards defining directory services. The Service Provisioning Markup Language (SPML) and the Security Assertion Markup Language (SAML) aren’t standards that Alex should expect to see when using a smartcard to authenticate.

---

## Q118
**Question:** What type of websites are regulated under the terms of COPPA?

A. Financial websites not run by financial institutions
B. Healthcare websites that collect personal information
C. Websites that collect information from children
D. Financial websites run by financial institutions

**Correct Answer:** C

**Explanation:** The Children’s Online Privacy Protection Act (COPPA) regulates websites that cater to children or knowingly collect information from children under the age of 13.

---

## Q119
**Question:** Tracy recently accepted an IT compliance position at a federal government agency that works very closely with the Defense Department on classified government matters. Which one of the following laws is least likely to pertain to Tracy's agency?

A. HIPAA
B. FISMA
C. HSA
D. CFAA

**Correct Answer:** A

**Explanation:** The Health Insurance Portability and Accountability Act (HIPAA) applies to healthcare information and is unlikely to apply in this situation. The Federal Information Security Management Act (FISMA) and Government Information Security Reform Act regulate the activities of all government agencies. The Homeland Security Act (HSA) created the US Department of Homeland Security, and more importantly for this question included the Cyber Security Enhancement Act of 2002 and the Critical Infrastructure Information Act of 2002. The Computer Fraud and Abuse Act (CFAA) provides specific protections for systems operated by government agencies.

---

## Q121
**Question:** What two important factors does accountability for access control rely on?

A. Identification and authorization
B. Authentication and authorization
C. Identification and authentication
D. Accountability and authentication

**Correct Answer:** C

**Explanation:** Access control systems rely on identification and authentication to provide accountability. Effective authorization systems are desirable, but not required, since logs can provide information about who accessed what resources, even if access to those resources is not managed well. Of course, poor authorization management can create many other problems.

---

## Q122
**Question:** What key assumption made by EAP can be remedied by using PEAP?

A. EAP assumes that LEAP will replace TKIP, ensuring that authentication will occur.
B. EAP originally assumed the use of physically isolated channels and is usually not encrypted.
C. There are no TLS implementations available using EAP.
D. EAP does not allow additional authentication methods, and PEAP adds additional methods.

**Correct Answer:** B

**Explanation:** EAP was originally intended to be used on physically isolated network channels and did not include encryption. Fortunately, it was designed to be extensible, and PEAP can provide TLS encryption. EAP isn’t limited to PEAP as an option as EAP-TLS also exists, providing an EAP TLS implementation, and the same extensibility allows a multitude of other authentication methods.

---

## Q123
**Question:** Scott's organization has configured their external IP address to be 192.168.1.25. When traffic is sent to their ISP, it never reaches its destination. What problem is Scott's organization encountering?

A. BGP is not set up properly.
B. They have not registered their IP with their ISP.
C. The IP address is a private, nonroutable address.
D. 192.168.1.25 is a reserved address for home routers.

**Correct Answer:** C

**Explanation:** The 192.168.0.0 to 192.168.255.255 address range is one of the ranges defined by RFC 1918 as private, nonroutable IP ranges. Scott’s ISP (and any other organization with a properly configured router) will not route traffic from these addresses over the public Internet.

---

## Q124
**Question:** Jennifer needs to measure the effectiveness of her information security program as she works toward her organization's long-term goals. What type of measures should she select?

A. Metrics
B. KPIs
C. SLAs
D. OKRs

**Correct Answer:** B

**Explanation:** She should use a KPI (Key Performance Indicator). KPIs are used to measure success, typically in relation to an organization’s long-term goals. Metrics are measures, and although a KPI can be a metric, metrics are not all KPIs. SLAs are service level agreements, and metrics can help determine whether they are being met. Objectives and key results (OKRs) are used to connect employee performance to results using subjective measures for objectives and quantitative measures for key results.

---

## Q125
**Question:** Sue's organization recently failed a security assessment because their network was a single flat broadcast domain, and sniffing traffic was possible between different functional groups. What solution should she recommend to help prevent the issues that were identified?

A. Use VLANs.
B. Change the subnet mask for all systems.
C. Deploy gateways.
D. Turn on port security.

**Correct Answer:** A

**Explanation:** A well-designed set of VLANs based on functional groupings will logically separate segments of the network, making it difficult to have data exposure issues between VLANs. Changing the subnet mask will only modify the broadcast domain and will not fix issues with packet sniffing. Gateways would be appropriate if network protocols were different on different segments. Port security is designed to limit which systems can connect to a given port.

---
