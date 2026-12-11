# Chapter 7: Security Operations (Domain 7) — Questions, Answers, Explanations

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition" — Chapter 7 questions (book pages 152-174) + Appendix answers (book pages 381-392).
Note: Questions that depend on an embedded image (e.g. a diagram or screenshot) are skipped per instruction and listed at the end.

---

## Q2
**Question:** Joe is the security administrator for an ERP system. He is preparing to create accounts for several new employees. What default access should he give to all of the new employees as he creates the accounts?

A. Read only
B. Editor
C. Administrator
D. No access

**Correct Answer:** D

**Explanation:** The principle of least privilege should guide Joe in this case. He should apply no access permissions by default and then give each user the necessary permissions to perform their job responsibilities. Read only, editor, and administrator permissions may be necessary for one or more of these users, but those permissions should be assigned based upon business need and not by default.

---

## Q3
**Question:** Which one of the following is not a privileged administrative activity that should be automatically sent to a log of superuser actions?

A. Purging log entries
B. Restoring a system from backup
C. Logging into a workstation
D. Managing user accounts

**Correct Answer:** C

**Explanation:** While most organizations would want to log attempts to log in to a workstation, this is not considered a privileged administrative activity and would go through normal logging processes.

---

## Q4
**Question:** Which one of the following individuals is most likely to lead a regulatory investigation?

A. CISO
B. CIO
C. Government agent
D. Private detective

**Correct Answer:** C

**Explanation:** Regulatory investigations attempt to uncover whether an individual or organization has violated administrative law. These investigations are almost always conducted by government agents.

---

## Q5
**Question:** What type of evidence consists entirely of tangible items that may be brought into a court of law?

A. Documentary evidence
B. Parol evidence
C. Testimonial evidence
D. Real evidence

**Correct Answer:** D

**Explanation:** Real evidence consists of things that may actually be brought into a courtroom as evidence. For example, real evidence includes hard disks, weapons, and items containing fingerprints. Documentary evidence consists of written items that may or may not be in tangible form. Testimonial evidence is verbal testimony given by witnesses with relevant information. The parol evidence rule says that when an agreement is put into written form, the written document is assumed to contain all the terms of the agreement.

---

## Q6
**Question:** Which one of the following trusted recovery types does not fail into a secure operating state?

A. Manual recovery
B. Automated recovery
C. Automated recovery without undue loss
D. Function recovery

**Correct Answer:** A

**Explanation:** In a manual recovery approach, the system does not fail into a secure state but requires an administrator to manually restore operations. In an automated recovery, the system can recover itself against one or more failure types. In an automated recovery without undue loss, the system can recover itself against one or more failure types and also preserve data against loss. In function recovery, the system can restore functional processes automatically.

---

## Q7
**Question:** Which one of the following might a security team use on a honeypot system to consume an attacker's time while alerting administrators?

A. Honeynet
B. Pseudoflaw
C. Warning banner
D. Darknet

**Correct Answer:** B

**Explanation:** A pseudoflaw is a false vulnerability in a system that may attract an attacker. A honeynet is a network of multiple honeypots that creates a more sophisticated environment for intruders to explore. A darknet is a segment of unused network address space that should have no network activity and, therefore, may be easily used to monitor for illicit activity. A warning banner is a legal tool used to notify intruders that they are not authorized to access a system.

---

## Q8
**Question:** Toni responds to the desk of a user who reports slow system activity. Upon checking outbound network connections from that system, Toni notices a large amount of social media traffic originating from the system. The user does not use social media, and when Toni checks the accounts in question, they contain strange messages that appear encrypted. What is the most likely cause of this traffic?

A. Other users are relaying social media requests through Toni's computer.
B. Toni's computer is part of a botnet.
C. Toni is lying about her use of social media.
D. Someone else is using Toni's computer when she is not present.

**Correct Answer:** B

**Explanation:** Social media is commonly used as a command-and-control system for botnet activity. The most likely scenario here is that Toni’s computer was infected with malware and joined to a botnet. This accounts for both the unusual social media traffic and the slow system activity.

---

## Q9
**Question:** Under what virtualization model does the virtualization platform separate the network control plane from the data plane and replace complex network devices with simpler devices that simply receive instructions from the controller?

A. Virtual machines
B. VSAN
C. VLAN
D. SDN

**Correct Answer:** D

**Explanation:** Software-defined networking separates the control plane from the data plane. Network devices then do not contain complex logic themselves but receive instructions from the SDN.

---

## Q10
**Question:** Jim would like to identify compromised systems on his network that may be participating in a botnet. He plans to do this by watching for connections made to known command-and-control servers. Which one of the following techniques would be most likely to provide this information if Jim has access to a list of known servers?

A. Netflow records
B. IDS logs
C. Authentication logs
D. RFC logs

**Correct Answer:** A

**Explanation:** Netflow records contain an entry for every network communication session that took place on a network and can be compared to a list of known malicious hosts. IDS logs may contain a relevant record, but it is less likely because they would only create log entries if the traffic triggers the IDS, as opposed to netflow records, which encompass all communications. Authentication logs and RFC logs would not have records of any network traffic.

---

**Scenario for Q11–14:** Gary was recently hired as the first chief information security officer (CISO) for a local government agency. The agency recently suffered a security breach and is attempting to build a new information security program. Gary would like to apply some best practices for security operations as he is designing this program.

---

## Q11
**Question:** (Gary/CISO scenario) As Gary decides what access permissions he should grant to each user, what principle should guide his decisions about default permissions?

A. Separation of duties
B. Least privilege
C. Aggregation
D. Separation of privileges

**Correct Answer:** B

**Explanation:** Gary should follow the least privilege principle and assign users only the permissions they need to perform their job responsibilities. Aggregation is a term used to describe the unintentional accumulation of privileges over time, also known as privilege creep. Separation of duties and separation of privileges are principles used to secure sensitive processes.

---

## Q13
**Question:** (Gary/CISO scenario) Gary is preparing to create an account for a new user and assign privileges to the HR database. What two elements of information must Gary verify before granting this access?

A. Credentials and need to know
B. Clearance and need to know
C. Password and clearance
D. Password and biometric scan

**Correct Answer:** B

**Explanation:** Before granting access, Gary should verify that the user has a valid security clearance and a business need to know the information. Gary is performing an authorization task, so he does not need to verify the user’s credentials, such as a password or biometric scan.

---

## Q14
**Question:** (Gary/CISO scenario) Gary is preparing to develop controls around access to root encryption keys and would like to apply a principle of security designed specifically for very sensitive operations. Which principle should he apply?

A. Least privilege
B. Defense in depth
C. Security through obscurity
D. Two-person control

**Correct Answer:** D

**Explanation:** Gary should follow the principle of two-person control by requiring simultaneous action by two separate authorized individuals to gain access to the encryption keys. He should also apply the principles of least privilege and defense in depth, but these principles apply to all operations and are not specific to sensitive operations. Gary should avoid the security through obscurity principle, the reliance upon the secrecy of security mechanisms to provide security for a system or process.

---

## Q15
**Question:** When should an organization conduct a review of the privileged access that a user has to sensitive systems?

A. On a periodic basis
B. When a user leaves the organization
C. When a user changes roles
D. All of the above

**Correct Answer:** D

**Explanation:** Privileged access reviews are one of the most critical components of an organization’s security program because they ensure that only authorized users have access to perform the most sensitive operations. They should take place whenever a user with privileged access leaves the organization or changes roles as well as on a regular, recurring basis.

