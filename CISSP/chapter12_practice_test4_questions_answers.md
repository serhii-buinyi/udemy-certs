# Chapter 12: Practice Test 4 — Questions, Answers, Explanations

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition" — Chapter 12 questions (book pages 288-315) + Appendix answers (book pages 445-457).
Note: Questions that depend on an embedded image (e.g. a diagram, chart, or screenshot) are skipped per instruction and listed at the end.

---

## Q1
**Question:** What type of access control is intended to discover unwanted or unauthorized activity by providing information after the event has occurred?

A. Preventive
B. Corrective
C. Detective
D. Directive

**Correct Answer:** C

**Explanation:** Detective access controls operate after the fact and are intended to detect or discover unwanted access or activity. Preventive access controls are designed to prevent the activity from occurring, whereas corrective controls return an environment to its original status after an issue occurs. Directive access controls limit or direct the actions of subjects to ensure compliance with policies.

---

## Q2
**Question:** Which one of the following presents the most complex decoy environment for an attacker to explore during an intrusion attempt?

A. Honeypot
B. Darknet
C. Honeynet
D. Pseudo flaw

**Correct Answer:** C

**Explanation:** A honeypot is a decoy computer system used to bait intruders into attacking. A honeynet is a network of multiple honeypots that creates a more sophisticated environment for intruders to explore. A pseudoflaw is a false vulnerability in a system that may attract an attacker. A darknet is a segment of unused network address space that should have no network activity and, therefore, may be easily used to monitor for illicit activity.

---

**Scenario for Q3-5:** Ben's organization is adopting biometric authentication for their high-security building's access control system. A chart is provided showing two curves plotted against a "Sensitivity" x-axis and "Percent" y-axis: one curve labeled FAR (starting high and decreasing) and one labeled FRR (starting low and increasing), crossing at a point. Point A is marked on the chart to the right of the crossover (on the FRR curve, before it flattens), and point B is marked to the left of the crossover (on the FAR curve, before it flattens).

---

## Q3 [SKIPPED - see note below]

## Q4 [SKIPPED - see note below]