---

## Q16
**Question:** Which one of the following terms is often used to describe a collection of unrelated patches released in a large collection?

A. Hotfix
B. Update
C. Security fix
D. Service pack

**Correct Answer:** D

**Explanation:** Hotfixes, updates, and security fixes are all synonyms for single patches designed to correct a single problem. Service packs are collections of many different updates that serve as a major update to an operating system or application.

---

## Q17
**Question:** Which one of the following tasks is performed by a forensic disk controller?

A. Masking error conditions reported by the storage device
B. Transmitting write commands to the storage device
C. Intercepting and modifying or discarding commands sent to the storage device
D. Preventing data from being returned by a read operation sent to the device

**Correct Answer:** C

**Explanation:** A forensic disk controller performs four functions. One of those, write blocking, intercepts write commands sent to the device and prevents them from modifying data on the device. The other three functions include returning data requested by a read operation, returning access-significant information from the device, and reporting errors from the device back to the forensic host.

---

## Q18
**Question:** Lydia is processing access control requests for her organization. She comes across a request where the user does have the required security clearance, but there is no business justification for the access. Lydia denies this request. What security principle is she following?

A. Need to know
B. Least privilege
C. Separation of duties
D. Two-person control

**Correct Answer:** A

**Explanation:** Lydia is following the need to know principle. While the user may have the appropriate security clearance to access this information, there is no business justification provided, so she does not know that the user has an appropriate need to know the information.

---

## Q19
**Question:** Match each of the numbered terms with its correct lettered definition:

Terms:
1. Honeypot
2. Honeynet
3. Pseudoflaw
4. Darknet

Definitions:
A. An intentionally designed vulnerability used to lure in an attacker
B. A network set up with intentional vulnerabilities
C. A system set up with intentional vulnerabilities
D. A monitored network without any hosts

**Correct Answer:** 1=C, 2=B, 3=A, 4=D

**Explanation:** The terms match with the definitions as follows: 1.   Honeypot: C. A system set up with intentional vulnerabilities. 2.   Honeynet: B. A network set up with intentional vulnerabilities. 3.   Pseudoflaw: A. An intentionally designed vulnerability used to lure in an attacker. 4.   Darknet: D. A monitored network without any hosts. A darknet is a segment of unused network address space that should have no network activity and, therefore, may be easily used to monitor for illicit activity. A honeypot is a decoy computer system used to bait intruders into attacking. A honeynet is a network of multiple honeypots that creates a more sophisticated environment for intruders to explore. A pseudoflaw is a false vulnerability in a system that may attract an attacker.

---

## Q20
**Question:** Which one of the following mechanisms is not commonly seen as a deterrent to fraud?

A. Job rotation
B. Mandatory vacations
C. Incident response
D. Two-person control

**Correct Answer:** C

**Explanation:** Job rotation and mandatory vacations deter fraud by increasing the likelihood that it will be detected. Two-person control deters fraud by requiring collusion between two employees. Incident response does not normally serve as a deterrent mechanism.

---

## Q21
**Question:** Brian recently joined an organization that runs the majority of its services on a virtualization platform located in its own data center but also leverages an IaaS provider for hosting its web services and a SaaS email system. What term best describes the type of cloud environment this organization uses?

A. Public cloud
B. Dedicated cloud
C. Private cloud
D. Hybrid cloud

**Correct Answer:** D

**Explanation:** The scenario describes a mix of public cloud and private cloud services. This is an example of a hybrid cloud environment.

---

## Q22
**Question:** Tom is responding to a recent security incident and is seeking information on the approval process for a recent modification to a system's security settings. Where would he most likely find this information?

A. Change log
B. System log
C. Security log
D. Application log

**Correct Answer:** A

**Explanation:** The change log contains information about approved changes and the change management process. While other logs may contain details about the change’s effect, the audit trail for change management would be found in the change log.

---

## Q23
**Question:** Mark is considering replacing his organization's customer relationship management (CRM) solution with a new product that is available in the cloud. This new solution is completely managed by the vendor, and Mark's company will not have to write any code or manage any physical resources. What type of cloud solution is Mark considering?

A. IaaS
B. CaaS
C. PaaS
D. SaaS

**Correct Answer:** D

**Explanation:** In a software as a service solution, the vendor manages both the physical infrastructure and the complete application stack, providing the customer with access to a fully managed application.

---

## Q24
**Question:** Which one of the following information sources is useful to security administrators seeking a list of information security vulnerabilities in applications, devices, and operating systems?

A. OWASP
B. Bugtraq
C. Microsoft Security Bulletins
D. CVE

**Correct Answer:** D

**Explanation:** The Common Vulnerability and Exposures (CVE) dictionary contains standardized information on many different security issues. The Open Web Application Security Project (OWASP) contains general guidance on web application security issues but does not track specific vulnerabilities or go beyond web applications. The Bugtraq mailing list and Microsoft Security Bulletins are good sources of vulnerability information but are not comprehensive databases of known issues.

---

## Q25
**Question:** Which of the following would normally be considered an example of a disaster when performing disaster recovery planning?

I. Hacking incident
II. Flood
III. Fire
IV. Terrorism

A. II and III only
B. I and IV only
C. II, III, and IV only
D. I, II, III, and IV

**Correct Answer:** D

**Explanation:** A disaster is any event that can disrupt normal IT operations and can be either natural or manmade. Hacking and terrorism are examples of manmade disasters, while flooding and fire are examples of natural disasters.

---

## Q26
**Question:** Glenda would like to conduct a disaster recovery test and is seeking a test that will allow a review of the plan with no disruption to normal information system activities and as minimal a commitment of time as possible. What type of test should she choose?

A. Tabletop exercise
B. Parallel test
C. Full interruption test
D. Checklist review

**Correct Answer:** D

**Explanation:** The checklist review is the least disruptive type of disaster recovery test. During a checklist review, team members each review the contents of their disaster recovery checklists on their own and suggest any necessary changes. During a tabletop exercise, team members come together and walk through a scenario without making any changes to information systems. During a parallel test, the team actually activates the disaster recovery site for testing, but the primary site remains operational. During a full interruption test, the team takes down the primary site and confirms that the disaster recovery site is capable of handling regular operations. The full interruption test is the most thorough test but also the most disruptive.

---

## Q27
**Question:** Which one of the following is not an example of a backup tape rotation scheme?

A. Grandfather/Father/Son
B. Meet in the middle
C. Tower of Hanoi
D. Six Cartridge Weekly

**Correct Answer:** B

**Explanation:** The Grandfather/Father/Son, Tower of Hanoi, and Six Cartridge Weekly schemes are all different approaches to rotating backup media that balance reuse of media with data retention concerns. Meet-in-the-middle is a cryptographic attack against 2DES encryption.

---

## Q28
**Question:** Helen is implementing a new security mechanism for granting employees administrative privileges in the accounting system. She designs the process so that both the employee's manager and the accounting manager must approve the request before the access is granted. What information security principle is Helen enforcing?

A. Least privilege
B. Two-person control
C. Job rotation
D. Separation of duties

**Correct Answer:** B

**Explanation:** In this scenario, Helen designed a process that requires the concurrence of two people to perform a sensitive action. This is an example of two-person control.

---

## Q29
**Question:** Which one of the following is not a requirement for evidence to be admissible in court?

A. The evidence must be relevant.
B. The evidence must be material.
C. The evidence must be tangible.
D. The evidence must be competent.

**Correct Answer:** C

**Explanation:** Evidence provided in court must be relevant to determining a fact in question, material to the case at hand, and competently obtained. Evidence does not need to be tangible. Witness testimony is an example of intangible evidence that may be offered in court.

---

## Q30
**Question:** In which cloud computing model does a customer share computing infrastructure with other customers of the cloud vendor where one customer may not know the other's identity?

A. Public cloud
B. Private cloud
C. Community cloud
D. Shared cloud

**Correct Answer:** A

**Explanation:** In the public cloud computing model, the vendor builds a single platform that is shared among many different customers. This is also known as the shared tenancy model.

---

## Q31
**Question:** Which of the following organizations would be likely to have a representative on a CSIRT?

I. Information security
II. Legal counsel
III. Senior management
IV. Engineering

A. I, III, and IV
B. I, II, and III
C. I, II, and IV
D. All of the above

**Correct Answer:** D

**Explanation:** CSIRT representation normally includes at least representatives of senior management, information security professionals, legal representatives, public affairs staff, and engineering/technical staff.

---

## Q32
**Question:** Sam is responsible for backing up his company's primary file server. He configured a backup schedule that performs full backups every Monday evening at 9 p.m. and differential backups on other days of the week at that same time. Files change according to the information shown below. How many files will be copied in Wednesday's backup?

File Modifications:
Monday 8 a.m. - File 1 created
Monday 10 a.m. - File 2 created
Monday 11 a.m. - File 3 created
Monday 4 p.m. - File 1 modified
Monday 5 p.m. - File 4 created
Tuesday 8 a.m. - File 1 modified
Tuesday 9 a.m. - File 2 modified
Tuesday 10 a.m. - File 5 created
Wednesday 8 a.m. - File 3 modified
Wednesday 9 a.m. - File 6 created

A. 2
B. 3
C. 5
D. 6

**Correct Answer:** C

**Explanation:** In this scenario, all of the files on the server will be backed up on Monday evening during the full backup. The differential backup on Wednesday will then copy all files modified since the last full backup. These include files 1, 2, 3, 5, and 6: a total of five files.

---

## Q33
**Question:** Which one of the following security tools is not capable of generating an active response to a security event?

A. IPS
B. Firewall
C. IDS
D. Antivirus software

**Correct Answer:** C

**Explanation:** Intrusion detection systems (IDSs) provide only passive responses, such as alerting administrators to a suspected attack. Intrusion prevention systems and firewalls, on the other hand, may take action to block an attack attempt. Antivirus software also may engage in active response by quarantining suspect files.

---

## Q34
**Question:** In virtualization platforms, what name is given to the module that is responsible for controlling access to physical resources by virtual resources?

A. Guest machine
B. SDN
C. Kernel
D. Hypervisor

**Correct Answer:** D

**Explanation:** The hypervisor runs within the virtualization platform and serves as the moderator between virtual resources and physical resources.

---

## Q35
**Question:** What term is used to describe the default set of privileges assigned to a user when a new account is created?

A. Aggregation
B. Transitivity
C. Baseline
D. Entitlement

**Correct Answer:** D

**Explanation:** Entitlement refers to the privileges granted to users when an account is first provisioned.

---

## Q36
**Question:** Which one of the following types of agreements is the most formal document that contains expectations about availability and other performance parameters between a service provider and a customer?

A. Service-level agreement (SLA)
B. Operational-level agreement (OLA)
C. Memorandum of understanding (MOU)
D. Statement of work (SOW)

**Correct Answer:** A

**Explanation:** The service-level agreement (SLA) is between a service provider and a customer and documents in a formal manner expectations around availability, performance, and other parameters. An MOU may cover the same items but is not as formal a document. An OLA is between internal service organizations and does not involve customers. An SOW is an addendum to a contract describing work to be performed.

---

## Q37
**Question:** Which one of the following frameworks focuses on IT service management and includes topics such as change management, configuration management, and service level agreements?

A. ITIL
B. PMBOK
C. PCI DSS
D. TOGAF

**Correct Answer:** A

**Explanation:** The IT Infrastructure Library (ITIL) framework focuses on IT service management. The Project Management Body of Knowledge (PMBOK) provides a common core of project management expertise. The Payment Card Industry Data Security Standard (PCI DSS) contains regulations for credit card security. The Open Group Architecture Framework (TOGAF) focuses on IT architecture issues.

---

## Q38
**Question:** Richard is experiencing issues with the quality of network service on his organization's network. The primary symptom is that packets are consistently taking too long to travel from their source to their destination. What term describes the issue Richard is facing?

A. Jitter
B. Packet loss
C. Interference
D. Latency

**Correct Answer:** D

**Explanation:** Latency is a delay in the delivery of packets from their source to their destination. Jitter is a variation in the latency for different packets. Packet loss is the disappearance of packets in transit that requires retransmission. Interference is electrical noise or other disruptions that corrupt the contents of packets.

---

## Q39
**Question:** Joe wants to test a program he suspects may contain malware. What technology can he use to isolate the program while it runs?

A. ASLR
B. Sandboxing
C. Clipping
D. Process isolation

**Correct Answer:** B

**Explanation:** Running the program in a sandbox provides secure isolation that can prevent the malware from impacting other applications or systems. If Joe uses appropriate instrumentation, he can observe what the program does, what changes it makes, and any communications it may attempt. ASLR is a memory location randomization technology, process isolation keeps processes from impacting each other, but a sandbox typically provides greater utility in a scenario like this since it can be instrumented and managed in a way that better supports investigations, and clipping is a term often used in signal processing.

---

## Q40
**Question:** Which one of the following is an example of a manmade disaster?

A. Hurricane
B. Flood
C. Mudslide
D. Transformer failure

**Correct Answer:** D

**Explanation:** A transformer failure is a failure of a manmade electrical component. Flooding, mudslides, and hurricanes are all examples of natural disasters.

---

## Q41
**Question:** Which of the following is not true about the (ISC)² code of ethics?

A. Adherence to the code is a condition of certification.
B. Failure to comply with the code may result in revocation of certification.
C. The code applies to all members of the information security profession.
D. Members who observe a breach of the code are required to report the possible violation.

**Correct Answer:** C

**Explanation:** The (ISC)2 code of ethics applies only to information security professionals who are members of (ISC)2 . Adherence to the code is a condition of certification, and individuals found in violation of the code may have their certifications revoked. (ISC)2 members who observe a breach of the code are required to report the possible violation by following the ethics complaint procedures.

---

## Q42
**Question:** Javier is verifying that only IT system administrators have the ability to log on to servers used for administrative purposes. What principle of information security is he enforcing?

A. Need to know
B. Least privilege
C. Two-person control
D. Transitive trust

**Correct Answer:** B

**Explanation:** The principle of least privilege says that an individual should only have the privileges necessary to complete their job functions. Removing administrative privileges from nonadministrative users is an example of least privilege.

---

## Q43
**Question:** Which one of the following is not a basic preventative measure that you can take to protect your systems and applications against attack?

A. Implement intrusion detection and prevention systems.
B. Maintain current patch levels on all operating systems and applications.
C. Remove unnecessary accounts and services.
D. Conduct forensic imaging of all systems.

**Correct Answer:** D

**Explanation:** There is no need to conduct forensic imaging as a preventative measure. Rather, forensic imaging should be used during the incident response process. Maintaining patch levels, implementing intrusion detection/prevention, and removing unnecessary services and accounts are all basic preventative measures.