## Q5
**Question:** (Ben's biometric authentication scenario) What should Ben do if the FAR and FRR shown in this diagram does not provide an acceptable performance level for his organization's needs?

A. Adjust the sensitivity of the biometric devices.
B. Assess other biometric systems to compare them.
C. Move the CER.
D. Adjust the FRR settings in software.

**Correct Answer:** B

**Explanation:** CER is a standard used to assess biometric devices. If the CER for this device does not fit the needs of the organization, Ben should assess other biometric systems to find one with a lower CER. Sensitivity is already accounted for in CER charts, and moving the CER isn’t something Ben can do. FRR is not a setting in software, so Ben can’t use that as an option either.

---

## Q6
**Question:** Ed is tasked with protecting information about his organization's customers, including their name, Social Security number, birthdate, and place of birth, as well as a variety of other information. What is this information known as?

A. PHI
B. PII
C. Personal Protected Data
D. PID

**Correct Answer:** B

**Explanation:** Personally identifiable information (PII) can be used to distinguish a person’s identity. Personal health information (PHI) includes data like medical history, lab results, insurance information, and other details about a patient. Personal Protected Data is a made-up term, and PID is an acronym for process ID, the number associated with a running program or process.

---

## Q7 [SKIPPED - see note below]

## Q8
**Question:** Encapsulation is the core concept that enables what type of protocol?

A. Bridging
B. Multilayer
C. Hashing
D. Storage

**Correct Answer:** B

**Explanation:** Encapsulation creates both the benefits and potential issues with multilayer protocols. Bridging can use various protocols but does not rely on encapsulation. Hashing and storage protocols typically do not rely on encapsulation as a core part of their functionality.

---

## Q9
**Question:** Which one of the following is not a key principle of the COBIT framework for IT security control objectives?

A. Meeting stakeholder needs
B. Performing exhaustive analysis
C. Covering the enterprise end-to-end
D. Separating governance from management

**Correct Answer:** B

**Explanation:** The five COBIT principles are meeting stakeholder needs, covering the enterprise end-to-end, applying a single integrated framework, enabling a holistic approach, and separating governance from management.

---

## Q10
**Question:** Roscommon Enterprises is an Irish company that handles personal information. They exchange information with many other countries. Which of the following countries would trigger the onward transfer provisions of the EU-U.S. Privacy Shield?

A. United States
B. France
C. Italy
D. Germany

**Correct Answer:** A

**Explanation:** The onward transfer principle requires that organizations only exchange personal information with other organizations bound by the EU General Data Protection Regulation (GDPR) privacy principles. France, Italy, and Germany, as EU member states, are all bound by those principles. The United States does not have a comprehensive privacy law codifying those principles, so the onward transfer requirement applies.

---

## Q11
**Question:** Match each one of the numbered protocols with the most accurate lettered description. Use each answer exactly once.

Protocol:
1. TCP
2. UDP
3. DNS
4. ARP

Description:
A. Performs translations between MAC addresses and IP addresses
B. Performs translations between FQDNs and IP addresses
C. Transports data over a network in a connection-oriented fashion
D. Transports data over a network in a connectionless fashion

**Correct Answer:** 1=C, 2=D, 3=B, 4=A

**Explanation:** The protocols match with the descriptions as follows: 1.   TCP: C. Transports data over a network in a connection-oriented fashion. 2.   UDP: D. Transports data over a network in a connectionless fashion. 3.   DNS: B. Performs translations between FQDNs and IP addresses. 4.   ARP: A. Performs translations between MAC addresses and IP addresses. The Domain Name System (DNS) translates human-friendly fully qualified domain names (FQDNs) into IP addresses, making it possible to easily remember websites and hostnames. ARP is used to resolve IP addresses into MAC addresses. TCP and UDP are used to control the network traffic that travels between systems. TCP does so in a connection-oriented fashion using the three-way handshake, while UDP uses connectionless “best effort” delivery.

---

## Q12
**Question:** NIST Special Publication 800-53A describes four types of objects that can be assessed. If Ben is reviewing a password standard, which of the four types of objects is he assessing?

A. A mechanism
B. A specification
C. An activity
D. An individual

**Correct Answer:** B

**Explanation:** Ben is assessing a specification. Specifications are document-based artifacts like policies or designs. Activities are actions that support an information system that involves people. Mechanisms are the hardware-, software-, or firmware-based controls or systems in an information system, and an individual is one or more people applying specifications, mechanisms, or activities.

---

## Q13
**Question:** What process is typically used to ensure data security for workstations that are being removed from service but that will be resold or otherwise reused?

A. Destruction
B. Erasing
C. Sanitization
D. Clearing

**Correct Answer:** C

**Explanation:** When done properly, a sanitization process fully ensures that data is not remnant on the system before it is reused. Clearing and erasing can both be failure prone, and of course destruction wouldn’t leave a machine or device to reuse.

---

## Q14
**Question:** Colleen is conducting a software test that is evaluating code for both security flaws and usability issues. She is working with the application from an end-user perspective and referencing the source code as she works her way through the product. What type of testing is Colleen conducting?

A. White box
B. Blue box
C. Gray box
D. Black box

**Correct Answer:** C

**Explanation:** In a gray box test, the tester evaluates the software from a user perspective but has access to the source code as the test is conducted. White box tests also have access to the source code but perform testing from a developer’s perspective. Black box tests work from a user’s perspective but do not have access to source code. Blue boxes are a telephone hacking tool and not a software testing technique.

---

## Q15
**Question:** Harold is looking for a software development methodology that will help with a major issue he is seeing in his organization. Currently, developers and operations staff do not work together and are often seen as taking problems and "throwing them over the fence" to the other team. What technology management approach is designed to alleviate this problem?

A. ITIL
B. Lean
C. ITSM
D. DevOps

**Correct Answer:** D

**Explanation:** The DevOps approach to technology management seeks to integrate software development, operations, and quality assurance in a cohesive effort. It specifically attempts to eliminate the issue of “throwing problems over the fence” by building collaborative relationships between members of the IT team.

---

## Q16
**Question:** NIST Special Publication 800-92, the Guide to Computer Security Log Management, describes four types of common challenges to log management: many log sources, inconsistent log content, inconsistent timestamps, inconsistent log formats. Which of the following solutions is best suited to solving these issues?

A. Implement SNMP for all logging devices.
B. Implement a SIEM.
C. Standardize on the Windows event log format for all devices and use NTP.
D. Ensure that logging is enabled on all endpoints using their native logging formats and set their local time correctly.

**Correct Answer:** B

**Explanation:** A Security Information and Event Management (SIEM) tool is designed to centralize logs from many locations in many formats and to ensure that logs are read and analyzed despite differences between different systems and devices. The Simple Network Management Protocol (SNMP) is used for some log messaging but is not a solution that solves all of these problems. Most non-Windows devices, including network devices among others, are not designed to use the Windows event log format, although using NTP for time synchronization is a good idea. Finally, local logging is useful, but setting clocks individually will result in drift over time and won’t solve the issue with many log sources.

---

## Q17
**Question:** Mike has a flash memory card that he would like to reuse. The card contains sensitive information. What technique can he use to securely remove data from the card and allow its reuse?

A. Degaussing
B. Physical destruction
C. Overwriting
D. Reformatting

**Correct Answer:** C

**Explanation:** Mike should use overwriting to protect this device. While degaussing is a valid secure data removal technique, it would not be effective in this case, since degaussing works only on magnetic media. Physical destruction would prevent the reuse of the device. Reformatting is not a valid secure data removal technique.

---

## Q18
**Question:** Carlos is investigating the compromise of sensitive information in his organization. He believes that attackers managed to retrieve personnel information on all employees from the database and finds the following user-supplied input in a log entry for a web-based personnel management system:

`Collins'&1=1;--`

What type of attack took place?

A. SQL injection
B. Buffer overflow
C. Cross-site scripting
D. Cross-site request forgery

**Correct Answer:** A

**Explanation:** The single quotation mark in the input field is a telltale sign that this is a SQL injection attack. The quotation mark is used to escape outside the SQL code’s input field and the text that follows is used to directly manipulate the SQL command sent from the web application to the database.

---

## Q19
**Question:** Which one of the following is a detailed, step-by-step document that describes the exact actions that individuals must complete?

A. Policy
B. Standard
C. Guideline
D. Procedure

**Correct Answer:** D

**Explanation:** Procedures are formal, mandatory documents that provide detailed, step-by-step actions required from individuals performing a task.

---

## Q20
**Question:** What principle of relational databases ensures the permanency of transactions that have successfully completed?

A. Atomicity
B. Consistency
C. Isolation
D. Durability

**Correct Answer:** D

**Explanation:** Durability requires that once a transaction is committed to the database it must be preserved. Atomicity ensures that if any part of a database transaction fails, the entire transaction must be rolled back as if it never occurred. Consistency ensures that all transactions are consistent with the logical rules of the database, such as having a primary key. Isolation requires that transactions operate separately from each other.

---

## Q21
**Question:** Bryan has a set of sensitive documents that he would like to protect from public disclosure. He would like to use a control that, if the documents appear in a public forum, may be used to trace the leak back to the person who was originally given the document copy. What security control would best fulfill this purpose?

A. Digital signature
B. Document staining
C. Hashing
D. Watermarking

**Correct Answer:** D

**Explanation:** Watermarking alters a digital object to embed information about the source, in either a visible or hidden form. Digital signatures may identify the source of a document but they are easily removed. Hashing would not provide any indication of the document source, since anyone could compute a hash value. Document staining is not a security control.

---

## Q22
**Question:** Carlos is planning a design for a data center that will be constructed within a new four-story corporate headquarters. The building consists of a basement and three above-ground floors. What is the best location for the data center?

A. Basement
B. First floor
C. Second floor
D. Third floor

**Correct Answer:** C

**Explanation:** Data centers should be located in the core of a building. Locating it on lower floors makes it susceptible to flooding and physical break-ins. Locating it on the top floor makes it vulnerable to wind and roof damage.

---

## Q23
**Question:** Chris is an information security professional for a major corporation and, as he is walking into the building, he notices that the door to a secure area has been left ajar. Physical security does not fall under his responsibility, but he takes immediate action by closing the door and informing the physical security team of his action. What principle is Chris demonstrating?

A. Due care
B. Due diligence
C. Separation of duties
D. Informed consent

**Correct Answer:** A

**Explanation:** The due care principle states that an individual should react in a situation using the same level of care that would be expected from any reasonable person. It is a very broad standard. The due diligence principle is a more specific component of due care that states that an individual assigned a responsibility should exercise due care to complete it accurately and in a timely manner.

---

## Q24
**Question:** Which one of the following investigation types always uses the beyond-a-reasonable-doubt standard of proof?

A. Civil investigation
B. Criminal investigation
C. Operational investigation
D. Regulatory investigation

**Correct Answer:** B

**Explanation:** Criminal investigations have high stakes with severe punishment for the offender that may include incarceration. Therefore, they use the strictest standard of evidence of all investigations: beyond a reasonable doubt. Civil investigations use a preponderance-of-the-evidence standard. Regulatory investigations may use whatever standard is appropriate for the venue where the evidence will be heard. This may include the beyond-a-reasonable-doubt standard, but it is not always used in regulatory investigations. Operational investigations do not use a standard of evidence.

---

## Q25
**Question:** Which one of the following backup types does not alter the status of the archive bit on a file?

A. Full backup
B. Incremental backup
C. Partial backup
D. Differential backup

**Correct Answer:** D

**Explanation:** Differential backups do not alter the archive bit on a file, whereas incremental and full backups reset the archive bit to 0 after the backup completes. Partial backups are not a backup type.

---

## Q26
**Question:** What type of alternate processing facility contains the hardware necessary to restore operations but does not have a current copy of data?

A. Hot site
B. Warm site
C. Cold site
D. Mobile site

**Correct Answer:** B

**Explanation:** Warm sites contain the hardware necessary to restore operations but do not have a current copy of data.

---

## Q27
**Question:** Which one of the following terms describes a period of momentary high voltage?

A. Sag
B. Brownout
C. Spike
D. Surge

**Correct Answer:** C

**Explanation:** A power spike is a momentary period of high voltage. A surge is a prolonged period of high voltage. Sags and brownouts are periods of low voltage.

---

## Q28
**Question:** A web application accesses information in a database to retrieve user information. What is the web application acting as?

A. A subject
B. An object
C. A user
D. A token

**Correct Answer:** A

**Explanation:** Subjects are active entities that can access a passive object to retrieve information from or about an object. Subjects can also make changes to objects when they are properly authorized. Users are often subjects, but not all subjects are users.

---

## Q29
**Question:** The Open Shortest Path First (OSPF) protocol is a routing protocol that keeps a map of all connected remote networks and uses that map to select the shortest path to a remote destination. What type of routing protocol is OSPF?

A. Link state
B. Shortest path first
C. Link mapping
D. Distance vector

**Correct Answer:** A

**Explanation:** OSPF is a link state protocol. Link state protocols maintain a topographical map of all connected networks and preferentially select the shortest path to remote networks for traffic. A distance vector protocol would map the direction and distance in hops to a remote network, whereas shortest path first and link mapping are not types of routing protocols.

---

## Q30
**Question:** Which one of the following categories consists of first-generation programming languages?

A. Machine languages
B. Assembly languages
C. Compiled languages
D. Natural language

**Correct Answer:** A

**Explanation:** Machine languages are examples of first-generation programming languages. Second-generation languages include assembly languages. Third-generation languages include compiled languages. Fourth- and fifth-generation languages go beyond standard compiled languages to include natural languages and declarative approaches to programming.

---

**Scenario for Q31-35:** Concho Controls is a midsized business focusing on building automation systems. They host a set of local file servers in their on-premises data center that store customer proposals, building plans, product information, and other data that is critical to their business operations. Tara works in the Concho Controls IT department and is responsible for designing and implementing the organization's backup strategy, among other tasks. She currently conducts full backups every Sunday evening at 8 p.m. and differential backups on Monday through Friday at noon. Concho experiences a server failure at 3 p.m. on Wednesday. Tara rebuilds the server and wants to restore data from the backups.

---

## Q31
**Question:** (Concho Controls scenario) What backup should Tara apply to the server first?

A. Sunday's full backup
B. Monday's differential backup
C. Tuesday's differential backup
D. Wednesday's differential backup

**Correct Answer:** A

**Explanation:** Tara first must achieve a system baseline. She does this by applying the most recent full backup to the new system. This is Sunday’s full backup. Once Tara establishes this baseline, she may then proceed to apply differential backups to bring the system back to a more recent state.

---

## Q32
**Question:** (Concho Controls scenario) How many backups in total must Tara apply to the system to make the data it contains as current as possible?

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** B

**Explanation:** To restore the system to as current a state as possible, Tara must first apply Sunday’s full backup. She may then apply the most recent differential backup, from Wednesday at noon. Differential backups include all files that have changed since the most recent full backup, so the contents of Wednesday’s backup contain all of the data that would be contained in Monday and Tuesday’s backups, making the Monday and Tuesday backups irrelevant for this scenario.

---

## Q33
**Question:** (Concho Controls scenario) In this backup approach, some data may be irretrievably lost. How long is the time period where any changes made will have been lost?

A. 3 hours.
B. 5 hours.
C. 8 hours.
D. No data will be lost.

**Correct Answer:** A

**Explanation:** In this scenario, the differential backup was made at noon and the server failed at 3 p.m. Therefore, any data modified or created between noon and 3 p.m. will not be contained on any backup and will be irretrievably lost.

---

## Q34
**Question:** (Concho Controls scenario) If Tara followed the same schedule but switched the differential backups to incremental backups, how many backups in total would she need to apply to the system to make the data it contains as current as possible?

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** D

**Explanation:** By switching from differential to incremental backups, Tara’s weekday backups will only contain the information changed since the previous day. Therefore, she must apply all of the available incremental backups. She would begin by restoring the Sunday full backup and then apply the Monday, Tuesday, and Wednesday incremental backups.

---

## Q35
**Question:** (Concho Controls scenario) If Tara made the change from differential to incremental backups and we assume that the same amount of information changes each day, which one of the following files would be the largest?

A. Monday's incremental backup
B. Tuesday's incremental backup
C. Wednesday's incremental backup
D. All three will be the same size.

**Correct Answer:** D

**Explanation:** Each incremental backup contains only the information changed since the most recent full or incremental backup. If we assume that the same amount of information changes every day, each of the incremental backups would be roughly the same size.

---

## Q36
**Question:** Susan is conducting a STRIDE threat assessment by placing threats into one or more of the following categories: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege. As part of her assessment, she has discovered an issue that allows transactions to be modified between a web browser and the application server that it accesses. What STRIDE categorization(s) best fit this issue?

A. Tampering and Information Disclosure
B. Spoofing and Tampering
C. Tampering and Repudiation
D. Information Disclosure and Elevation of Privilege

**Correct Answer:** A

**Explanation:** Information that is modifiable between a client and a server also means that it is accessible, pointing to both tampering and information disclosure. Spoofing in STRIDE is aimed at credentials and authentication, and there is no mention of this in the question. Repudiation would require that proving who performed an action was important, and elevation of privilege would come into play if privilege levels were involved.

---

## Q37
**Question:** Bob has been tasked with writing a policy that describes how long data should be kept and when it should be purged. What concept does this policy deal with?

A. Data remanence
B. Record retention
C. Data redaction
D. Audit logging

**Correct Answer:** B

**Explanation:** Record retention ensures that data is kept and maintained as long as it is needed, and that it is purged when it is no longer necessary. Data remanence occurs when data is left behind after an attempt is made to remove it, whereas data redaction is not a technical term used to describe this effort. Finally, audit logging may be part of the records retained but doesn’t describe the lifecycle of data.

---

## Q38
**Question:** Which component of IPsec provides authentication, integrity, and nonrepudiation?

A. L2TP
B. Encapsulating Security Payload
C. Encryption Security Header
D. Authentication Header

**Correct Answer:** D

**Explanation:** The Authentication Header provides authentication, integrity, and nonrepudiation for IPsec connections. The Encapsulating Security Payload provides encryption and thus provides confidentiality. It can also provide limited authentication. L2TP is an independent VPN protocol, and Encryption Security Header is a made-up term.

---

## Q39
**Question:** Renee notices that a system on her network recently received connection attempts on all 65,536 TCP ports from a single system during a short period of time. What type of attack did Renee most likely experience?

A. Denial of service
B. Reconnaissance
C. Malicious insider
D. Compromise

**Correct Answer:** B

**Explanation:** The attack described in the scenario is a classic example of TCP scanning, a network reconnaissance technique that may precede other attacks. There is no evidence that the attack disrupted system availability, which would characterize a denial of service attack; that it was waged by a malicious insider; or that the attack resulted in the compromise of a system.

---

## Q40
**Question:** What type of Windows audit record describes events like an OS shutdown or a service being stopped?

A. An application log
B. A security log
C. A system log
D. A setup log

**Correct Answer:** C

**Explanation:** Windows system logs include reboots, shutdowns, and service state changes. Application logs record events generated by programs, security logs track events like logins and uses of rights, and setup logs track application setup.

---

## Q41
**Question:** In the ring protection model shown (a set of four concentric rings labeled, from innermost to outermost, Ring 0, Ring 1, Ring 2, and Ring 3), what ring does not run in privileged mode?

A. Ring 0
B. Ring 1
C. Ring 2
D. Ring 3

**Correct Answer:** D

**Explanation:** The kernel lies within the central ring, Ring 0. Ring 1 contains other operating system components. Ring 2 is used for drivers and protocols. User-level programs and applications run at Ring 3. Rings 0–2 run in privileged mode, whereas Ring 3 runs in user mode.

---

## Q42
**Question:** What level of RAID is also known as disk striping?

A. RAID 0
B. RAID 1
C. RAID 5
D. RAID 10

**Correct Answer:** A

**Explanation:** RAID level 0 is also known as disk striping. RAID 1 is called disk mirroring. RAID 5 is called disk striping with parity. RAID 10 is known as a stripe of mirrors.

---

## Q43
**Question:** Jacob executes an attack against a system using a valid but low-privilege user account by accessing a file pointer that the account has access to. After the access check, but before the file is opened, he quickly switches the file pointer to point to a file that the user account does not have access to. What type of attack is this?

A. TOCTOU
B. Permissions creep
C. Impersonation
D. Link swap

**Correct Answer:** A

**Explanation:** This is an example of a time of check/time of use, or TOC/TOU attack. It exploits the difference between the times when a system checks for permission to perform an action and when the action is actually performed. Permissions creep would occur if the account had gained additional rights over time as the other’s role or job changed. Impersonation occurs when an attacker pretends to be a valid user, and link swap is not a type of attack.

---

## Q44
**Question:** What is the minimum number of disks required to implement RAID level 0?

A. 1
B. 2
C. 3
D. 5

**Correct Answer:** B

**Explanation:** RAID 0, or disk striping, requires at least two disks to implement. It improves performance of the storage system but does not provide fault tolerance.

---

## Q45
**Question:** Fred's company wants to ensure the integrity of email messages sent via their central email servers. If the confidentiality of the messages is not critical, what solution should Fred suggest?

A. Digitally sign and encrypt all messages to ensure integrity.
B. Digitally sign but don't encrypt all messages.
C. Use TLS to protect messages, ensuring their integrity.
D. Use a hashing algorithm to provide a hash in each message to prove that it hasn't changed.

**Correct Answer:** B

**Explanation:** Fred’s company needs to protect integrity, which can be accomplished by digitally signing messages. Any change will cause the signature to be invalid. Encrypting isn’t necessary because the company does not want to protect confidentiality. TLS can provide in-transit protection but won’t protect integrity of the messages, and of course a hash used without a way to verify that the hash wasn’t changed won’t ensure integrity either.

---

## Q46
**Question:** The leadership at Susan's company has asked her to implement an access control system that can support rule declarations like "Only allow access to salespeople from managed devices on the wireless network between 8 a.m. and 6 p.m." What type of access control system would be Susan's best choice?

A. ABAC
B. RBAC
C. DAC
D. MAC

**Correct Answer:** A

**Explanation:** An attribute-based access control (ABAC) system will allow Susan to specify details about subjects, objects, and access, allowing granular control. Although a rule-based access control system (RBAC) might allow this, the attribute-based access control system can be more specific and thus is more flexible. Discretionary access control (DAC) would allow object owners to make decisions, and mandatory access controls (MACs) would use classifications; neither of these capabilities was described in the requirements.

---

## Q47
**Question:** What type of communications rely on a timing mechanism using either an independent clock or a time stamp embedded in the communications?

A. Analog
B. Digital
C. Synchronous
D. Asynchronous

**Correct Answer:** C

**Explanation:** Synchronous communications use a timing or clock mechanism to control the data stream. This can permit very fast communication.

---

## Q48
**Question:** Chris is deploying a gigabit Ethernet network using Category 6 cable between two buildings. What is the maximum distance he can run the cable according to the Category 6 standard?

A. 50 meters
B. 100 meters
C. 200 meters
D. 300 meters

**Correct Answer:** B

**Explanation:** The maximum allowed length of a Cat 6 cable is 100 meters, or 328 feet. Long distances are typically handled by a fiber run or by using network devices like switches or repeaters.

---

## Q49
**Question:** Howard is a security analyst working with an experienced computer forensics investigator. The investigator asks him to retrieve a forensic drive controller, but Howard cannot locate a device in the storage room with this name. What is another name for a forensic drive controller?

A. RAID controller
B. Write blocker
C. SCSI terminator
D. Forensic device analyzer

**Correct Answer:** B

**Explanation:** One of the main functions of a forensic drive controller is preventing any command sent to a device from modifying data stored on the device. For this reason, forensic drive controllers are also often referred to as write blockers.

---

## Q50
**Question:** The web application that Saria's development team is working on needs to provide secure session management that can prevent hijacking of sessions using the cookies that the application relies on. Which of the following techniques would be the best for her to recommend to prevent this?

A. Set the Secure attribute for the cookies, thus forcing TLS.
B. Set the Domain cookie attribute to example.com to limit cookie access to servers in the same domain.
C. Set the Expires cookie attribute to less than a week.
D. Set the HTTPOnly attribute to require only unencrypted sessions.

**Correct Answer:** A

**Explanation:** Setting the Secure cookie will only allow cookies to be sent via HTTPS TLS or SSL sessions, preventing man-in-the-middle attacks that target cookies. The rest of the settings are problematic: Cookies are vulnerable to DNS spoofing. Domain cookies should usually have the narrowest possible scope, which is actually accomplished by not setting the Domain cookie. This allows only the originating server to access the cookie. Cookies without the Expires or Max-age attributes are ephemeral and will only be kept for the session, making them less vulnerable than stored cookies. Normally, the HTTPOnly attribute is a good idea, but it prevents scripting rather than requiring unencrypted HTTP sessions.

---

## Q51
**Question:** Ben's company has recently retired their fleet of multifunction printers. Their information security team has expressed concerns that the printers contain hard drives and that they may still have data from scans and print jobs. What is the technical term for this issue?

A. Data pooling
B. Failed clearing
C. Data permanence
D. Data remanence

**Correct Answer:** D

**Explanation:** Data remanence describes data that is still on media after an attempt has been made to remove it. Failed clearing and data pooling are not technical terms, and data permanence describes how long data lasts.

---

## Q52
**Question:** What access control scheme labels subjects and objects, and allows subjects to access objects when the labels match?

A. DAC
B. MAC
C. Rule-based access control (RBAC)
D. Role-based access control (RBAC)

**Correct Answer:** B

**Explanation:** Mandatory access control (MAC) applies labels to subjects and objects and allows subjects to access objects when their labels match. Discretionary access control (DAC) is controlled by the owner of objects, rule-based access control applies rules throughout a system, and role-based access control bases rights on roles, which are often handled as groups of users.

---

## Q53
**Question:** A cloud-based service that provides account provisioning, management, authentication, authorization, reporting, and monitoring capabilities is known as what type of service?

A. PaaS
B. IDaaS
C. IaaS
D. SaaS

**Correct Answer:** B

**Explanation:** Identity as a service (IDaaS) provides capabilities such as account provisioning, management, authentication, authorization, reporting, and monitoring. Platform as a service (PaaS), infrastructure as a service (IaaS), and software as a service (SaaS).

---

## Q54
**Question:** Sally wants to secure her organization's VoIP systems. Which of the following attacks is one that she shouldn't have to worry about?

A. Eavesdropping
B. Denial of service
C. Blackboxing
D. Caller ID spoofing

**Correct Answer:** C

**Explanation:** Eavesdropping, denial of service attacks, and Caller ID spoofing are all common VoIP attacks. Blackboxing is a made-up answer, although various types of colored boxes were associated with phone phreaking.

---

## Q55
**Question:** Marty discovers that the access restrictions in his organization allow any user to log into the workstation assigned to any other user, even if they are from completely different departments. This type of access most directly violates which information security principle?

A. Separation of duties
B. Two-person control
C. Need to know
D. Least privilege

**Correct Answer:** D

**Explanation:** This broad access may indirectly violate all of the listed security principles, but it is most directly a violation of least privilege because it grants users privileges that they do not need for their job functions.

---

## Q56
**Question:** Fred needs to transfer files between two servers on an untrusted network. Since he knows the network isn't trusted, he needs to select an encrypted protocol that can ensure that his data remains secure. What protocol should he choose?

A. SSH
B. TCP
C. SFTP
D. IPsec

**Correct Answer:** C

**Explanation:** The Secure File Transfer Protocol (SFTP) is specifically designed for encrypted file transfer. SSH is used for secure command-line access, whereas TCP is one of the bundles of Internet protocols commonly used to transmit data across a network. IPsec could be used to create a tunnel to transfer the data but is not specifically designed for file transfer.

---

## Q57
**Question:** Chris uses a packet sniffer to capture traffic from a TACACS+ server. What protocol should he monitor, and what data should he expect to be readable?

A. UDP; none—TACACS+ encrypts the full session
B. TCP; none—TACACS+ encrypts the full session
C. UDP; all but the username and password, which are encrypted
D. TCP; all but the username and password, which are encrypted

**Correct Answer:** B

**Explanation:** TACACS+ uses TCP and encrypts the entire session, unlike RADIUS, which only encrypts the password and operates via UDP.

---

## Q58 [SKIPPED - see note below]

## Q59 [SKIPPED - see note below]

## Q60 [SKIPPED - see note below]

## Q61
**Question:** What does a service ticket (ST) provide in Kerberos authentication?

A. It serves as the authentication host.
B. It provides proof that the subject is authorized to access an object.
C. It provides proof that a subject has authenticated through a KDC and can request tickets to access other objects.
D. It provides ticket granting services.

**Correct Answer:** B

**Explanation:** The service ticket in Kerberos authentication provides proof that a subject is authorized to access an object. Ticket granting services are provided by the TGS. Proof that a subject has authenticated and can request tickets to other objects uses ticket-granting tickets, and authentication host is a made-up term.

---

## Q62
**Question:** A password that requires users to answer a series of questions like "What is your mother's maiden name?" or "What is your favorite color?" is known as what type of password?

A. A passphrase
B. Multifactor passwords
C. Cognitive passwords
D. Password reset questions

**Correct Answer:** C

**Explanation:** A series of questions that the user has previously provided the answer to or which the user knows the answers to like the questions listed is known as a cognitive password. A passphrase consists of a phrase or series of words, whereas multifactor authentication consists of two or more authenticators, like a password and a biometric factor or a onetime token-based code.

---

## Q63
**Question:** CDMA, GSM, and IDEN are all examples of what generation of cellular technology?

A. 1G
B. 2G
C. 3G
D. 4G

**Correct Answer:** B

**Explanation:** CDMA, GSM, and IDEN are all 2G technologies. EDGE, DECT, and UTMS are all examples of 3G technologies, whereas 4G technologies include WiMax, LTE, and IEE 802.20 mobile broadband.

---

## Q64
**Question:** Which one of the following fire suppression systems poses the greatest risk of accidental discharge that damages equipment in a data center?

A. Closed head
B. Dry pipe
C. Deluge
D. Preaction

**Correct Answer:** A

**Explanation:** Dry pipe, deluge, and preaction systems all use pipes that remain empty until the system detects signs of a fire. Closed-head systems use pipes filled with water that may damage equipment if there is damage to a pipe.

---

## Q65
**Question:** Lauren's healthcare provider maintains such data as details about her health, treatments, and medical billing. What type of data is this?

A. Protected Health Information
B. Personally Identifiable Information
C. Protected Health Insurance
D. Individual Protected Data

**Correct Answer:** A

**Explanation:** Protected Health Information (PHI) is defined by HIPAA to include health information used by healthcare providers, like medical treatment, history, and billing. Personally Identifiable Information is information that can be used to identify an individual, which may be included in the PHI but isn’t specifically this type of data. Protected Health Insurance and Individual Protected Data are both made-up terms.

---

## Q66
**Question:** What type of code review is best suited to identifying business logic flaws?

A. Mutational fuzzing
B. Manual
C. Generational fuzzing
D. Interface testing

**Correct Answer:** B

**Explanation:** Manual testing uses human understanding of business logic to assess program flow and responses. Mutation or generational fuzzing will help determine how the program responds to expected inputs but does not test the business logic. Interface testing ensures that data exchange between modules works properly but does not focus on the logic of the program or application.

---

## Q67
**Question:** Something you know is an example of what type of authentication factor?

A. Type 1
B. Type 2
C. Type 3
D. Type 4

**Correct Answer:** A

**Explanation:** A Type 1 authentication factor is something you know. A Type 2 authentication factor is something you have, like a smartcard or hardware token. A Type 3 authentication factor is something you are, like a biometric identifier. There is no such thing as a Type 4 authentication factor.

---

## Q68
**Question:** Saria is the system owner for a healthcare organization. What responsibilities does she have related to the data that resides on or is processed by the systems she owns?

A. She has to classify the data.
B. She has to make sure that appropriate security controls are in place to protect the data.
C. She has to grant appropriate access to personnel.
D. She bears sole responsibility for ensuring that data is protected at rest, in transit, and in use.

**Correct Answer:** B

**Explanation:** System owners have to ensure that the systems they are responsible for are properly labeled based on the highest level of data that their system processes, and they have to ensure that appropriate security controls are in place on those systems. System owners also share responsibility for data protection with data owners. Administrators grant appropriate access, whereas data owners own the classification process.

---

## Q69
**Question:** During software testing, Jack diagrams how a hacker might approach the application he is reviewing and determines what requirements the hacker might have. He then tests how the system would respond to the attacker's likely behavior. What type of testing is Jack conducting?

A. Misuse case testing
B. Use case testing
C. Hacker use case testing
D. Static code analysis

**Correct Answer:** A

**Explanation:** Jack is performing misuse case analysis, a process that tests code based on how it would perform if it was misused instead of used properly. Use case testing tests valid use cases, whereas static code analysis involves reviewing the code itself for flaws rather than testing the live software. Hacker use case testing isn’t an industry term for a type of testing.

---

## Q70
**Question:** When a vendor develops a product that they wish to submit for Common Criteria evaluation, what do they complete to describe the claims of security for their product?

A. PP
B. ITSEC
C. TCSEC
D. ST

**Correct Answer:** D

**Explanation:** Vendors complete security targets (STs) to describe the controls that exist within their product. During the review process, reviewers compare those STs to the entity’s Protection Profile (PP) to determine whether the product meets the required security controls.

---

## Q71
**Question:** Chris has been assigned to scan a system on all of its possible TCP and UDP ports. How many ports of each type must he scan to complete his assignment?

A. 65,536 TCP ports and 32,768 UDP ports
B. 1024 common TCP ports and 32,768 ephemeral UDP ports
C. 65,536 TCP and 65,536 UDP ports
D. 16,384 TCP ports, and 16,384 UDP ports

**Correct Answer:** C

**Explanation:** Both TCP and UDP port numbers are a 16-digit binary number, which means there can be 216 ports, or 65,536 ports, numbered from 0 to 65,535.

---

## Q72
**Question:** CVE and the NVD both provide information about what?

A. Vulnerabilities
B. Markup languages
C. Vulnerability assessment tools
D. Penetration testing methodologies

**Correct Answer:** A

**Explanation:** MITRE’s Common Vulnerabilities and Exploits (CVE) dictionary and NIST’s National Vulnerability Database (NVD) both provide information about vulnerabilities.

---

## Q73
**Question:** What is the highest level of the military classification scheme?

A. Secret
B. Confidential
C. SBU
D. Top Secret

**Correct Answer:** D

**Explanation:** The military classification scheme contains three major levels. They are, in descending order of sensitivity: Top Secret, Secret, and Confidential. Unclassified is a default, and not a classification, whereas Sensitive But Unclassified (SBU) has been replaced with Controlled Unclassified Information (CUI).

---

## Q74
**Question:** In what type of trusted recovery process does the system recover against one or more failure types without administrator intervention while protecting itself against data loss?

A. Automated recovery
B. Manual recovery
C. Function recovery
D. Automated recovery without undue data loss

**Correct Answer:** D

**Explanation:** In an automated recovery, the system can recover itself against one or more failure types. In an automated recovery without undue loss, the system can recover itself against one or more failure types and also preserve data against loss. In function recovery, the system can restore functional processes automatically. In a manual recovery approach, the system does not fail into a secure state but requires an administrator to manually restore operations.

---

## Q75
**Question:** What three important items should be considered if you are attempting to control the strength of signal for a wireless network as well as where it is accessible?

A. Antenna placement, antenna type, antenna power levels
B. Antenna design, power levels, use of a captive portal
C. Antenna placement, antenna design, use of a captive portal
D. Power levels, antenna placement, FCC minimum strength requirements

**Correct Answer:** A

**Explanation:** Antenna placement, antenna design, and power level control are the three important factors in determining where a signal can be accessed and how usable it is. A captive portal can be used to control user logins, and antenna design is part of antenna types. The FCC does provide maximum broadcast power guidelines but does not require a minimum power level.

---

## Q76
**Question:** What is the best way to ensure that data is unrecoverable from a SSD?

A. Use the built-in erase commands
B. Use a random pattern wipe of 1s and 0s
C. Physically destroy the drive
D. Degauss the drive

**Correct Answer:** C

**Explanation:** Physically destroying the drive is the best way to ensure that there is no remnant data on the drive. SSDs are flash media, which means that you can’t degauss them, whereas both random pattern writes and the built-in erase commands have been shown to be problematic due to the wear leveling built into SSDs as well as differences in how they handle erase commands.

---

## Q77
**Question:** Alice sends a message to Bob and wants to ensure that Mal, a third party, does not read the contents of the message while in transit. What goal of cryptography is Alice attempting to achieve?

A. Confidentiality
B. Integrity
C. Authentication
D. Nonrepudiation

**Correct Answer:** A

**Explanation:** Confidentiality ensures that data cannot be read by unauthorized individuals while stored or in transit.

---

## Q78
**Question:** Which one of the following metrics specifies the amount of time that business continuity planners find acceptable for the restoration of service after a disaster?

A. MTD
B. RTO
C. RPO
D. MTO

**Correct Answer:** B

**Explanation:** The recovery time objective (RTO) is the amount of time that it may take to restore a service after a disaster without unacceptable impact on the business. The RTO for each service is identified during a business impact assessment.

---

## Q79
**Question:** Gary would like to examine the text of a criminal law on computer fraud to determine whether it applies to a recent act of hacking against his company. Where should he go to read the text of the law?

A. Code of Federal Regulations
B. Supreme Court rulings
C. Compendium of Laws
D. United States Code

**Correct Answer:** D

**Explanation:** The United States Code (USC) contains the text of all federal criminal and civil laws passed by the legislative branch and signed by the president (or where the president’s veto was overruled by Congress).

---

## Q80
**Question:** James has opted to implement a NAC solution that uses a post-admission philosophy for its control of network connectivity. What type of issues can't a strictly post-admission policy handle?

A. Out-of-band monitoring
B. Preventing an unpatched laptop from being exploited immediately after connecting to the network
C. Denying access when user behavior doesn't match an authorization matrix
D. Allowing user access when user behavior is allowed based on an authorization matrix

**Correct Answer:** B

**Explanation:** A post-admission philosophy allows or denies access based on user activity after connection. Since this doesn’t check the status of a machine before it connects, it can’t prevent the exploit of the system immediately after connection. This doesn’t preclude out-of-band or in-band monitoring, but it does mean that a strictly post-admission policy won’t handle system checks before the systems are admitted to the network.

---

## Q81
**Question:** Ben has built an access control list that lists the objects that his users are allowed to access. When users attempt to access an object that they don't have rights to, they are denied access, even though there isn't a specific rule that prevents it. What access control principle is key to this behavior?

A. Least privilege
B. Implicit deny
C. Explicit deny
D. Final rule fall-through

**Correct Answer:** B

**Explanation:** The principle of implicit denial states that any action that is not explicitly allowed is denied. This is an important concept for firewall rules and other access control systems. Implementing least privilege ensures that subjects have only the rights they need to accomplish their job. While explicit deny and final rule fall-through may sound like important access control concepts, neither is.

---

## Q82
**Question:** Mary is a security risk analyst for an insurance company. She is currently examining a scenario where a hacker might use a SQL injection attack to deface a web server due to a missing patch in the company's web application. In this scenario, what is the risk?

A. Unpatched web application
B. Web defacement
C. Hacker
D. Operating system

**Correct Answer:** B

**Explanation:** Risks are the combination of a threat and a vulnerability. Threats are the external forces seeking to undermine security, such as the hacker in this case. Vulnerabilities are the internal weaknesses that might allow a threat to succeed. In this case, web defacement is the risk. In this scenario, if the hacker attempts a SQL injection attack (threat) against the unpatched server (vulnerability), the result is website defacement (risk).

---

## Q83 [SKIPPED - see note below]

## Q84
**Question:** Val is attempting to review security logs but is overwhelmed by the sheer volume of records maintained in her organization's central log repository. What technique can she use to select a representative set of records for further review?

A. Statistical sampling.
B. Clipping.
C. Choose the first 5% of records from each day.
D. Choose 5% of records from the middle of the day.

**Correct Answer:** A

**Explanation:** Val can use statistical sampling techniques to choose a set of records for review that are representative of the entire day’s data. Clipping chooses only records that exceed a set threshold, so it is not a representative sample. Choosing records based on the time they are recorded may not produce a representative sample because it may capture events that occur at the same time each day and miss many events that simply don’t occur during the chosen time period.

---

## Q85
**Question:** In Jen's job as the network administrator for an industrial production facility, she is tasked with ensuring that the network is not susceptible to electromagnetic interference due to the large motors and other devices running on the production floor. What type of network cabling should she choose if this concern is more important than cost and difficulty of installation?

A. 10Base2
B. 100BaseT
C. 1000BaseT
D. Fiber-optic

**Correct Answer:** D

**Explanation:** Fiber-optic cable is more expensive and can be much harder to install than stranded copper cable or coaxial cable, but it isn’t susceptible to electromagnetic interference (EMI). That makes it a great solution for Jen’s problem, especially if she is deploying EMI-hardened systems to go with her EMI-resistant network cables.

---

**Scenario for Q86-89:** Jasper Diamonds is a jewelry manufacturer that markets and sells custom jewelry through their website. Bethany is the manager of Jasper's software development organization, and she is working to bring the company into line with industry standard practices. She is developing a new change management process for the organization and wishes to follow commonly accepted approaches.

---

## Q86
**Question:** (Jasper Diamonds scenario) Bethany would like to put in place controls that provide an organized framework for company employees to suggest new website features that her team will develop. What change management process facilitates this?

A. Configuration control
B. Change control
C. Release control
D. Request control

**Correct Answer:** D

**Explanation:** The request control process provides an organized framework within which users can request modifications, managers can conduct cost/benefit analyses, and developers can prioritize tasks.

---

## Q87
**Question:** (Jasper Diamonds scenario) Bethany would also like to create a process that helps multiple developers work on code at the same time. What change management process facilitates this?

A. Configuration control
B. Change control
C. Release control
D. Request control

**Correct Answer:** B

**Explanation:** Change control provides an organized framework within which multiple developers can create and test solutions prior to rolling them out into a production environment.

---

## Q88
**Question:** (Jasper Diamonds scenario) Bethany is working with her colleagues to conduct user acceptance testing. What change management process includes this task?

A. Configuration control
B. Change control
C. Release control
D. Request control

**Correct Answer:** C

**Explanation:** Release control includes acceptance testing to ensure that any alterations to end-user work tasks are understood and functional.

---

## Q89
**Question:** (Jasper Diamonds scenario) Bethany noticed that some problems arise when system administrators update libraries without informing developers. What change management process can assist with this problem?

A. Configuration control
B. Change control
C. Release control
D. Request control

**Correct Answer:** A

**Explanation:** Configuration control ensures that changes to software versions are made in accordance with the change control and configuration management process. Updates can be made only from authorized distributions in accordance with those policies.

---

## Q90
**Question:** Ben has written the password hashing system for the web application he is building. His hashing code function for passwords results in the following process for a series of passwords: each password is concatenated with the same fixed salt value (07C98BFE4CF67B0BFE2643B5B22E2D7D) before hashing, so hash(password1 + salt) and hash(password2 + salt) both use that identical salt and produce different digests. What flaw has Ben introduced with his hashing implementation?

A. Plaintext salting
B. Salt reuse
C. Use of a short salt
D. Poor salt algorithm selection

**Correct Answer:** B

**Explanation:** Ben is reusing his salt. When the same salt is used for each hash, all users with the same password will have the same hash, and the attack can either attempt to steal the salt or may attempt to guess the salt by targeting the most frequent hash occurrences based on commonly used passwords. Short salts are an issue, but the salts used here are 32 bytes (256 bits) long. There is no salting algorithm used or mentioned here; salt is an added value for a hash, and plaintext salting is a made-up term.

---

## Q91
**Question:** Which one of the following is an example of risk transference?

A. Building a guard shack
B. Purchasing insurance
C. Erecting fences
D. Relocating facilities

**Correct Answer:** B

**Explanation:** Risk transference involves actions that shift risk from one party to another. Purchasing insurance is an example of risk transference because it moves risk from the insured to the insurance company.

---

## Q92
**Question:** What protocol takes the place of certificate revocation lists and adds real-time status verification?

A. RTCP
B. RTVP
C. OCSP
D. CSRTP

**Correct Answer:** C

**Explanation:** The Online Certificate Status Protocol (OCSP) eliminates the latency inherent in the use of certificate revocation lists by providing a means for real-time certificate verification.

---

## Q93
**Question:** Jim performs lexical analysis on a program and produces control flow graphs. What type of software testing is he performing?

A. Dynamic
B. Fuzzing
C. Manual
D. Static

**Correct Answer:** D

**Explanation:** Static code analysis uses techniques like control flow graphs, lexical analysis, and data flow analysis to assess code without running it. Dynamic code analysis runs code on a real or virtual processor and uses actual inputs for testing. Fuzzing provides unexpected or invalid input to test how programs handle input outside the norm. Manual analysis is performed by reading code line by line to identify bugs or other issues.

---

## Q94
**Question:** What process makes TCP a connection-oriented protocol?

A. It works via network connections.
B. It uses a handshake.
C. It monitors for dropped connections.
D. It uses a complex header.

**Correct Answer:** B

**Explanation:** TCP’s use of a handshake process to establish communications makes it a connection-oriented protocol. TCP does not monitor for dropped connections, nor does the fact that it works via network connections make it connection-oriented.

---

## Q95
**Question:** What LDAP operation includes authentication to the LDAP server?

A. Bind
B. Auth
C. StartLDAP
D. AuthDN

**Correct Answer:** A

**Explanation:** The LDAP bind operation authenticates and specifies the LDAP protocol version. Auth, StartLDAP, and AuthDN operations do not exist in the LDAP protocol.

---

## Q96
**Question:** You are conducting a qualitative risk assessment for your organization. The two important risk elements that should weigh most heavily in your analysis of risk are probability and ________.

A. Likelihood
B. History
C. Impact
D. Cost

**Correct Answer:** C

**Explanation:** The two most important elements of a qualitative risk assessment are determining the probability and impact of each risk upon the organization. Likelihood is another word for probability. Cost should be taken into account but is only one element of impact, which also includes reputational damage, operational disruption, and other ill effects.

---

## Q97
**Question:** Using the OSI model, what format does the Data Link layer use to format messages received from higher up the stack?

A. A datastream
B. A frame
C. A segment
D. A datagram

**Correct Answer:** B

**Explanation:** When a message reaches the Data Link layer, it is called a frame. Data streams exist at the Application, Presentation, and Session layers, whereas segments and datagrams exist at the Transport layer (for TCP and UDP, respectively).

---

## Q98
**Question:** What is the maximum penalty that may be imposed by an (ISC)2 peer review board when considering a potential ethics violation?

A. Revocation of certification
B. Termination of employment
C. Financial penalty
D. Suspension of certification

**Correct Answer:** A

**Explanation:** If the (ISC)2 peer review board finds that a certified individual has violated the (ISC)2 code of ethics, the board may revoke their certification. The board is not able to terminate an individual’s employment or assess financial penalties.

---

## Q99
**Question:** Which one of the following statements about the SDLC is correct?

A. The SDLC requires the use of an iterative approach to software development.
B. The SDLC requires the use of a sequential approach to software development.
C. The SDLC does not include training for end users and support staff.
D. The waterfall methodology is compatible with the SDLC.

**Correct Answer:** D

**Explanation:** SDLC approaches include steps to provide operational training for support staff as well as end-user training. The SDLC may use one of many development models, including the waterfall and spiral models. The SDLC does not mandate the use of an iterative or sequential approach; it allows for either approach.

---

## Q100 [SKIPPED - see note below]

## Q101
**Question:** Susan is setting up the network for a local coffee house and wants to ensure that users have to authenticate using an email address and agree to the coffee house's acceptable use policy before being allowed on the network. What technology should she use to do this?

A. 802.11
B. NAC
C. A captive portal
D. A wireless gateway

**Correct Answer:** C

**Explanation:** Captive portals are designed to show a page that can require actions like accepting an agreement or recording an email address before connecting clients to the Internet. NAC is designed to verify whether clients meet a security profile, which doesn’t match the needs of most coffee shops. A wireless gateway is a tool to access a cellular or other network, rather than a way to interact with users before they connect, and 802.11 is the family of IEEE wireless standards.

---

## Q102
**Question:** What is another term for active monitoring?

A. Synthetic
B. Passive
C. Reactive
D. Span-based

**Correct Answer:** A

**Explanation:** Active monitoring is also known as synthetic monitoring and relies on prerecorded or generated traffic to test systems for performance and other issues. Passive monitoring uses span ports, network taps, or similar technologies to capture actual traffic for analysis. Reactive monitoring is not a commonly used industry term.

---

## Q103
**Question:** The TCP header is made up of elements such as the source port, destination port, sequence number, and others. How many bytes long is the TCP header?

A. 8 bytes
B. 20-60 bytes
C. 64 bytes
D. 64-128 bytes

**Correct Answer:** B

**Explanation:** TCP headers can be 20 to 60 bytes long depending on options that are set.

---

**Scenario for Q104-106:** The company that Fred works for is reviewing the security of their company-issued cell phones. They issue 4G-capable smartphones running Android and iOS and use a mobile device management solution to deploy company software to the phones. The mobile device management software also allows the company to remotely wipe the phones if they are lost.

---

## Q104
**Question:** (Fred's cell phone scenario) What security considerations should Fred's company require for sending sensitive data over the cellular network?

A. They should use the same requirements as data over any public network.
B. Cellular provider networks are private networks and should not require special consideration.
C. Encrypt all traffic to ensure confidentiality.
D. Require the use of WAP for all data sent from the phone.

**Correct Answer:** A

**Explanation:** Cellular networks have the same issues that any public network does. Encryption requirements should match those that the organization selects for other public networks like hotels, conference Wi-Fi, and similar scenarios. Encrypting all data is difficult and adds overhead, so it should not be the default answer unless the company specifically requires it. WAP is a dated wireless application protocol and is not in broad use; requiring it would be difficult. WAP does provide TLS, which would help when in use.

---

## Q105
**Question:** (Fred's cell phone scenario) Fred intends to attend a major hacker conference this year. What should he do when connecting to his cellular provider's 4G network while at the conference?

A. Continue normal usage.
B. Discontinue all usage; towers can be spoofed.
C. Only use trusted Wi-Fi networks.
D. Connect to his company's encrypted VPN service.

**Correct Answer:** D

**Explanation:** Fred’s best option is to use an encrypted, trusted VPN service to tunnel all of his data usage. Trusted Wi-Fi networks are unlikely to exist at a hacker conference, normal usage is dangerous due to the proliferation of technology that allows fake towers to be set up, and discontinuing all usage won’t support Fred’s business needs.

---

## Q106
**Question:** (Fred's cell phone scenario) What are the most likely circumstances that would cause a remote wipe of a mobile phone to fail?

A. The phone has a passcode on it.
B. The phone cannot contact a network.
C. The provider has not unlocked the phone.
D. The phone is in use.

**Correct Answer:** B

**Explanation:** Remote wipe tools are a useful solution, but they only work if the phone can access either a cellular or Wi-Fi network. Remote wipe solutions are designed to wipe data from the phone regardless of whether it is in use or has a passcode. Providers unlock phones for use on other cellular networks rather than for wiping or other feature support.

---

## Q107
**Question:** Elaine is developing a business continuity plan for her organization. What value should she seek to minimize?

A. AV
B. SSL
C. RTO
D. MTO

**Correct Answer:** C

**Explanation:** The goal of business continuity planning exercises is to reduce the amount of time required to restore operations. This is done by minimizing the recovery time objective (RTO).

---

## Q108
**Question:** NIST Special Publication 800-53, revision 4, describes two measures of assurance. Which measure of developmental assurance is best described as measuring "the rigor, level of detail, and formality of the artifacts produced during the design and development of the hardware, software, and firmware components of information systems (e.g., functional specifications, high-level design, low-level design, source code)"?

A. Coverage
B. Suitability
C. Affirmation
D. Depth

**Correct Answer:** D

**Explanation:** NIST Special Publication 800-53 describes depth and coverage. Depth is the level of detail, rigor, and formality of artifacts produced during design and development. Coverage is the breadth and scope of the assessment conducted. If you encounter a question like this and are not familiar with the details of a standard like NIST 800-53, or may not remember them, focus on the meanings of each word and the details of the question. We can easily rule out affirmation, which isn’t a measure. Suitability is a possibility, but depth fits better than suitability or coverage.

---

## Q109
**Question:** Place the list of disaster recovery test types listed in order of their potential impact on the business, starting with the least impactful and progressing through the most impactful.

A. Checklist review
B. Parallel test
C. Tabletop exercise
D. Full interruption test

**Correct Answer:** A, C, B, D

**Explanation:** (Book erratum: the appendix reprints the options in question order A, B, C, D, but its own rationale ranks checklist review < tabletop exercise < parallel test < full interruption test, giving A, C, B, D.) The disaster recovery test types, listed in order of their potential impact on the business from the least impactful to the most impactful, are as follows: A. Checklist review B.   Parallel test C.   Tabletop exercise D.   Full interruption test Checklist reviews are the least impactful type of exercise because they do not even require a meeting. Each team member reviews the checklist on his or her own. Tabletop exercises are slightly more impactful because they require bringing together the DR team in the same room. Parallel tests require the activation of alternate processing sites and require significant resources. Full interruption tests are the most impactful type of exercise because they involve shifting operations to the alternate site and could disrupt production activity.

---

## Q110
**Question:** Chris is experiencing issues with the quality of network service on his organization's network. The primary symptom is that packets are becoming corrupted as they travel from their source to their destination. What term describes the issue Chris is facing?

A. Latency
B. Jitter
C. Interference
D. Packet loss

**Correct Answer:** C

**Explanation:** Interference is electrical noise or other disruptions that corrupt the contents of packets. Latency is a delay in the delivery of packets from their source to their destination. Jitter is a variation in the latency for different packets. Packet loss is the disappearance of packets in transit that requires retransmission.

---

## Q111
**Question:** Kathleen has been asked to choose a highly formalized code review process for her software quality assurance team to use. Which of the following software testing processes is the most rigorous and formal?

A. Fagan
B. Fuzzing
C. Over the shoulder
D. Pair programming

**Correct Answer:** A

**Explanation:** Fagan inspections follow a rigorous, highly structured process to perform code review, using a planning, overview, preparation, inspection, rework, and follow-up cycle. Fuzzing feeds unexpected input to programs, while over-the-shoulder code review is simply a review by having another developer meet with them to review code using a walk-through. Pair programming uses a pair of developers, one of whom writes code while both talk through the coding and development process.

---

## Q112
**Question:** Frank is attempting to protect his web application against cross-site scripting attacks. Users do not need to provide input containing scripts, so he decided the most effective way to filter would be to write a filter on the server that watches for the SCRIPT tag and removes it. What is the issue with Frank's approach?

A. Validation should always be performed on the client side.
B. Attackers may use XSS filter evasion techniques against this approach.
C. Server-side validation requires removing all HTML tags, not just the SCRIPT tag.
D. There is no problem with Frank's approach.

**Correct Answer:** B

**Explanation:** While removing the <SCRIPT> tag from user input, it is not sufficient, as a user may easily evade this filter by encoding the tag with an XSS filter evasion technique. Frank was correct to perform validation on the server rather than at the client, but he should use validation that limits user input to allowed values, rather than filtering out one potentially malicious tag.

---

## Q113
**Question:** Which one of the following is not an object-oriented programming language?

A. C++
B. Java
C. Fortran
D. C#

**Correct Answer:** C

**Explanation:** Fortran is a functional programming language. Java, C++, and C# are all object-oriented languages, meaning that they use the object model and approach programming as describing the interactions between objects.

---

## Q114
**Question:** Uptown Records Management recently entered into a contract with a hospital for the secure storage of medical records. The hospital is a HIPAA-covered entity. What type of agreement must the two organizations sign to remain compliant with HIPAA?

A. NDA
B. NCA
C. BAA
D. SLA

**Correct Answer:** C

**Explanation:** HIPAA requires that anyone working with personal health information on behalf of a HIPAA-covered entity be subject to the terms of a business associates agreement (BAA).

---

## Q115
**Question:** Norm would like to conduct a disaster recovery test for his organization and wants to choose the most thorough type of test, recognizing that it may be quite disruptive. What type of test should Norm choose?

A. Full interruption test
B. Parallel test
C. Tabletop exercise
D. Checklist review

**Correct Answer:** A

**Explanation:** During a full interruption test, the team takes down the primary site and confirms that the disaster recovery site is capable of handling regular operations. The full interruption test is the most thorough test but also the most disruptive. During a parallel test, the team actually activates the disaster recovery site for testing but the primary site remains operational. The checklist review is the least disruptive type of disaster recovery test. During a checklist review, team members each review the contents of their disaster recovery checklists on their own and suggest any necessary changes. During a tabletop exercise, team members come together and walk through a scenario without making any changes to information systems.

---

## Q116
**Question:** Ed is building a network that supports IPv6 but needs to connect it to an IPv4 network. What type of device should Ed place between the networks?

A. A switch
B. A router
C. A bridge
D. A gateway

**Correct Answer:** D

**Explanation:** Ed’s best option is to install an IPv6 to IPv4 gateway that can translate traffic between the networks. A bridge would be appropriate for different types of networks, whereas a router would make sense if the networks were similar. A modern switch might be able to carry both types of traffic but wouldn’t be much help translating between the two protocols.

---

## Q117
**Question:** What encryption standard won the competition for certification as the Advanced Encryption Standard?

A. Blowfish
B. Twofish
C. Rijndael
D. Skipjack

**Correct Answer:** C

**Explanation:** The Rijndael block cipher was selected as the winner and is the cryptographic algorithm underlying the Advanced Encryption Standard (AES).

---

## Q118
**Question:** Match each of the numbered services with the lettered network port commonly used by that service. Each item should be used exactly once.

Service:
1. DNS
2. HTTPS
3. SSH
4. RDP
5. MSSQL

Network port:
A. TCP port 443
B. TCP port 3389
C. TCP port 1433
D. UDP port 53
E. TCP port 22

**Correct Answer:** 1=D, 2=A, 3=E, 4=B, 5=C

**Explanation:** The services match with the network ports as follows: 1.   DNS: D. UDP port 53. 2.   HTTPS: A. TCP port 443. 3.   SSH: E. TCP port 22. 4.   RDP: B. TCP port 3389. 5.   MSSQL: C. TCP port 1433.

---

## Q119
**Question:** Which one of the following actions is not required under the EU General Data Protection Regulation?

A. Organizations must allow individuals to opt out of information sharing.
B. Organizations must provide individuals with lists of employees with access to information.
C. Organizations must use proper mechanisms to protect data against unauthorized disclosure.
D. Organizations must have a dispute resolution process for privacy issues.

**Correct Answer:** B

**Explanation:** The EU General Data Protection Regulation does not require that organizations provide individuals with employee lists.

---

## Q120
**Question:** Tammy is selecting a disaster recovery facility for her organization. She would like to choose a facility that balances the time required to recover operations with the cost involved. What type of facility should she choose?

A. Hot site
B. Warm site
C. Cold site
D. Red site

**Correct Answer:** B

**Explanation:** Tammy should choose a warm site. This type of facility meets her requirements for a good balance between cost and recovery time. It is less expensive than a hot site but facilitates faster recovery than a cold site. A red site is not a type of disaster recovery facility.

---

## Q121
**Question:** What layer of the OSI model is associated with datagrams?

A. Session
B. Transport
C. Network
D. Data Link

**Correct Answer:** B

**Explanation:** When data reaches the Transport layer, it is sent as segments (TCP) or datagrams (UDP). Above the Transport layer, data becomes a data stream, while below the Transport layer they are converted to packets at the Network layer, frames at the Data Link layer, and bits at the Physical layer.

---

## Q122
**Question:** Which one of the following is not a valid key length for the Advanced Encryption Standard?

A. 128 bits
B. 192 bits
C. 256 bits
D. 384 bits

**Correct Answer:** D

**Explanation:** The Advanced Encryption Standard supports encryption with 128-bit keys, 192-bit keys, and 256-bit keys.

---

## Q123
**Question:** Which one of the following technologies provides a function interface that allows developers to directly interact with systems without knowing the implementation details of that system?

A. Data dictionary
B. Object model
C. Source code
D. API

**Correct Answer:** D

**Explanation:** An application programming interface (API) allows developers to create a direct method for other users to interact with their systems through an abstraction that does not require knowledge of the implementation details. Access to object models, source code, and data dictionaries also indirectly facilitate interaction but do so in a manner that provides other developers with implementation details.

---

## Q124 [SKIPPED - see note below]

## Q125
**Question:** When Ben lists the files on a Linux system with ls -l, he sees a set of attributes such as "-rw-r--r-- 1 demo demo 93 Apr 11 23:38 example.txt" and "-rw-rw-r-- 1 demo demo 15 Apr 11 23:37 index.html". The letters rwx indicate different levels of what?

A. Identification
B. Authorization
C. Authentication
D. Accountability

**Correct Answer:** B

**Explanation:** The permissions granted on files in Linux designate what authorized users can do with those files—read, write, or execute. In the image shown, all users can read, write, and execute index.html, whereas the owner can read, write, and execute example.txt, the group cannot, and everyone can write and execute it. Index 2DES (Double DES) encryption algorithm,           preventive, 288 69                                            privileges, 164 3DES (Triple DES), 427                            procedures, 116 127.0.0.1 address, 98                             RBAC (rule-based access control), 449 127.0.0.1 IP address, 356                         requests, 155 802.1x, 352                                       resource-based, 109 802.11g connection, 80                            role-based, 109 802.11n, 86, 348, 350                             rule-based, 109 1000BaseT, 86, 90, 352                            subject/object model, 339 tables, 110 threats, 110 trusted channels, 248 A                                                 types, 224 ABAC (attribute-based access control)          access control lists, 107, 118, 304, 320 system, 449                               access control matrix, 366 abstraction, 346                               account management, 208, 236 access control, 106, 271, 421. See also        account review, 109 physical control; physical security       ACID model, databases, 196 ABAC (attribute-based access control),      Active Directory, 210 449                                       authentication and, 106 accountability, 255                            forest, 274 attacks, 108                                   Group Policy, 371 Biba integrity model, 54, 60, 71, 72, 109      workstations, 219 corrective, 288                             Active Directory Domain Services, 115, 364 decentralized, 105, 252, 359, 429, 436      active monitoring, 309, 428, 455 detective, 288, 445                         active scanning, 370 directive, 288, 413                         active wireless scanning, 130 firewalls, 116                              activities, 446 labeling, 299                               address space layout randomization, 346 layers, 121                                 ADFS (Active Directory Federation Services), link encryption, 248                             359 locks, 369                                  administrative access controls, 365 MAC, 450                                    administrative control, 5, 141, 160, 324 mandatory, 109                                 activities, 152 models, 104                                    awareness training, 319 object ownership, 248                       AES (Advanced Encryption Standard), 312, policies, 116                                    313, 329, 332, 336, 405, 457 460       AES-based CCMP – attacks AES-based CCMP, 271                           ARP spoofing, 357 aggregation attacks, 343, 382, 395, 443       AS (authentication server), 365 aggregation functions, 394                    ASLR, 75 Agile approach, 185, 189, 195, 215, 238,      assembly languages, 448 398, 411, 421                            assessment objects, 129 Agile Manifesto, 400                          asset security, answers, 327–338 agreement types, 159                          asset values, 13 aircrack-ng, 130, 429                         assurance, 339, 395 ALE (annualized loss expectancy), 434         asymmetric cryptosystems, 55–56, 74, 269, analog carrier signals, modulation, 99             339, 345, 437 annualized loss expectancy, 407               asynchronous communications, 405 anomaly-based intrusion detection, 444        asynchronous tokens, 367 answers                                       atomicity, 397, 403, 406 asset security, 327–338                    attachments to email, 92 communication and network security,        attacks, 7, 67, 162, 186, 204 347–358                                  on access controls, 108 identity and access management, 358–369       aggregation, 343 practice test 1, 404–417                      attack vector, 267 practice test 2, 418–431                      bluesnarfing attacks, 91, 352 practice test 3, 431–444                      botnets and, 176 practice test 4, 445–457                      brute-force, 105, 277–278, 360, 362, security and risk management, 318–327              406, 427 security architecture and engineering,        buffer overflow, 61, 179, 398 338–347                                  C programming, 186 security assessment and testing, 369–381      Caller ID spoofing, 450 security operations, 381–392                  classifications, 183 software development, 393–404                 cross-site scripting, 84 antennas, 263, 433, 452                          data diddling, 239 APIs (application programming interfaces),       decoy environments, 288 374, 402, 421, 434, 457                     dictionary, 105, 358, 360 keys, 199, 434                                DoS (denial of service), 7, 99, 161, 277, limiting access, 196                               322, 350, 388, 407, 437, 450 application control, 69, 206                     eavesdropping, 450 application firewalls, 430                       elevation of privilege attack, 319 application logs, 391                            embedded scripts, 188 application-level gateway firewall, 422          fired employees, 195 application-specific protocols, 351              hijacking, 186 architectural security concepts, 60              inbound traffic, 166 architecture security concepts, 341              individual risk, 164 ARO (annualized rate of occurrence), 19,         inference, 406 164, 324, 326, 387, 420, 434                    countermeasures, 193 ARP (Address Resolution Protocol), 86, 350       information disclosure, 326 spoofing, 101                                 land attacks, 429 ARP cashing poisoning, 351                       Linux system, 216 auditing – backups           461 logic bombs, 402                               biometrics, 108, 111, 115, 122, 211 man-in-the-middle, 105, 172, 360, 391          device fingerprinting, 418 masquerading, 412                              EAP, 100 meet-in-the-middle, 344                        factor types, 104 modification, 412                              falsified credentials, 216 passwords, 176                                 Google, 118 phases, 150                                    hybrid, 409 phishing, 361                                  identity platforms and, 211 ping flood, 418                                Kerberos, 105, 110 ping of death, 169, 390                        knowledge-based, 365, 408 precise timing, 67                             LEAP, 100 preventing, 161                                logs, 168 privileges and, 165                            multifactor, 3, 223 rainbow table, 56, 105, 211, 363, 409,         OpenID, 123 424                                       PEAP, 100 ransomware, 194–195, 320, 402                  port-based, 90 replay, 412                                    PPP, 82 scripted, 373                                  requiring, 426 smurf, 223, 320, 415                           scans, 378 SPIT, 90                                       something you have, 216 spoofing, 185, 412, 448                        ticket-based protocols, 116 SQL injection, 23, 398, 403                    token-based, 121 state tokens and, 118                          tools, 22 SYN flood, 213, 386, 390, 410                  traveling users, 113 teardrop, 356                                  Type 3 authenticators, 123 timing conditions, 191, 273                    U.S. government, 120 TLS and, 28                                    voice pattern recognition, 104 TOC/TOU, 186, 241, 398                         VPN protocols, 82 trust relationships and, 176                   wireless networks, 93 URL encoding, 188                           Authentication Header, 449 VoIP and, 235                               authorization, 361, 432 web applications, 181                          planning phase, 374 XSS (cross-site scripting), 187, 311, 399      privilege creep, 110 zero-day, 386                                  tools, 6 auditing, 239–241, 387                         automated recovery, 441, 452 assessments, 164                            awareness, 353 audit standards and, 142                    awareness training, 319 external auditors, 424 internal auditors, 424 log modification, 437 records, Windows, 296 B authentication, 17, 65, 116, 120, 121, 209,    backdoors, 55, 339 233, 302, 429                             backups, 294–295 Active Directory system, 125                   archive status, 293 462        baseline – CALEA (Communications Assistance to Law Enforcement) differential, 158, 295, 447, 448                 encryption and, 356 full, 158, 448                                   scanning, 136 incremental, 263, 295, 448                    botnets, 168, 207, 393 logs, 141                                        attacks and, 176 restores and, 131                                identifying, 154 tapes, 36, 49, 157, 337                          IoT (Internet of Things), 440 baseline, 32, 45, 322, 327, 328, 332, 389,          social media and, 382 423, 448                                    Brewer-Nash model, 338 BCP process, 282                                 broadband, 354, 410 bcrypt, 41, 334                                  broadcast storms, 96 Bell-LaPadula model, 58, 71, 77, 225, 240,       brute-force attacks, 105, 277–278, 360, 362, 345, 347, 422, 455                               406, 427 benchmarks, CIS (Center for Internet             buffer overflow attacks, 61, 179, 372, 398 Security), 31                               Burp Suite, 144, 377 processes, 32                                 bus topology, 357 BGP (Border Gateway Protocol), 270, 437          business continuity planning, 4, 5, 11, 222, BIA (business impact analysis), 319                   244, 268, 304, 322, 427 Biba integrity model, 54, 60, 71, 72, 77, 109,      actions, 15 345, 347, 360                                  approval, 15 binary keyspaces, 340, 407, 423                     goals, 443 biometric authentication, 122, 211,                 refresher training, 248 288, 364                                       senior managers and, 9 errors, 115                                      stakeholders, 17 FARs, 111, 272                                   training, 12, 263, 433 fingerprints, 318                             business continuity tasks, 12 FRRs, 111                                     business impact analysis, 6, 22, 320, 414 iris scans, 281, 442                          business logic errors, 301, 441 palm scans, 368                               BYOD policy, 232 reference profiles, 362 retina scans, 108 stored samples, 111 usability, 362 C user acceptance, 112                          CA (certificate authority), 269 BitLocker, 33, 35, 332                           CaaS (computing as a service), 53, 338 black box testing, 143, 182, 188, 208, 370,      cable modems, 95, 213, 354 371, 396, 399, 400, 408                     cabling, 268, 305, 357, 436 blacklisting, 344, 392, 420, 433                    1000BaseT network, 86 Blowfish, 334, 344                                  Category 3 UDP, 101 blue box testing, 182, 188, 399, 400                Ethernet, 222 Blue Screen of Death, 393                           fiber-optic, 453 bluesnarfing attacks, 91, 352                       length, 298 Bluetooth                                        Caesar cipher, 63, 342 active scans, 373                             CALEA (Communications Assistance to best practices, 98                                 Law Enforcement), 324 California Online Privacy Protection Act – code review             463 California Online Privacy Protection Act, 280       Class B networks, subnet masks, 93 call mangers, 419                                   classification, 28, 33, 35, 37, 39, 41, 120, Caller ID spoofing, 450                                   182, 261, 327, 329, 330, 334, 436 cantennas, 263, 433                                     baseline and, 29 capability tables, 358                                  declassification, media reuse and, 42–43 capacitance motion detectors, 345                       HIPAA, 35 captive portals, 405, 455                               labeling and, 41 CAS (Central Authentication Services), 359              mandatory access control system, objects CAST (Carlisle Adams/Stafford Tavares), 457                  in, 61 Category 3 UDP cable, rating, 101                       mapping, 50 CBC (Cipher Block Chaining), 405                        military, 283, 303, 452 CCMP (Counter Mode Cipher Block                         mixed, 332 Chaining Message Authentication Mode               process, 33 Protocol), 97, 271                                 purpose, 33 CCTV (closed circuit television), 338                   U.S. government, 29, 62, 243, 269 CDMA, 451                                               workstations and, 43 CDN (Content Distribution Network), 404,            client-side input validation, 399 419                                            clipping, 385, 391, 406 cellular technology, 301, 309                       cloud computing, 53, 228, 299 centralization, 246                                     hybrid, 362–363 CER (crossover error rate), 362, 367, 409,              IaaS (infrastructure as a service), 174, 438, 445                                                214, 237, 420 certificate of sanitization, 42                         IDaaS (identity as a service), 104 Certificate Revocation List, 74, 346, 437               PaaS (platform as a service), 237, 345, CFAA (Computer Fraud and Abuse Act),                         420 323, 430                                           SaaS (software as a service), 237, 420 CFB (Cipher Feedback), 405                              shared cloud, 238 CFR (Code of Federal Regulations), 321                  sharing infrastructure, 158 chain of custody, 75, 346                           cloud identity solutions, 123 change control, 395, 453                            cloud-based applications, 119 change management, 17, 193, 306, 326, 412           CMM (Capability Maturity Model), 323 CHAP (Challenge-Handshake                           COBIT (Control Objectives for Information Authentication Protocol), 348                        and Related Technology), 28, 290 checklist review, 384, 436                          code ciphers                                                 backdoors, 213 Caesar cipher, 63                                    versus cipher, 64, 342 versus code, 64, 342                                 Node.js, 170 Rijndael block cipher, 457                           production code, 181 CIR (Committed Information Rate), 347                   reuse, 431 circuit-level gateways, 405                             static analysis, 454 CIS (Center for Internet Security),                     testing, validating, 138 benchmarks, 31, 32, 329                        code coverage testing, 143, 374 CISO (chief information security officer), 9, 154   code review, 24, 148, 176, 276, 393 Clark-Wilson model, 77, 347                             business logic flaws, 301 464        code testing methods – custodians Fagan inspection, 144                       cookies, 450 formal, 311                                 COPPA (Children’s Online Privacy manual, 380                                      Protection Act), 18, 255, 324, 430 non-human, 142                              copyright law, 241, 279, 321 request for proposal, 148                   cordless phones, 94 structural coverage, 226                    corporate espionage, 173 code testing methods, 189, 400                 coupling, 393 code word, 174                                 coverage criteria, validating code testing, 138 cognitive password, 262, 301, 433, 451         covert timing channel, 74, 182, 346, 395 cohesion, 393                                  CPE (Common Platform Enumeration), 378 cold sites, 386                                create rule, 430 collection phase, 414                          credential management, 435, 444 collision detection, jam signals, 97           credit card information, 8, 34 collision domain, 348                          CRL (Certificate Revocation List), 271 Common Criteria                                CRM (customer relationship management), EAL1 evaluation assurance level, 61              cloud and, 156 EAL2 evaluation assurance level, 220        cross-site request forgery, 196–197, 403 security requirements, 58, 302              crosstalk, 357 communication and network security,            cryptography, 228, 251–252 answers, 347–358                             asymmetric cryptosystems, 55–56, 74, communications systems, 202, 298                       339, 345 community cloud computing model, 421              authentication and, 65 compensation controls, 423                        ciphers, 67 compiled languages, 448                           decrypting, plaintext, 67 complexity, 267                                   devices, 57 compliance, workstations, 36                      Fair Cryptosystems approach, 60, 341 composition theory, 73                            hash functions, 58 Computer Fraud and Abuse Act, 15, 442             Kerckhoff’s principle, 340 Computer Security Act of 1987, 13, 322            keys, 207, 242, 249, 442 computers, 261                                    nonrepudiation, 270 concentrators, 350                                protocols, 66 confidence levels, 181                            steganography, 212, 342, 410 confidentiality, 16, 323, 452                     symmetric cryptosystems, 58, 281 configuration control, 454                        system design, 244 confinement limits, 72                         crystal box penetration testing, 418 connections, speed, 86                         CSIRT (computer security incident response consistency, 397, 403, 406                          team), 158, 384, 440 constrained user interfaces, 218, 358, 360,    CSMA/CD (Carrier-Sense Multiple Access 412                                            with Collision Detection), 355 context-dependent control, 360                 CSRF (cross-site request forgery), 393 continuity planning, 4                         CTR (Counter), 405 control flow graphs, 307                       CUI (Controlled Unclassified Information) control objective framework, 16                     classification, 452 controls, 4, 5, 17, 54, 202                    custodians, 328 cut and paste – differential backups           465 cut and paste, virtual machines, 97                  failures, 400 CVE (Common Vulnerability and Exposure),             firewall architecture and, 95 149, 302, 372, 374, 378, 380, 383, 452          primary keys, 207 CVSS (Common Vulnerability Scoring                   RDBMS, 193 System), 377, 435                               recovery mechanisms, 164, 271 CWE (Common Weaknesses Enumeration),                 relational, 205, 292, 401 378                                             servers, fault tolerance, 152 CWR (Congestion Window Reduced), 434                 tables, 180, 395, 443 transactions, preserving, 184 day-to-day tasks, 29 dd tool, 433 D                                                 DDoS (distributed denial of service) attacks, DAA (designated approving authority), 74               12 DAC (discretionary access control), 361,          decentralized access control, 105, 252, 359, 363, 449                                          429, 436 DAC schemes, versus MAC schemes, 113           declassification, media reuse and, 42–43 darknet, 156, 383, 409, 445                       decoy environments, 288 DARPA TCP/IP model, 89, 351                       decryption, 56, 252 data                                              defense in depth, 324 destruction, 32, 43, 282, 392, 419,            degaussing, 233, 275, 333, 407, 447 440, 452                                  deluge system, 451 removal, 34                                    derived requirements, 397 responsibility, 39                             DES (Data Encryption Standard), 57, 204, data at large, 334                                     332, 340 data at rest, 31, 32–33, 45, 48, 223, 329,           3DES (triple DES), 427 330                                             CBC (Cipher Block Chaining), 405 data breaches, 3, 318, 326, 330, 337                 CFB (Cipher Feedback), 405 data center location, 293                            CTR (Counter), 405 data custodian, 321                                  ECB (Electronic Codebook), 405 data diddling attacks, 239                           OFB (Output Feedback), 405 data elements, 331                                design reviews, 181, 395 data in motion, 49                                destination metric protocol, 84 data in transit, 39, 223, 333                     destruction of data, 32, 43, 208, 282, 335, data in use, 334                                       391, 419, 440, 452 data permanence, 330                              detective control, 4, 445 data portability, 336                             deterrent control, 4, 441 data remanence, 328, 449, 450                     device fingerprinting, 418 data removal, 30                                  DevOps model, 225, 403, 446 data retention, 28, 328                              components, 416 data streams, 95, 354, 429, 454                   dial-up users, 280 databases, 182, 190, 261                          diameter, 368 ACID model, 196                                dictionary attacks, 105, 358, 360 concurrency, 198                               diddling attacks, 239 DynamoDB, 189                                  differential backups, 158, 295, 447, 448

---

## Note on skipped questions

The following questions depend on an embedded figure (diagram or screenshot) and
cannot be answered from text alone, so they are recorded as placeholders above and
excluded from the Udemy CSV:

- Q3, Q4 — Ben's biometric authentication (FAR/FRR crossover diagram)
- Q7 — figure-dependent
- Q58, Q59, Q60 — Kerberos authentication flow diagram (points A/B/C/D)
- Q83 — security boundaries diagram (component labelled XXX)
- Q100 — Bell-LaPadula read-request diagram
- Q124 — email encryption flow figure (encrypt/decrypt sequence)

Their answers can be recovered from the appendix (PDF pages 470-483) if the
questions are ever rebuilt with the figures attached.