---

## Q44
**Question:** Tim is a forensic analyst who is attempting to retrieve information from a hard drive. It appears that the user attempted to erase the data, and Tim is trying to reconstruct it. What type of forensic analysis is Tim performing?

A. Software analysis
B. Media analysis
C. Embedded device analysis
D. Network analysis

**Correct Answer:** B

**Explanation:** The scrutiny of hard drives for forensic purposes is an example of media analysis. Embedded device analysis looks at the computers included in other large systems, such as automobiles or security systems. Software analysis analyzes applications and their logs. Network analysis looks at network traffic and logs.

---

## Q45
**Question:** Which one of the following is an example of a computer security incident?

A. Completion of a backup schedule
B. System access recorded in a log
C. Unauthorized vulnerability scan of a file server
D. Update of antivirus signatures

**Correct Answer:** C

**Explanation:** Security incidents negatively affect the confidentiality, integrity, or availability of information or assets and/or violate a security policy. The unauthorized vulnerability scan of a server does violate security policy and may negatively affect the security of that system, so it qualifies as a security incident. The completion of a backup schedule, logging of system access, and update of antivirus signatures are all routine actions that do not violate policy or jeopardize security, so they are all events rather than incidents.

---

## Q46
**Question:** Which one of the following technologies would provide the most automation of an inventory control process in a cost-effective manner?

A. IPS
B. WiFi
C. RFID
D. Ethernet

**Correct Answer:** C

**Explanation:** Radio Frequency IDentification (RFID) technology is a cost-effective way to track items around a facility. While Wi-Fi could be used for the same purpose, it would be much more expensive to implement.

---

## Q47
**Question:** Connor's company recently experienced a denial of service attack that Connor believes came from an inside source. If true, what type of event has the company experienced?

A. Espionage
B. Confidentiality breach
C. Sabotage
D. Integrity breach

**Correct Answer:** C

**Explanation:** An attack committed against an organization by an insider, such as an employee, is known as sabotage. Espionage and confidentiality breaches involve the theft of sensitive information, which is not alleged to have occurred in this case. Integrity breaches involve the unauthorized modification of information, which is not described in this scenario.

---

## Q48
**Question:** What type of attack is shown in the following figure? (The figure shows the attacker sending a SYN packet to the victim and receiving a SYN/ACK in response — repeated three times in a row, with no final ACK ever sent by the attacker to complete the handshake.)

A. SYN flood
B. Ping flood
C. Smurf
D. Fraggle

**Correct Answer:** A

**Explanation:** In a SYN flood attack, the attacker sends a large number of SYN packets to a system but does not respond to the SYN/ACK packets, attempting to overwhelm the attacked system’s connection state table with half-open connections.

---

## Q49
**Question:** Florian is building a disaster recovery plan for his organization and would like to determine the amount of time that a particular IT service may be down without causing serious damage to business operations. What variable is Florian calculating?

A. RTO
B. MTD
C. RPO
D. SLA

**Correct Answer:** B

**Explanation:** The maximum tolerable downtime (MTD) is the longest amount of time that an IT service or component may be unavailable without causing serious damage to the organization. The recovery time objective (RTO) is the amount of time expected to return an IT service or component to operation after a failure. The recovery point objective (RPO) identifies the maximum amount of data, measured in time, that may be lost during a recovery effort. Service level agreements (SLAs) are written contracts that document service expectations.

---

## Q50
**Question:** Which one of the following statements best describes a zero-day vulnerability?

A. An attacker who is new to the world of hacking
B. A database attack that places the date 00/00/0000 in data tables in an attempt to exploit flaws in business logic
C. An attack previously unknown to the security community
D. An attack that sets the operating system date and time to 00/00/0000 and 00:00:00

**Correct Answer:** C

**Explanation:** Zero-day attacks are those that are previously unknown to the security community and, therefore, have no available patch. These are especially dangerous attacks because they may be highly effective until a solution becomes available.

---

## Q51
**Question:** Which one of the following is not a canon of the (ISC)² code of ethics?

A. Protect society, the common good, necessary public trust and confidence, and the infrastructure.
B. Promptly report security vulnerabilities to relevant authorities.
C. Act honorably, honestly, justly, responsibly, and legally.
D. Provide diligent and competent service to principals.

**Correct Answer:** B

**Explanation:** The four canons of the (ISC)2 code of ethics are to protect society, the common good, necessary public trust and confidence and the infrastructure; act honorably, honestly, justly, responsibly and legally; provide diligent and competent service to principals; and advance and protect the profession.

---

## Q52
**Question:** During an incident investigation, investigators meet with a system administrator who may have information about the incident but is not a suspect. What type of conversation is taking place during this meeting?

A. Interview
B. Interrogation
C. Both an interview and an interrogation
D. Neither an interview nor an interrogation

**Correct Answer:** A

**Explanation:** Interviews occur when investigators meet with an individual who may have information relevant to their investigation but is not a suspect. If the individual is a suspect, then the meeting is an interrogation.

---

## Q53
**Question:** Match each of the numbered types of recovery capabilities to their correct lettered definition:

Terms:
1. Hot site
2. Cold site
3. Warm site
4. Service bureau

Definitions:
A. An organization that can provide onsite or offsite IT services in the event of a disaster
B. A site with dedicated storage and real-time data replication, often with shared equipment that allows restoration of service in a very short time
C. A site that relies on shared storage and backups for recovery
D. A rented space with power, cooling, and connectivity that can accept equipment as part of a recovery effort

**Correct Answer:** 1=B, 2=D, 3=C, 4=A

**Explanation:** The terms match with the definitions as follows: 1.   Hot site: B. A site with dedicated storage and real-time data replication, often with shared equipment that allows restoration of service in a very short time. 2.   Cold site: D. A rented space with power, cooling, and connectivity that can accept equipment as part of a recovery effort. 3.   Warm site: C. A site that relies on shared storage and backups for recovery. 4.   Service bureau: A. An organization that can provide onsite or offsite IT services in the event of a disaster.

---

## Q55
**Question:** You are working to evaluate the risk of flood to an area and consult the flood maps from the Federal Emergency Management Agency (FEMA). According to those maps, the area lies within a 200-year flood plain. What is the annualized rate of occurrence (ARO) of a flood in that region?

A. 200
B. 0.01
C. 0.02
D. 0.005

**Correct Answer:** D

**Explanation:** The annualized rate of occurrence (ARO) is the expected number of times an incident will occur each year. In the case of a 200-year flood plain, planners should expect a flood once every 200 years. This is equivalent to a 1/200 chance of a flood in any given year, or 0.005 floods per year.

---

## Q56
**Question:** Which one of the following individuals poses the greatest risk to security in most well-defended organizations?

A. Political activist
B. Malicious insider
C. Script kiddie
D. Thrill attacker

**Correct Answer:** B

**Explanation:** While all hackers with malicious intent pose a risk to the organization, the malicious insider poses the greatest risk to security because they likely have legitimate access to sensitive systems that may be used as a launching point for an attack. Other attackers do not begin with this advantage.

---

## Q57
**Question:** Veronica is considering the implementation of a database recovery mechanism recommended by a consultant. In the recommended approach, an automated process will move database backups from the primary facility to an offsite location each night. What type of database recovery technique is the consultant describing?

A. Remote journaling
B. Remote mirroring
C. Electronic vaulting
D. Transaction logging

**Correct Answer:** C

**Explanation:** In an electronic vaulting approach, automated technology moves database backups from the primary database server to a remote site on a scheduled basis, typically daily. Transaction logging is not a recovery technique alone; it is a process for generating the logs used in remote journaling. Remote journaling transfers transaction logs to a remote site on a more frequent basis than electronic vaulting, typically hourly. Remote mirroring maintains a live database server at the backup site and mirrors all transactions at the primary site on the server at the backup site.

---

## Q58
**Question:** When designing an access control scheme, Hilda set up roles so that the same person does not have the ability to provision a new user account and assign superuser privileges to an account. What information security principle is Hilda following?

A. Least privilege
B. Separation of duties
C. Job rotation
D. Security through obscurity

**Correct Answer:** B

**Explanation:** Hilda’s design follows the principle of separation of duties. Giving one user the ability to both create new accounts and grant administrative privileges combines two actions that would result in a significant security change that should be divided among two users.

---

## Q59
**Question:** Reggie recently received a letter from his company's internal auditors scheduling the kickoff meeting for an assessment of his group. Which of the following should Reggie not expect to learn during that meeting?

A. Scope of the audit
B. Purpose of the audit
C. Expected timeframe
D. Expected findings

**Correct Answer:** D

**Explanation:** An audit kickoff meeting should clearly describe the scope and purpose of the audit as well as the expected time frame. Auditors should never approach an audit with any expectations about what they will discover because the findings should only be developed based upon the results of audit examinations.

---

## Q60
**Question:** Which one of the following events marks the completion of a disaster recovery process?

A. Securing property and life safety
B. Restoring operations in an alternate facility
C. Restoring operations in the primary facility
D. Standing down first responders

**Correct Answer:** C

**Explanation:** The end goal of the disaster recovery process is restoring normal business operations in the primary facility. All of the other actions listed may take place during the disaster recovery process, but the process is not complete until the organization is once again functioning normally in its primary facilities.

---

## Q61
**Question:** Melanie suspects that someone is using malicious software to steal computing cycles from her company. Which one of the following security tools would be in the best position to detect this type of incident?

A. NIDS
B. Firewall
C. HIDS
D. DLP

**Correct Answer:** C

**Explanation:** A host-based intrusion detection system (HIDS) may be able to detect unauthorized processes running on a system. The other controls mentioned, network intrusion detection systems (NIDSs), firewalls, and DLP systems, are network-based and may not notice rogue processes.

---

## Q62
**Question:** Brandon observes that an authorized user of a system on his network recently misused his account to exploit a system vulnerability against a shared server that allowed him to gain root access to that server. What type of attack took place?

A. Denial of service
B. Privilege escalation
C. Reconnaissance
D. Brute force

**Correct Answer:** B

**Explanation:** The scenario describes a privilege escalation attack where a malicious insider with authorized access to a system misused that access to gain privileged credentials.

---

## Q63
**Question:** Carla has worked for her company for 15 years and has held a variety of different positions. Each time she changed positions, she gained new privileges associated with that position, but no privileges were ever taken away. What concept describes the sets of privileges she has accumulated?

A. Entitlement
B. Aggregation
C. Transitivity
D. Isolation

**Correct Answer:** B

**Explanation:** Carla’s account has experienced aggregation, where privileges accumulated over time. This condition is also known as privilege creep and likely constitutes a violation of the least privilege principle.

---

## Q64
**Question:** During what phase of the incident response process do administrators take action to limit the effect or scope of an incident?

A. Detection
B. Response
C. Mitigation
D. Recovery

**Correct Answer:** C

**Explanation:** The Mitigation phase of incident response focuses on actions that can contain the damage incurred during an incident. This includes limiting the scope and or effectiveness of the incident.

---

**Scenario for Q65–68:** Ann is a security professional for a midsized business and typically handles log analysis and security monitoring tasks for her organization. One of her roles is to monitor alerts originating from the organization's intrusion detection system. The system typically generates several dozen alerts each day, and many of those alerts turn out to be false alarms after her investigation. This morning, the intrusion detection system alerted because the network began to receive an unusually high volume of inbound traffic. Ann received this alert and began looking into the origin of the traffic.

---

## Q65
**Question:** (Ann/IDS scenario) At this point in the incident response process, what term best describes what has occurred in Ann's organization?

A. Security occurrence
B. Security incident
C. Security event
D. Security intrusion

**Correct Answer:** C

**Explanation:** At this point in the process, Ann has no reason to believe that any actual security compromise or policy violation took place, so this situation does not meet the criteria for a security incident or intrusion. Rather, the alert generated by the intrusion detection system is simply a security event requiring further investigation. Security occurrence is not a term commonly used in incident handling.

---

## Q66
**Question:** (Ann/IDS scenario) Ann continues her investigation and realizes that the traffic generating the alert is abnormally high volumes of inbound UDP traffic on port 53. What service typically uses this port?

A. DNS
B. SSH/SCP
C. SSL/TLS
D. HTTP

**Correct Answer:** A

**Explanation:** DNS traffic commonly uses port 53 for both TCP and UDP communications. SSH and SCP use TCP port 22. SSL and TLS do not have ports assigned to them but are commonly used for HTTPS traffic on port 443. Unencrypted web traffic over HTTP often uses port 80.

---

## Q67
**Question:** (Ann/IDS scenario) As Ann analyzes the traffic further, she realizes that the traffic is coming from many different sources and has overwhelmed the network, preventing legitimate uses. The inbound packets are responses to queries that she does not see in outbound traffic. The responses are abnormally large for their type. What type of attack should Ann suspect?

A. Reconnaissance
B. Malicious code
C. System penetration
D. Denial of service

**Correct Answer:** D

**Explanation:** The attack described in this scenario has all of the hallmarks of a denial of service attack. More specifically, Ann’s organization is likely experiencing a DNS amplification attack where an attacker sends false requests to third-party DNS servers with a forged source IP address belonging to the targeted system. Because the attack uses UDP requests, there is no three-way handshake. The attack packets are carefully crafted to elicit a lengthy response from a short query. The purpose of these queries is to generate responses headed to the target system that are sufficiently large and numerous enough to overwhelm the targeted network or system.

---

## Q68
**Question:** (Ann/IDS scenario) Now that Ann understands that an attack has taken place that violates her organization's security policy, what term best describes what has occurred in Ann's organization?

A. Security occurrence
B. Security incident
C. Security event
D. Security intrusion

**Correct Answer:** B

**Explanation:** Now that Ann suspects an attack against her organization, she has sufficient evidence to declare a security incident. The attack under way seems to have undermined the availability of her network, meeting one of the criteria for a security incident. This is an escalation beyond a security event but does not reach the level of an intrusion because there is no evidence that the attacker has even attempted to gain access to systems on Ann’s network. Security occurrence is not a term commonly used in incident handling.

---

## Q69
**Question:** Frank is seeking to introduce a hacker's laptop in court as evidence against the hacker. The laptop does contain logs that indicate the hacker committed the crime, but the court ruled that the search of the apartment that resulted in police finding the laptop was unconstitutional. What admissibility criteria prevents Frank from introducing the laptop as evidence?

A. Materiality
B. Relevance
C. Hearsay
D. Competence

**Correct Answer:** D

**Explanation:** To be admissible, evidence must be relevant, material, and competent. The laptop in this case is clearly material because it contains logs related to the crime in question. It is also relevant because it provides evidence that ties the hacker to the crime. It is not competent because the evidence was not legally obtained.

---

## Q70
**Question:** Gordon suspects that a hacker has penetrated a system belonging to his company. The system does not contain any regulated information, and Gordon wishes to conduct an investigation on behalf of his company. He has permission from his supervisor to conduct the investigation. Which of the following statements is true?

A. Gordon is legally required to contact law enforcement before beginning the investigation.
B. Gordon may not conduct his own investigation.
C. Gordon's investigation may include examining the contents of hard disks, network traffic, and any other systems or information belonging to the company.
D. Gordon may ethically perform "hack back" activities after identifying the perpetrator.

**Correct Answer:** C

**Explanation:** Gordon may conduct his investigation as he wishes and use any information that is legally available to him, including information and systems belonging to his employer. There is no obligation to contact law enforcement. However, Gordon may not perform “hack back” activities because those may constitute violations of the law and/or (ISC)2 Code of Ethics.

---

## Q71
**Question:** Which one of the following tools provides an organization with the greatest level of protection against a software vendor going out of business?

A. Service level agreement
B. Escrow agreement
C. Mutual assistance agreement
D. PCI DSS compliance agreement

**Correct Answer:** B

**Explanation:** Software escrow agreements place a copy of the source code for a software package in the hands of an independent third party who will turn the code over to the customer if the vendor ceases business operations. Service level agreements, mutual assistance agreements, and compliance agreements all lose some or all of their effectiveness if the vendor goes out of business.

---

## Q72
**Question:** Fran is considering new human resources policies for her bank that will deter fraud. She plans to implement a mandatory vacation policy. What is typically considered the shortest effective length of a mandatory vacation?

A. Two days
B. Four days
C. One week
D. One month

**Correct Answer:** C

**Explanation:** Most security professionals recommend at least one, and preferably two, weeks of vacation to deter fraud. The idea is that fraudulent schemes will be uncovered during the time that the employee is away and does not have the access required to perpetuate a cover-up.

---

## Q73
**Question:** Which of the following events would constitute a security incident? (1) An attempted network intrusion; (2) A successful database intrusion; (3) A malware infection; (4) A violation of a confidentiality policy; (5) An unsuccessful attempt to remove information from a secured area.

A. 2, 3, and 4
B. 1, 2, and 3
C. 4 and 5
D. All of the above

**Correct Answer:** D

**Explanation:** Any attempt to undermine the security of an organization or violation of a security policy is a security incident. Each of the events described meets this definition and should be treated as an incident.

---

## Q74
**Question:** Which one of the following traffic types should not be blocked by an organization's egress filtering policy?

A. Traffic destined to a private IP address
B. Traffic with a broadcast destination
C. Traffic with a source address from an external network
D. Traffic with a destination address on an external network

**Correct Answer:** D

**Explanation:** Egress filtering scans outbound traffic for potential security policy violations. This includes traffic with a private IP address as the destination, traffic with a broadcast address as the destination, and traffic that has a falsified source address not belonging to the organization.

---

## Q75
**Question:** Allie is responsible for reviewing authentication logs on her organization's network. She does not have the time to review all logs, so she decides to choose only records where there have been four or more invalid authentication attempts. What technique is Allie using to reduce the size of the pool?

A. Sampling
B. Random selection
C. Clipping
D. Statistical analysis

**Correct Answer:** C

**Explanation:** The two main methods of choosing records from a large pool for further analysis are sampling and clipping. Sampling uses statistical techniques to choose a sample that is representative of the entire pool, while clipping uses threshold values to select those records that exceed a predefined threshold because they may be of most interest to analysts.

---

## Q76
**Question:** You are performing an investigation into a potential bot infection on your network and wish to perform a forensic analysis of the information that passed between different systems on your network and those on the Internet. You believe that the information was likely encrypted. You are beginning your investigation after the activity concluded. What would be the best and easiest way to obtain the source of this information?

A. Packet captures
B. Netflow data
C. Intrusion detection system logs
D. Centralized authentication records

**Correct Answer:** B

**Explanation:** Netflow data contains information on the source, destination, and size of all network communications and is routinely saved as a matter of normal activity. Packet capture data would provide relevant information, but it must be captured during the suspicious activity and cannot be re-created after the fact unless the organization is already conducting 100 percent packet capture, which is very rare. Additionally, the use of encryption limits the effectiveness of packet capture. Intrusion detection system logs would not likely contain relevant information because the encrypted traffic would probably not match intrusion signatures. Centralized authentication records would not contain information about network traffic.

---

## Q77
**Question:** Which one of the following tools helps system administrators by providing a standard, secure template of configuration settings for operating systems and applications?

A. Security guidelines
B. Security policy
C. Baseline configuration
D. Running configuration

**Correct Answer:** C

**Explanation:** Baseline configurations serve as the starting point for configuring secure systems and applications. They contain the security settings necessary to comply with an organization’s security policy and may then be customized to meet the specific needs of an implementation. While security policies and guidelines may contain information needed to secure a system, they do not contain a set of configuration settings that may be applied to a system. The running configuration of a system is the set of currently applied settings, which may or may not be secure.

---

## Q78
**Question:** What type of disaster recovery test activates the alternate processing facility and uses it to conduct transactions but leaves the primary site up and running?

A. Full interruption test
B. Parallel test
C. Checklist review
D. Tabletop exercise

**Correct Answer:** B

**Explanation:** During a parallel test, the team actually activates the disaster recovery site for testing, but the primary site remains operational. During a full interruption test, the team takes down the primary site and confirms that the disaster recovery site is capable of handling regular operations. The full interruption test is the most thorough test but also the most disruptive. The checklist review is the least disruptive type of disaster recovery test. During a checklist review, team members each review the contents of their disaster recovery checklists on their own and suggest any necessary changes. During a tabletop exercise, team members come together and walk through a scenario without making any changes to information systems.

---

## Q79
**Question:** During which phase of the incident response process would an analyst receive an intrusion detection system alert and verify its accuracy?

A. Response
B. Mitigation
C. Detection
D. Reporting

**Correct Answer:** C

**Explanation:** Both the receipt of alerts and the verification of their accuracy occur during the Detection phase of the incident response process.

---

## Q80
**Question:** In what virtualization model do full guest operating systems run on top of a virtualization platform?

A. Virtual machines
B. Software-defined networking
C. Virtual SAN
D. Application virtualization

**Correct Answer:** A

**Explanation:** Virtual machines run full guest operating systems on top of a host platform known as the hypervisor.

---

## Q81
**Question:** What level of RAID is also known as disk mirroring?

A. RAID-0
B. RAID-1
C. RAID-5
D. RAID-10

**Correct Answer:** B

**Explanation:** RAID level 1 is also known as disk mirroring. RAID-0 is called disk striping. RAID-5 is called disk striping with parity. RAID-10 is known as a stripe of mirrors.

---

## Q82
**Question:** Bruce is seeing quite a bit of suspicious activity on his network. It appears that an outside entity is attempting to connect to all of his systems using a TCP connection on port 22. What type of scanning is the outsider likely engaging in?

A. FTP scanning
B. Telnet scanning
C. SSH scanning
D. HTTP scanning

**Correct Answer:** C

**Explanation:** SSH uses TCP port 22, so this attack is likely an attempt to scan for open or weakly secured SSH servers. FTP uses ports 20 and 21. Telnet uses port 23, and HTTP uses port 80.

---

## Q83
**Question:** The historic ping of death attack is most similar to which of the following modern attack types?

A. SQL injection
B. Cross-site scripting
C. Buffer overflow
D. Brute-force password cracking

**Correct Answer:** C

**Explanation:** The ping of death attack placed more data than allowed by the specification in the payload of an ICMP echo request packet. This is similar to the modern-day buffer overflow attack where attackers attempt to place more data in a targeted system’s memory that consumes more space than is allocated for that data.

---

## Q84
**Question:** Roger recently accepted a new position as a security professional at a company that runs its entire IT infrastructure within an IaaS environment. Which one of the following would most likely be the responsibility of Roger's firm?

A. Configuring the network firewall
B. Applying hypervisor updates
C. Patching operating systems
D. Wiping drives prior to disposal

**Correct Answer:** C

**Explanation:** In an infrastructure as a service environment, the vendor is responsible for hardware- and network-related responsibilities. These include configuring network firewalls, maintaining the hypervisor, and managing physical equipment. The customer retains responsibility for patching operating systems on its virtual machine instances.

---

## Q85
**Question:** What technique can application developers use to test applications in an isolated virtualized environment before allowing them on a production network?

A. Penetration testing
B. Sandboxing
C. White box testing
D. Black box testing

**Correct Answer:** B

**Explanation:** Sandboxing is a technique where application developers (or the recipients of an untrusted application) may test the code in a virtualized environment that is isolated from production systems. White box testing, black box testing, and penetration testing are all common software testing techniques but do not require the use of an isolated system.

---

## Q86
**Question:** Gina is the firewall administrator for a small business and recently installed a new firewall. After seeing signs of unusually heavy network traffic, she checked the intrusion detection system, which reported that a SYN flood attack was under way. What firewall configuration change can Gina make to most effectively prevent this attack?

A. Block SYN from known IPs.
B. Block SYN from unknown IPs.
C. Enable SYN-ACK spoofing at the firewall.
D. Disable TCP.

**Correct Answer:** C

**Explanation:** While it may not immediately seem like the obvious answer, many firewalls have a built-in anti–SYN flood defense that responds to SYNs on behalf of protected systems. Once the remote system proves to be a legitimate connection by continuing the three-way handshake, the rest of the TCP session is passed through. If the connection proves to be an attack, the firewall handles the additional load using appropriate mitigation techniques. Blocking SYNs from known or unknown IP addresses is likely to cause issues with systems that should be able to connect, and turning off TCP will break most modern network services!

---

## Q87
**Question:** What type of trust relationship extends beyond the two domains participating in the trust to one or more of their subdomains?

A. Transitive trust
B. Inheritable trust
C. Nontransitive trust
D. Noninheritable trust

**Correct Answer:** A

**Explanation:** Transitive trusts go beyond the two domains directly involved in the trust relationship and extend to their subdomains.

---

## Q88
**Question:** Renee is a software developer who writes code in Node.js for her organization. The company is considering moving from a self-hosted Node.js environment to one where Renee will run her code on application servers managed by a cloud vendor. What type of cloud solution is Renee's company considering?

A. IaaS
B. CaaS
C. PaaS
D. SaaS

**Correct Answer:** C

**Explanation:** In a platform as a service solution, the customer supplies application code that the vendor then executes on its own infrastructure.

---

## Q89
**Question:** Timber Industries recently got into a dispute with a customer. During a meeting with his account representative, the customer stood up and declared, "There is no other solution. We will have to take this matter to court." He then left the room. When does Timber Industries have an obligation to begin preserving evidence?

A. Immediately
B. Upon receipt of a notice of litigation from opposing attorneys
C. Upon receipt of a subpoena
D. Upon receipt of a court order

**Correct Answer:** A

**Explanation:** Companies have an obligation to preserve evidence whenever they believe that the threat of litigation is imminent. The statement made by this customer that “we will have to take this matter to court” is a clear threat of litigation and should trigger the preservation of any related documents and records.

---

## Q90
**Question:** What legal protection prevents law enforcement agencies from searching a facility or electronic system without either probable cause or consent?

A. First Amendment
B. Fourth Amendment
C. Fifth Amendment
D. Fifteenth Amendment

**Correct Answer:** B

**Explanation:** The Fourth Amendment states, in part, that “the right of the people to be secure in their persons, houses, papers and effects, against unreasonable searches and seizures, shall not be violated, and no Warrants shall issue, but upon probable cause, supported by Oath or affirmation, and particularly describing the place to be searched, and the persons or things to be seized.” The First Amendment contains protections related to freedom of speech. The Fifth Amendment ensures that no person will be required to serve as a witness against themselves. The Fifteenth Amendment protects the voting rights of citizens.

---

## Q91
**Question:** Darcy is a computer security specialist who is assisting with the prosecution of a hacker. The prosecutor requests that Darcy give testimony in court about whether, in her opinion, the logs and other records in a case are indicative of a hacking attempt. What type of evidence is Darcy being asked to provide?

A. Expert opinion
B. Direct evidence
C. Real evidence
D. Documentary evidence

**Correct Answer:** A

**Explanation:** Expert opinion evidence allows individuals to offer their opinion based upon the facts in evidence and their personal knowledge. Expert opinion evidence may be offered only if the court accepts the witness as an expert in a particular field. Direct evidence is when witnesses testify about their direct observations. Real evidence consists of tangible items brought into court as evidence. Documentary evidence consists of written records used as evidence in court.

---

## Q92
**Question:** Which one of the following techniques is not commonly used to remove unwanted remnant data from magnetic tapes?

A. Physical destruction
B. Degaussing
C. Overwriting
D. Reformatting

**Correct Answer:** D

**Explanation:** The standard methods for clearing magnetic tapes, according to the NIST Guidelines for Media Sanitization, are overwriting the tape with nonsensitive data, degaussing, and physical destruction via shredding or incineration. Reformatting a tape does not remove remnant data.

---

## Q93
**Question:** What is the minimum number of disks required to implement RAID level 1?

A. One
B. Two
C. Three
D. Five

**Correct Answer:** B

**Explanation:** RAID level 1, also known as disk mirroring, uses two disks that contain identical information. If one disk fails, the other contains the data needed for the system to continue operation.

---

## Q94
**Question:** Jerome is conducting a forensic investigation and is reviewing database server logs to investigate query contents for evidence of SQL injection attacks. What type of analysis is he performing?

A. Hardware analysis
B. Software analysis
C. Network analysis
D. Media analysis

**Correct Answer:** B

**Explanation:** The analysis of application logs is one of the core tasks of software analysis. This is the correct answer because SQL injection attacks are application attacks.

---

## Q95
**Question:** Quantum Computing regularly ships tapes of backup data across the country to a secondary facility. These tapes contain confidential information. What is the most important security control that Quantum can use to protect these tapes?

A. Locked shipping containers
B. Private couriers
C. Data encryption
D. Media rotation

**Correct Answer:** C

**Explanation:** Quantum may choose to use any or all of these security controls, but data encryption is, by far, the most important control. It protects the confidentiality of data stored on the tapes, which are most vulnerable to theft while in transit between two secure locations.

---

## Q96
**Question:** Carolyn is concerned that users on her network may be storing sensitive information, such as Social Security numbers, on their hard drives without proper authorization or security controls. What technology can she use to best detect this activity?

A. IDS
B. IPS
C. DLP
D. TLS

**Correct Answer:** C

**Explanation:** Data loss prevention (DLP) systems may identify sensitive information stored on endpoint systems or in transit over a network. This is their primary purpose. Intrusion detection and prevention systems (IDS/IPS) may be used to identify some sensitive information using signatures built for that purpose, but this is not the primary role of those tools and they would not be as effective as DLP systems at this task. TLS is a network encryption protocol that may be used to protect sensitive information, but it does not have any ability to identify sensitive information.

---

## Q97
**Question:** Under what type of software license does the recipient of software have an unlimited right to copy, modify, distribute, or resell a software package?

A. GNU Public License
B. Freeware
C. Open source
D. Public domain

**Correct Answer:** D

**Explanation:** If software is released into the public domain, anyone may use it for any purpose, without restriction. All other license types contain at least some level of restriction.

---

## Q98
**Question:** In what type of attack do attackers manage to insert themselves into a connection between a user and a legitimate website?

A. Man-in-the-middle
B. Fraggle
C. Wardriving
D. Meet-in-the-middle

**Correct Answer:** A

**Explanation:** In a man-in-the-middle attack, attackers manage to insert themselves into a connection between a user and a legitimate website, relaying traffic between the two parties while eavesdropping on the connection. Although similarly named, the meet-in-the-middle attack is a cryptographic attack that does not necessarily involve connection tampering. Fraggle is a network-based denial of service attack using UDP packets. Wardriving is a reconnaissance technique for discovering open or weakly secured wireless networks.

---

## Q99
**Question:** Which one of the following techniques uses statistical methods to select a small number of records from a large pool for further analysis with the goal of choosing a set of records that is representative of the entire pool?

A. Clipping
B. Randomization
C. Sampling
D. Selection

**Correct Answer:** C

**Explanation:** The two main methods of choosing records from a large pool for further analysis are sampling and clipping. Sampling uses statistical techniques to choose a sample that is representative of the entire pool, while clipping uses threshold values to select those records that exceed a predefined threshold because they may be of most interest to analysts.

---

## Q100
**Question:** Which one of the following controls protects an organization in the event of a sustained period of power loss?

A. Redundant servers
B. Uninterruptible power supply (UPS)
C. Generator
D. RAID

**Correct Answer:** C

**Explanation:** Generators are capable of providing backup power for a sustained period of time in the event of a power loss, but they take time to activate. Uninterruptible power supplies (UPS) provide immediate, battery-driven power for a short period of time to cover momentary losses of power, which would not cover a sustained period of power loss. RAID and redundant servers are high-availability controls but do not cover power loss scenarios.

---

## Q101
**Question:** What concept from the Federal Rules of Civil Procedure (FCRP) helps to ensure that additional time and expense are not incurred as part of electronic discovery when the benefits do not outweigh the costs?

A. Tool-assisted review
B. Cooperation
C. Spoilation
D. Proportionality

**Correct Answer:** D

**Explanation:** The benefits of additional discovery must be proportional to the additional costs that they will require. This prevents additional discovery requests from becoming inordinately expensive, and the requester will typically have to justify these requests to the judge presiding over the case.

---

## Q102
**Question:** Anne wants to gather information about security settings as well as build an overall view of her organization's assets by gathering data about a group of Windows 10 workstations spread throughout her company. What Windows tool is best suited to this type of configuration management task?

A. SCCM
B. Group Policy
C. SCOM
D. A custom PowerShell script

**Correct Answer:** A

**Explanation:** System Center Configuration Manager (SCCM) provides this capability and is designed to allow administrators to evaluate the configuration status of Windows workstations and servers, as well as providing asset management data. SCOM is primarily used to monitor for health and performance, Group Policy can be used for a variety of tasks including deploying settings and software, and custom PowerShell scripts could do this but should not be required for a configuration check.

---

## Q103
**Question:** Scott is responsible for disposing of disk drives that have been pulled from his company's SAN as they are retired. Which of the following options should he avoid if the data on the SAN is considered highly sensitive by his organization?

A. Destroy them physically
B. Sign a contract with the SAN vendor that requires appropriate disposal and provides a certification process
C. Reformat each drive before it leaves the organization
D. Use a secure wipe tool like DBAN

**Correct Answer:** C

**Explanation:** Physical destruction, an appropriate contract with certification, and secure wiping are all reasonable options. In each case, a careful inventory and check should be done to ensure that each drive is handled appropriately. Reformatting drives can leave remnant data, making this a poor data lifecycle choice for drives that contain sensitive data.

---

## Q104
**Question:** What documentation is typically prepared after a postmortem review of an incident has been completed?

A. A lessons learned document
B. A risk assessment
C. A remediation list
D. A mitigation checklist

**Correct Answer:** A

**Explanation:** A lessons learned document is often created and distributed to involved parties after a postmortem review to ensure that those who were involved in the incident and others who may benefit from the knowledge are aware of what they can do to prevent future issues and to improve response in the event that one occurs.

---

## Q105
**Question:** Staff from Susan's company often travel internationally. Susan believes that they may be targeted for corporate espionage activities because of the technologies that her company is developing. What practice should Susan recommend that they adopt for connecting to networks while they travel?

A. Only connect to public Wi-Fi
B. Use a VPN for all connections
C. Only use websites that support TLS
D. Do not connect to networks while traveling

**Correct Answer:** B

**Explanation:** While it may be tempting to tell her staff to simply not connect to any network, Susan knows that they will need connectivity to do their work. Using a VPN to connect their laptops and mobile devices to a trusted network and ensuring that all traffic is tunneled through the VPN is her best bet to secure their Internet usage. Susan may also want to ensure that they take “clean” laptops and devices that do not contain sensitive information or documents and that those systems are fully wiped and reviewed when they return.

---

## Q106
**Question:** Matt wants to ensure that critical network traffic from systems throughout his company is prioritized over web browsing and social media use at this company. What technology can he use to do this?

A. VLANs
B. QoS
C. VPN
D. ISDN

**Correct Answer:** B

**Explanation:** Quality of service is a feature found on routers and other network devices that can prioritize specific network traffic. QoS policies define which traffic is prioritized, and traffic is then handled based on the policy.

---

## Q107
**Question:** John deploys his website to multiple regions using load balancers around the world through his cloud infrastructure as a service provider. What availability concept is he using?

A. Multiple processing sites
B. Warm sites
C. Cold sites
D. A honeynet

**Correct Answer:** A

**Explanation:** John’s design provides multiple processing sites, distributing load to multiple regions. Not only does this provide business continuity and disaster recovery functionality, but it also means that his design will be more resilient to denial of service attacks.

---

## Q108
**Question:** Lauren wants to ensure that her users only run software that her organization has approved. What technology should she deploy?

A. Blacklisting
B. Configuration management
C. Whitelisting
D. Graylisting

**Correct Answer:** C

**Explanation:** A whitelist of allowed applications will ensure that Lauren’s users can run only the applications that she preapproves. Blacklists would require her to maintain a list of every application that she doesn’t want to allow, which is an almost impossible task. Graylisting is not a technology option, and configuration management can be useful for making sure the right applications are on a PC but typically can’t directly prevent users from running undesired applications or programs.

---

## Q109
**Question:** When one of the employees of Alice's company calls in for support, she uses a code word that the company agreed to use if employees were being forced to perform an action. What is this scenario called?

A. Social engineering
B. Duress
C. Force majeure
D. Stockholm syndrome

**Correct Answer:** B

**Explanation:** Duress, or being under threat of violence or other constraints, is a concern for organizations such as banks, jewelry stores, or other organizations where an attacker may attempt to force an employee to perform actions. Organizations that expect that a scenario like this may occur will often use duress code words that let others know that they are performing actions under threat.

---
