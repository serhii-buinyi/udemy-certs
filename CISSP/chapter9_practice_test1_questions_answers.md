# Chapter 9: Practice Test 1 — Questions, Answers, Explanations

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition" — Chapter 9 questions
(PDF pages 226-255) + Appendix answers (PDF pages 429-442).
Note: Questions that depend on an embedded image are recorded as
[SKIPPED - see note below] placeholders and excluded from the Udemy CSV.

---

## Q1
**Question:** NIST SP800-53 discusses a set of security controls as what type of security tool?

A. A configuration list
B. A threat management strategy
C. A baseline
D. The CIS standard

**Correct Answer:** C

**Explanation:** NIST SP 800-53 discusses security control baselines as a list of security controls. CIS releases security baselines, and a baseline is a useful part of a threat management strategy and may contain a list of acceptable configuration items.

---

## Q2
**Question:** Ed has been tasked with identifying a service that will provide a low-latency, high-performance, and high-availability way to host content for his employer. What type of solution should he seek out to ensure that his employer's customers around the world can access their content quickly, easily, and reliably?

A. A hot site
B. A CDN
C. Redundant servers
D. A P2P CDN

**Correct Answer:** B

**Explanation:** A Content Distribution Network (CDN) is designed to provide reliable, low-latency, geographically distributed content distribution. In this scenario, a CDN is an ideal solution. A P2P CDN like BitTorrent isn’t a typical choice for a commercial entity, whereas redundant servers or a hot site can provide high availability but won’t provide the remaining requirements.

---

## Q3
**Question:** Which one of the following is not a function of a forensic disk controller?

A. Preventing the modification of data on a storage device
B. Returning data requested from the device
C. Reporting errors sent by the device to the forensic host
D. Blocking read commands sent to the device

**Correct Answer:** D

**Explanation:** A forensic disk controller performs four functions. One of those, write blocking, intercepts write commands sent to the device and prevents them from modifying data on the device. The other three functions include returning data requested by a read operation, returning access-significant information from the device, and reporting errors from the device back to the forensic host. The controller should not prevent read commands from being sent to the device because those commands may return crucial information.

---

## Q4
**Question:** Mike is building a fault-tolerant server and wishes to implement RAID 1. How many physical disks are required to build this solution?

A. 1
B. 2
C. 3
D. 5

**Correct Answer:** B

**Explanation:** RAID 1, disk mirroring, requires two physical disks that will contain copies of the same data.

---

## Q5
**Question:** Which Kerberos service generates a new ticket and session keys and sends them to the client?

A. KDC
B. TGT
C. AS
D. TGS

**Correct Answer:** D

**Explanation:** The TGS, or Ticket-Granting Service (which is usually on the same server as the KDC), receives a TGT from the client. It validates the TGT and the user’s rights to access the service they are requesting to use. The TGS then issues a ticket and session keys to the client. The AS serves as the authentication server, which forwards the username to the KDC. It’s worth noting that the client doesn’t communicate with the KDC directly. Instead, it will communicate with the TGT and the AS, which means KDC isn’t an appropriate answer here.

---

## Q6
**Question:** Communication systems that rely on start and stop flags or bits to manage data transmission are known as what type of communication?

A. Analog
B. Digital
C. Synchronous
D. Asynchronous

**Correct Answer:** D

**Explanation:** Asynchronous communications rely on a built-in stop and start flag or bit. This makes asynchronous communications less efficient than synchronous communications but better suited to some types of communication.

---

## Q7
**Question:** What type of motion detector uses high microwave frequency signal transmissions to identify potential intruders?

A. Infrared
B. Heat-based
C. Wave pattern
D. Capacitance

**Correct Answer:** C

**Explanation:** Wave pattern motion detectors transmit ultrasonic or microwave signals into the monitor area, watching for changes in the returned signals bouncing off objects.

---

## Q8
**Question:** Susan sets up a firewall that keeps track of the status of the communication between two systems and allows a remote system to respond to a local system after the local system starts communication. What type of firewall is Susan using?

A. A static packet filtering firewall
B. An application-level gateway firewall
C. A stateful packet inspection firewall
D. A circuit-level gateway firewall

**Correct Answer:** C

**Explanation:** Stateful packet inspection firewalls, also known as dynamic packet filtering firewalls, track the state of a conversation and can allow a response from a remote system based on an internal system being allowed to start the communication. Static packet filtering and circuit-level gateways only filter based on source, destination, and ports, whereas application-level gateway firewalls proxy traffic for specific applications.

---

**Scenario for Q9-11:** Ben owns a coffeehouse and wants to provide wireless Internet service for his customers. Ben's network is simple and uses a single consumer-grade wireless router and a cable modem connected via a commercial cable data contract.

---

## Q9
**Question:** (Ben's coffeehouse scenario) How can Ben provide access control for his customers without having to provision user IDs before they connect while also gathering useful contact information for his business purposes?

A. WPA2 PSK
B. A captive portal
C. Require customers to use a publicly posted password like "BensCoffee."
D. Port security

**Correct Answer:** B

**Explanation:** A captive portal can require those who want to connect to and use WiFi to provide an email address to connect. This allows Ben to provide easy-to-use wireless while meeting his business purposes. WPA2 PSK is the preshared key mode of WPA and won’t provide information about users who are given a key. Sharing a password doesn’t allow for data gathering either. Port security is designed to protect wired network ports based on MAC addresses.

---

## Q10
**Question:** (Ben's coffeehouse scenario) Ben intends to run an open (unencrypted) wireless network. How should he connect his business devices?

A. Run WPA2 on the same SSID.
B. Set up a separate SSID using WPA2.
C. Run the open network in Enterprise mode.
D. Set up a separate wireless network using WEP.

**Correct Answer:** B

**Explanation:** Many modern wireless routers can provide multiple SSIDs. Ben can create a private, secure network for his business operations, but he will need to make sure that the customer and business networks are firewalled or otherwise logically separated from each other. Running WPA2 on the same SSID isn’t possible without creating another wireless network and would cause confusion for customers (SSIDs aren’t required to be unique). Running a network in Enterprise mode isn’t used for open networks, and WEP is outdated and incredibly vulnerable.

---

## Q11
**Question:** (Ben's coffeehouse scenario) After implementing the solution from the first question, Ben receives a complaint about users in his cafe hijacking other customers' web traffic, including using their usernames and passwords. How is this possible?

A. The password is shared by all users, making traffic vulnerable.
B. A malicious user has installed a Trojan on the router.
C. A user has ARP spoofed the router, making all traffic broadcast to all users.
D. Open networks are unencrypted, making traffic easily sniffable.

**Correct Answer:** D

**Explanation:** Unencrypted open networks broadcast traffic in the clear. This means that unencrypted sessions to websites can be easily captured with a packet sniffer. Some tools like FireSheep have been specifically designed to capture sessions from popular websites. Fortunately, many now use TLS by default, but other sites still send user session information in the clear. Shared passwords are not the cause of the vulnerability, ARP spoofing isn’t an issue with wireless networks, and a Trojan is designed to look like safe software, not to compromise a router.

---

## Q12
**Question:** Which one of the following is not a mode of operation for the Data Encryption Standard?

A. CBC
B. CFB
C. OFB
D. AES

**Correct Answer:** D

**Explanation:** The DES modes of operation are Electronic Codebook (ECB), Cipher Block Chaining (CBC), Cipher Feedback (CFB), Output Feedback (OFB), and Counter (CTR). The Advanced Encryption Standard (AES) is a separate encryption algorithm.

---

## Q13
**Question:** Tom is tuning his security monitoring tools in an attempt to reduce the number of alerts received by administrators without missing important security events. He decides to configure the system to only report failed login attempts if there are five failed attempts to access the same account within a one-hour period of time. What term best describes the technique that Tom is using?

A. Thresholding
B. Sampling
C. Account lockout
D. Clipping

**Correct Answer:** D

**Explanation:** Clipping is an analysis technique that only reports alerts after they exceed a set threshold. It is a specific form of sampling, which is a more general term that describes any attempt to excerpt records for review. Thresholding is not a commonly used term. Administrators may choose to configure automatic or manual account lockout after failed login attempts but that is not described in the scenario.

---

## Q14
**Question:** Sally has been tasked with deploying an authentication, authorization, and accounting server for wireless network services in her organization and needs to avoid using proprietary technology. What technology should she select?

A. OAuth
B. RADIUS
C. XTACACS
D. TACACS+

**Correct Answer:** B

**Explanation:** RADIUS is a common AAA technology used to provide services for dial-up, wireless networks, network devices, and a range of other systems. OAuth is an authentication protocol used to allow applications to act on a user’s behalf without sharing the password, and is used for many web applications. While both XTACACS and TACACS+ provide the functionality Sally is looking for, both are Cisco proprietary protocols.

---

## Q15
**Question:** An accounting clerk for Christopher's Cheesecakes does not have access to the salary information for individual employees but wanted to know the salary of a new hire. He pulled total payroll expenses for the pay period before the new person was hired and then pulled the same expenses for the following pay period. He computed the difference between those two amounts to determine the individual's salary. What type of attack occurred?

A. Aggregation
B. Data diddling
C. Inference
D. Social engineering

**Correct Answer:** C

**Explanation:** In an inference attack, the attacker uses several pieces of generic nonsensitive information to determine a specific sensitive value.

---

## Q16
**Question:** Alice would like to have read permissions on an object and knows that Bob already has those rights and would like to give them to herself. Which one of the rules in the Take-Grant protection model would allow her to complete this operation if the relationship exists between Alice and Bob?

A. Take rule
B. Grant rule
C. Create rule
D. Remote rule

**Correct Answer:** A

**Explanation:** The take rule allows a subject to take the rights belonging to another object. If Alice has take rights on Bob, she can give herself the same permissions that Bob already possesses.

---

## Q17
**Question:** During a log review, Danielle discovers a series of SSH daemon logs that show repeated login failures for the user "admin" from the same remote host. The entries occur seconds apart, and the password recorded in each successive attempt differs from the previous one only in its final character, stepping through the alphabet in sequence (…aaa, …aab, …aac, …aad, …aae). What type of attack has Danielle discovered?

A. A pass-the-hash attack
B. A brute-force attack
C. A man-in-the-middle attack
D. A dictionary attack

**Correct Answer:** B

**Explanation:** Brute-force attacks try every possible password. In this attack, the password is changing by one letter at each attempt, which indicates that it is a brute-force attack. A dictionary attack would use dictionary words for the attack, whereas a man-in-the-middle or pass-the-hash attack would most likely not be visible in an authentication log except as a successful login.

---

## Q18
**Question:** What property of a relational database ensures that two executing transactions do not affect each other by storing interim results in the database?

A. Atomicity
B. Isolation
C. Consistency
D. Durability

**Correct Answer:** B

**Explanation:** Isolation requires that transactions operate separately from each other. Atomicity ensures that if any part of a database transaction fails, the entire transaction must be rolled back as if it never occurred. Consistency ensures that all transactions are consistent with the logical rules of the database, such as having a primary key. Durability requires that once a transaction is committed to the database it must be preserved.

---

## Q19
**Question:** Kim is the system administrator for a small business network that is experiencing security problems. She is in the office in the evening working on the problem, and nobody else is there. As she is watching, she can see that systems on the other side of the office that were previously behaving normally are now exhibiting signs of infection. What type of malware is Kim likely dealing with?

A. Virus
B. Worm
C. Trojan horse
D. Logic bomb

**Correct Answer:** B

**Explanation:** Worms have built-in propagation mechanisms that do not require user interaction, such as scanning for systems containing known vulnerabilities and then exploiting those vulnerabilities to gain access. Viruses and Trojan horses typically require user interaction to spread. Logic bombs do not spread from system to system but lie in wait until certain conditions are met, triggering the delivery of their payload.

---

## Q20
**Question:** Which of the following is an industry standard for data security?

A. FERPA
B. HIPAA
C. SOX
D. PCI DSS

**Correct Answer:** D

**Explanation:** PCI DSS, the Payment Card Industry Data Security Standard, is an industry standard for credit card operations and handling. HIPAA, SOX, and FERPA are all US laws.

---

## Q21
**Question:** Which of the following sequences properly describes the TCP three-way handshake?

A. SYN, ACK, SYN/ACK
B. PSH, RST, ACK
C. SYN, SYN/ACK, ACK
D. SYN, RST, FIN

**Correct Answer:** C

**Explanation:** The TCP three-way handshake consists of initial contact via a SYN, or synchronize flagged packet; which receives a response with a SYN/ACK, or synchronize and acknowledge flagged packet; which is acknowledged by the original sender with an ACK, or acknowledge packet. RST is used in TCP to reset a connection, PSH is used to send data immediately, and FIN is used to end a connection.

---

## Q22
**Question:** Which one of the following technologies is not normally a capability of mobile device management (MDM) solutions?

A. Remotely wiping the contents of a mobile device
B. Assuming control of a nonregistered BYOD mobile device
C. Enforcing the use of device encryption
D. Managing device backups

**Correct Answer:** B

**Explanation:** MDM products do not have the capability of assuming control of a device not currently managed by the organization. This would be equivalent to hacking into a device owned by someone else and might constitute a crime.

---

## Q23
**Question:** Jim is implementing an IDaaS solution for his organization. What type of technology is he putting in place?

A. Identity as a service
B. Employee ID as a service
C. Intrusion detection as a service
D. OAuth

**Correct Answer:** A

**Explanation:** Identity as a service (IDaaS) provides an identity platform as a third-party service. This can provide benefits, including integration with cloud services and removing overhead for maintenance of traditional on-premise identity systems, but can also create risk due to third-party control of identity services and reliance on an offsite identity infrastructure.

---

## Q24
**Question:** Gina recently took the CISSP certification exam and then wrote a blog post that included the text of many of the exam questions that she experienced. What aspect of the (ISC)2 code of ethics is most directly violated in this situation?

A. Advance and protect the profession.
B. Act honorably, honestly, justly, responsibly, and legally.
C. Protect society, the common good, necessary public trust and confidence, and the infrastructure.
D. Provide diligent and competent service to principals.

**Correct Answer:** A

**Explanation:** Gina’s actions harm the CISSP certification and information security community by undermining the integrity of the examination process. While Gina also is acting dishonestly, the harm to the profession is more of a direct violation of the code of ethics.

---

## Q25
**Question:** Gordon is conducting a risk assessment for his organization and determined the amount of damage that flooding is expected to cause to his facilities each year. What metric has Gordon identified?

A. ALE
B. ARO
C. SLE
D. EF

**Correct Answer:** A

**Explanation:** The annualized loss expectancy is the amount of damage that the organization expects to occur each year as the result of a given risk.

---

## Q26
**Question:** Greg would like to implement application control technology in his organization. He would like to limit users to installing only approved software on their systems. What type of application control would be appropriate in this situation?

A. Blacklisting
B. Graylisting
C. Whitelisting
D. Bluelisting

**Correct Answer:** C

**Explanation:** The whitelisting approach to application control allows users to install only those software packages specifically approved by administrators. This would be an appropriate approach in a scenario where application installation needs to be tightly controlled.

---

## Q27
**Question:** Frank is the security administrator for a web server that provides news and information to people located around the world. His server received an unusually high volume of traffic that it could not handle and was forced to reject requests. Frank traced the source of the traffic back to a botnet. What type of attack took place?

A. Denial of service
B. Reconaissance
C. Compromise
D. Malicious insider

**Correct Answer:** A

**Explanation:** This is a clear example of a denial of service attack—denying legitimate users authorized access to the system through the use of overwhelming traffic. It goes beyond a reconnaissance attack because the attacker is affecting the system, but it is not a compromise because the attacker did not attempt to gain access to the system. There is no reason to believe that a malicious insider was involved.

---

## Q28
**Question:** In the database table shown here, which column would be the best candidate for a primary key? The table has the columns Company ID, Company Name, Address, City, State, ZIP Code, Telephone, and Sales Rep, and contains these rows: (1, Acme Widgets, 234 Main Street, Columbia, MD, 21040, (301) 555-1212, 14); (2, Abrams Consulting, 1024 Sample Street, Miami, FL, 33131, (305) 555-1995, 14); (3, Dome Widgets, 913 Sorin Street, South Bend, IN, 46556, (574) 555-5863, 26).

A. Company ID
B. Company Name
C. ZIP Code
D. Sales Rep

**Correct Answer:** A

**Explanation:** The Company ID is likely unique for each row in the table, making it the best choice for a primary key. There may be multiple companies that share the same name or ZIP code. Similarly, a single sales representative likely serves more than one company, making those fields unsuitable for use as a unique identifier.

---

## Q29
**Question:** Information about an individual like their name, Social Security number, date and place of birth, or their mother's maiden name is an example of what type of protected information?

A. PHI
B. Proprietary data
C. PII
D. EDI

**Correct Answer:** C

**Explanation:** Personally identifiable information (PII) includes data that can be used to distinguish or trace that person’s identity, and also includes information like their medical, educational, financial, and employment information. PHI is personal health information, EDI is electronic data interchange, and proprietary data is used to maintain an organization’s competitive advantage.

---

## Q30
**Question:** Bob is configuring egress filtering on his network, examining traffic destined for the Internet. His organization uses the public address range 12.8.195.0/24. Packets with which one of the following destination addresses should Bob permit to leave the network?

A. 12.8.195.15
B. 10.8.15.9
C. 192.168.109.55
D. 129.53.44.124

**Correct Answer:** D

**Explanation:** 129.53.44.124 is a valid public IP address and a legitimate destination for traffic leaving Bob’s network. 12.8.195.15 is a public address on Bob’s network and should not be a destination address on a packet leaving the network. 10.8.15.9 and 192.168.109.55 are both private IP addresses that should not be routed to the Internet.

---

## Q31
**Question:** How many possible keys exist in a cryptographic algorithm that uses 6-bit encryption keys?

A. 12
B. 16
C. 32
D. 64

**Correct Answer:** D

**Explanation:** Binary keyspaces contain a number of keys equal to 2 raised to the power of the number of bits. Two to the sixth power is 64, so a 6-bit keyspace contains 64 possible keys. The number of viable keys is usually smaller in most algorithms due to the presence of parity bits and other algorithmic overhead or security issues that restrict the use of some key values.

---

## Q32
**Question:** What problem drives the recommendation to physically destroy SSD drives to prevent data leaks when they are retired?

A. Degaussing only partially wipes the data on SSDs.
B. SSDs don't have data remanence.
C. SSDs are unable to perform a zero fill.
D. The built-in erase commands are not completely effective on some SSDs.

**Correct Answer:** D

**Explanation:** Research has shown that traditional methods of sanitizing files on SSDs were not reliable. SSDs remap data sectors as part of wear leveling, and erase commands are not consistently effective across multiple SSD brands. Zero fills can be performed on SSDs but may not be effective, much like erase commands. Degaussing doesn’t work on SSDs because they are flash media, rather than magnetic media.

---

## Q33
**Question:** GAD Systems is concerned about the risk of hackers stealing sensitive information stored on a file server. They choose to pursue a risk mitigation strategy. Which one of the following actions would support that strategy?

A. Encrypting the files
B. Deleting the files
C. Purchasing cyber-liability insurance
D. Taking no action

**Correct Answer:** A

**Explanation:** Encrypting the files reduces the probability that the data will be successfully stolen, so it is an example of risk mitigation. Deleting the files would be risk avoidance. Purchasing insurance would be risk transference. Taking no action would be risk acceptance.

---

## Q34
**Question:** How should samples be generated when assessing account management practices?

A. They should be generated by administrators.
B. The last 180 days of accounts should be validated.
C. Sampling should be conducted randomly.
D. Sampling is not effective, and all accounts should be audited.

**Correct Answer:** C

**Explanation:** Sampling should be done randomly to avoid human bias. Choosing a time frame may miss historic issues or only account for the current administrator’s processes. Sampling is an effective process if it is done on a truly random sample of sufficient size to provide effective coverage of the userbase.

---

## Q35
**Question:** The EU-U.S. Privacy Shield Framework relies on seven principles. Which of the following correctly lists all seven?

A. Awareness, selection, control, security, data integrity, access, recourse and enforcement
B. Notice, choice, accountability for onward transfer, security, data integrity and purpose limitation, access, recourse and enforcement
C. Privacy, security, control, notification, data integrity and purpose, access, enforcement
D. Submission, editing, updates, confidential, integrity, security, access

**Correct Answer:** B

**Explanation:** The EU-U.S. Privacy Shield principles are ■■   Notice ■■   Choice ■■   Accountability for Onward Transfer ■■   Security ■■   Data Integrity and Purpose Limitation ■■   Access ■■   Recourse, Enforcement, and Liability

---

## Q36
**Question:** Match the following numbered types of testing methodologies with the lettered correct level of knowledge:

Testing methodologies:
1. Black box
2. White box
3. Gray box

Level of knowledge:
A. Full knowledge of the system
B. Partial or incomplete knowledge
C. No prior knowledge of the system

**Correct Answer:** 1=C, 2=A, 3=B

**Explanation:** The testing methodologies match with the level of knowledge as follows: 1.    Black box: C. No prior knowledge of the system. 2.    White box: A. Full knowledge of the system. 3.    Gray box: B. Partial or incomplete knowledge.

---

## Q37
**Question:** What type of log is shown in the figure? The log consists of repeated lines each beginning with a client IP address, followed by a bracketed timestamp, an HTTP request such as GET /forum/viewtopic.php or GET /category/articles/page/3 with the HTTP/1.1 protocol version, a numeric response status code (503, 200, 301), a byte count, and a trailing browser or crawler user-agent string identifying clients such as Mozilla/5.0, a mail bot, and bingbot.

A. Firewall log
B. Change log
C. Application log
D. System log

**Correct Answer:** C

**Explanation:** The file clearly shows HTTP requests, as evidenced by the many GET commands. Therefore, this is an example of an application log from an HTTP server.

---

## Q38
**Question:** Alex works for the United States (U.S.) federal government and is required to ensure that the devices and components he acquires are not compromised. What program will he participate in to help ensure this?

A. TEMPEST
B. Trusted foundry
C. GovBuy
D. MITRE

**Correct Answer:** B

**Explanation:** The US Trusted Foundry program helps to protect the supply chain for components and devices by ensuring that the companies that produce and supply them are secure. TEMPEST is the name of a program aimed at capturing data from electronic emissions, GovBuy is not a government program or supplier, and MITRE conducts research and development for the US government.

---

## Q39
**Question:** When an attacker calls an organization's help desk and persuades them to reset a password for them due to the help desk employee's trust and willingness to help, what type of attack succeeded?

A. A human Trojan
B. Social engineering
C. Phishing
D. Whaling

**Correct Answer:** B

**Explanation:** Social engineering exploits humans to allow attacks to succeed. Since help desk employees are specifically tasked with being helpful, they may be targeted by attackers posing as legitimate employees. Trojans are a type of malware, whereas phishing is a targeted attack via electronic communication methods intended to capture passwords or other sensitive data. Whaling is a type of phishing aimed at high-profile or important targets.

---

## Q40
**Question:** When a user attempts to log into their online account, Google sends a text message with a code to their cell phone. What type of verification is this?

A. Knowledge-based authentication
B. Dynamic knowledge-based authentication
C. Out-of-band identity proofing
D. Risk-based identity proofing

**Correct Answer:** C

**Explanation:** Identity proofing that relies on a type of verification outside the initial environment that required the verification is out-of-band identity proofing. This type of verification relies on the owner of the phone or phone number having control of it but removes the ability for attackers to use only Internet-based resources to compromise an account. Knowledge-based authentication relies on answers to preselected information, whereas dynamic knowledge–based authentication builds questions using facts or data about the user. Risk-based identity proofing uses risk-based metrics to determine whether identities should be permitted or denied access. It is used to limit fraud in financial transactions, such as credit card purchases. This is a valid form of proofing but does not necessarily use an out-of-band channel, such as SMS.

---

## Q41
**Question:** What mathematical operation, when substituted for the blank lines shown here, would make the equations correct? The equations are: 8 ___ 6 = 2; 8 ___ 4 = 0; 10 ___ 3 = 1; 10 ___ 2 = 0.

A. MOD
B. XOR
C. NAND
D. DIV

**Correct Answer:** A

**Explanation:** The modulo function is the remainder value left over after an integer division operation takes place.

---

**Scenario for Q42-44:** The organization that Ben works for has a traditional onsite Active Directory environment that uses a manual provisioning process for each addition to their 350-employee company. As the company adopts new technologies, they are increasingly using software as a service applications to replace their internally developed software stack. Ben has been tasked with designing an identity management implementation that will allow his company to use cloud services while supporting their existing systems. The accompanying logical diagram shows an internal network sitting behind a corporate secure border, hosting employee workstations plus Active Directory, CRM, and database servers; the secure border connects out through the Internet to an external business partner and to a cloud e-commerce application.

---

## Q42
**Question:** (Ben's identity management scenario) If availability of authentication services is the organization's biggest priority, what type of identity platform should Ben recommend?

A. Onsite
B. Cloud based
C. Hybrid
D. Outsourced

**Correct Answer:** C

**Explanation:** A hybrid authentication service can provide authentication services both in the cloud and on-premises, ensuring that service outages due to interrupted links are minimized. An onsite service would continue to work during an Internet outage but would not allow the e-commerce website to authenticate. A cloud service would leave the corporate location offline. Outsourcing authentication does not indicate whether the solution is on- or off-premise and thus isn’t a useful answer.

---

## Q43
**Question:** (Ben's identity management scenario) If Ben needs to share identity information with the business partner shown, what should he investigate?

A. Single sign-on
B. Multifactor authentication
C. Federation
D. IDaaS

**Correct Answer:** C

**Explanation:** Federation links identity information between multiple organizations. Federating with a business partner can allow identification and authorization to occur between them, making integration much easier. Single sign-on would reduce the number of times a user has to log in but will not facilitate the sharing of identity information. Multifactor can help secure authentication, but again doesn’t help integrate with a third party. Finally, an identity as a service provider might provide federation but doesn’t guarantee it.

---

## Q44
**Question:** (Ben's identity management scenario) What technology is likely to be involved when Ben's organization needs to provide authentication and authorization assertions to their cloud e-commerce application?

A. Active Directory
B. SAML
C. RADIUS
D. SPML

**Correct Answer:** B

**Explanation:** Security Assertion Markup Language (SAML) is frequently used to integrate cloud services and provides the ability to make authentication and authorization assertions. Active Directory integrations are possible but are less common for cloud service providers, and RADIUS is not typically used for integrations like this. Service Provisioning Markup Language (SPML) is used to provision users, resources, and services, not for authentication and authorization.

---

## Q45
**Question:** Dave is responsible for password security in his organization and would like to strengthen the security of password files. He would like to defend his organization against the use of rainbow tables. Which one of the following techniques is specifically designed to frustrate the use of rainbow tables?

A. Password expiration policies
B. Salting
C. User education
D. Password complexity policies

**Correct Answer:** B

**Explanation:** Rainbow tables use precomputed password hashes to conduct cracking attacks against password files. They may be frustrated by the use of salting, which adds a specified value to the password prior to hashing, making it much more difficult to perform precomputation. Password expiration policies, password complexity policies, and user education may all contribute to password security, but they are not direct defenses against the use of rainbow tables.

---

## Q46
**Question:** Which one of the following is a single system designed to attract attackers because it seemingly contains sensitive information or other attractive resources?

A. Honeynet
B. Darknet
C. Honeypot
D. Pseudoflaw

**Correct Answer:** C

**Explanation:** A honeypot is a decoy computer system used to bait intruders into attacking. A honeynet is a network of multiple honeypots that creates a more sophisticated environment for intruders to explore. A pseudoflaw is a false vulnerability in a system that may attract an attacker. A darknet is a segment of unused network address space that should have no network activity and, therefore, may be easily used to monitor for illicit activity.

---

## Q47
**Question:** When evaluating biometric devices, what is another term used to describe the equal error rate?

A. FAR
B. FRR
C. CER
D. ERR

**Correct Answer:** C

**Explanation:** The crossover error rate (CER) is the point where both the false acceptance rate and the false rejection rate cross. CER and ERR, or equal error rate, mean the same thing and are used interchangeably.

---

## Q48
**Question:** Match the following lettered factors to their numbered type:

Factors:
A. A PIN
B. A token
C. A fingerprint
D. A password
E. A smart card

Types:
1. Type 1
2. Type 2
3. Type 3
4. Type 4

**Correct Answer:** A=1, B=2, C=3, D=1, E=2

**Explanation:** The factors match to the types as follows: A. A PIN: Type 1. B.   A token: Type 2. C.   A fingerprint: Type 3. D.   A password: Type 1. E.   A smartcard: Type 2.

---

## Q49
**Question:** Sean suspects that an individual in his company is smuggling out secret information despite his company's careful use of data loss prevention systems. He discovers that the suspect is posting photos, such as a photograph of an antique coin, to public Internet message boards. What type of technique may the individuals be using to hide messages inside this image?

A. Watermarking
B. VPN
C. Steganography
D. Covert timing channel

**Correct Answer:** C

**Explanation:** Steganography is the art of using cryptographic techniques to embed secret messages within other content. Steganographic algorithms work by making invisible alterations to files, such as modifying the least significant bits of the many bits that make up image files. VPNs may be used to obscure secret communications, but they provide protection in transit and can’t be used to embed information in an image. Watermarking does embed information in an image but with the intent of protecting intellectual property. A still image would not be used for a covert timing channel because it is a fixed file.

---

## Q50
**Question:** Roger is concerned that a third-party firm hired to develop code for an internal application will embed a backdoor in the code. The developer retains rights to the intellectual property and will only deliver the software in its final form. Which one of the following languages would be least susceptible to this type of attack because it would provide Roger with code that is human-readable in its final form?

A. JavaScript
B. C
C. C++
D. Java

**Correct Answer:** A

**Explanation:** JavaScript is an interpreted language so the code is not compiled prior to execution, allowing Roger to inspect the contents of the code. C, C++, and Java are all compiled languages—a compiler produces an executable file that is not human-readable.

---

## Q51
**Question:** Jesse is looking at the /etc/passwd file on a system configured to use shadowed passwords. What should she expect to see in the password field of this file?

A. Plaintext passwords
B. Encrypted passwords
C. Hashed passwords
D. x

**Correct Answer:** D

**Explanation:** When a system is configured to use shadowed passwords, the /etc/passwd file contains only the character x in the place of a password. It would not contain any passwords, in either plaintext, encrypted, or hashed form.

---

## Q52
**Question:** SYN floods rely on implementations of what protocol to cause denial of service conditions?

A. IGMP
B. UDP
C. TCP
D. ICMP

**Correct Answer:** C

**Explanation:** SYN floods rely on the TCP implementation on machines and network devices to cause denial of service conditions.

---

## Q53
**Question:** What principle states that an individual should make every effort to complete his or her responsibilities in an accurate and timely manner?

A. Least privilege
B. Separation of duties
C. Due care
D. Due diligence

**Correct Answer:** D

**Explanation:** The due care principle states that an individual should react in a situation using the same level of care that would be expected from any reasonable person. It is a very broad standard. The due diligence principle is a more specific component of due care that states that an individual assigned a responsibility should exercise due care to complete it accurately and in a timely manner.

---

## Q54
**Question:** Cable modems, ISDN, and DSL are all examples of what type of technology?

A. Baseband
B. Broadband
C. Digital
D. Broadcast

**Correct Answer:** B

**Explanation:** ISDN, cable modems, DSL, and T1 and T3 lines are all examples of broadband technology that can support multiple simultaneous signals. They are analog, not digital, and are not broadcast technologies.

---

## Q55
**Question:** What penetration testing technique can best help assess training and awareness issues?

A. Port scanning
B. Discovery
C. Social engineering
D. Vulnerability scanning

**Correct Answer:** C

**Explanation:** Social engineering is the best answer, as it can be useful to penetration testers who are asked to assess whether staff members are applying security training and have absorbed the awareness messages the organization uses. Port and vulnerability scanning find technical issues that may be related to awareness or training issues but that are less likely to be directly related. Discovery can involve port scanning or other data-gathering efforts but is also less likely to be directly related to training and awareness.

---

## Q56
**Question:** Bill implemented RAID level 5 on a server that he operates using a total of three disks. How many disks may fail without the loss of data?

A. 0
B. 1
C. 2
D. 3

**Correct Answer:** B

**Explanation:** RAID level 5 is also known as disk striping with parity. It uses three or more disks, with one disk containing parity information used to restore data to another disk in the event of failure. When used with three disks, RAID 5 is able to withstand the loss of a single disk.

---

## Q57
**Question:** Data is sent as bits at what layer of the OSI model?

A. Transport
B. Network
C. Data Link
D. Physical

**Correct Answer:** D

**Explanation:** The Physical layer deals with the electrical impulses or optical pulses that are sent as bits to convey data.

---

## Q58
**Question:** Bert is considering the use of an infrastructure as a service cloud computing partner to provide virtual servers. Which one of the following would be a vendor responsibility in this scenario?

A. Maintaining the hypervisor
B. Managing operating system security settings
C. Maintaining the host firewall
D. Configuring server access control

**Correct Answer:** A

**Explanation:** In an IaaS server environment, the customer retains responsibility for most server security operations under the shared responsibility model. This includes managing OS security settings, maintaining host firewalls, and configuring server access control. The vendor would be responsible for all security mechanisms at the hypervisor layer and below.

---

## Q59
**Question:** When Ben records data and then replays it against his test website to verify how it performs based on a real production workload, what type of performance monitoring is he undertaking?

A. Passive
B. Proactive
C. Reactive
D. Replay

**Correct Answer:** B

**Explanation:** Proactive monitoring, aka synthetic monitoring, uses recorded or generated traffic to test systems and software. Passive monitoring uses a network span, tap, or other device to capture traffic to be analyzed. Reactive and replay are not industry terms for types of monitoring.

---

## Q60
**Question:** What technology ensures that an operating system allocates separate memory spaces used by each application on a system?

A. Abstraction
B. Layering
C. Data hiding
D. Process isolation

**Correct Answer:** D

**Explanation:** Process isolation ensures that the operating system allocates a separate area of memory for each process, preventing processes from seeing each other’s data. This is a requirement for multilevel security systems.

---

## Q61
**Question:** Alan is considering the use of new identification cards in his organization that will be used for physical access control. He comes across a sample card and is unsure of the technology. He breaks it open and sees the internal construction: a large loop of fine copper wire coiled around the perimeter of the card, connected to a single tiny embedded chip, with no external contact pads or magnetic material. What type of card is this?

A. Smart card
B. Proximity card
C. Magnetic stripe
D. Phase-two card

**Correct Answer:** B

**Explanation:** The use of an electromagnetic coil inside the card indicates that this is a proximity card.

---

## Q62
**Question:** Mark is planning a disaster recovery test for his organization. He would like to perform a live test of the disaster recovery facility but does not want to disrupt operations at the primary facility. What type of test should Mark choose?

A. Full interruption test
B. Checklist review
C. Parallel test
D. Tabletop exercise

**Correct Answer:** C

**Explanation:** During a parallel test, the team actually activates the disaster recovery site for testing, but the primary site remains operational. During a full interruption test, the team takes down the primary site and confirms that the disaster recovery site is capable of handling regular operations. The full interruption test is the most thorough test but also the most disruptive. The checklist review is the least disruptive type of disaster recovery test. During a checklist review, team members each review the contents of their disaster recovery checklists on their own and suggest any necessary changes. During a tabletop exercise, team members come together and walk through a scenario without making any changes to information systems.

---

## Q63
**Question:** Which one of the following is not a principle of the Agile approach to software development?

A. The best architecture, requirements, and designs emerge from self-organizing teams.
B. Deliver working software infrequently, with an emphasis on creating accurate code over longer timelines.
C. Welcome changing requirements, even late in the development process.
D. Simplicity is essential.

**Correct Answer:** B

**Explanation:** The Agile approach to software development embraces 12 core principles, found in the Agile Manifesto. One of these principles is that the best architecture, requirements, and designs emerge from self-organizing teams. Another is that teams should welcome changing requirements at any step in the process. A third is that simplicity is essential. The Agile approach emphasizes delivering software frequently, not infrequently.

---

## Q64
**Question:** During a security audit, Susan discovers that the organization is using hand geometry scanners as the access control mechanism for their secure data center. What recommendation should Susan make about the use of hand geometry scanners?

A. They have a high FRR and should be replaced.
B. A second factor should be added because they are not a good way to reliably distinguish individuals.
C. The hand geometry scanners provide appropriate security for the data center and should be considered for other high-security areas.
D. They may create accessibility concerns, and an alternate biometric system should be considered.

**Correct Answer:** B

**Explanation:** Hand geometry scanners assess the physical dimensions of an individual’s hand but do not verify other unique factors about the individual, or even verify if they are alive. This means that hand geometry scanners should not be implemented as the sole authentication factor for secure environments. Hand geometry scanners do not have an abnormally high FRR and do not stand out as a particular issue from an accessibility standpoint compared to other biometric systems.

---

## Q65
**Question:** Colleen is conducting a business impact assessment for her organization. What metric provides important information about the amount of time that the organization may be without a service before causing irreparable harm?

A. MTD
B. ALE
C. RPO
D. RTO

**Correct Answer:** A

**Explanation:** The maximum tolerable downtime (MTD) is the amount of time that a business may be without a service before irreparable harm occurs. This measure is sometimes also called maximum tolerable outage (MTO).

---

## Q66
**Question:** An attack that changes a symlink on a Linux system between the time that an account's rights to the file are verified and the file is accessed is an example of what type of attack?

A. Unlinking
B. Tick/tock
C. setuid
D. TOCTOU

**Correct Answer:** D

**Explanation:** Attacks that change a symlink between the time that rights are checked and the file is accessed, in order to access a file that the account does not have rights to, are time of check to time of use (TOCTOU) attacks, a form of race condition. Unlinking removes names from a Linux filesystem, setuid allows a user to run an executable with the permissions of its owner, and tick/tock is not a type of attack or Linux command.

---

## Q67
**Question:** An authentication factor that is "something you have," and that typically includes a microprocessor and one or more certificates, is what type of authenticator?

A. A smart card
B. A token
C. A Type I validator
D. A Type III authenticator

**Correct Answer:** A

**Explanation:** Smartcards are a Type II authentication factor and include both a microprocessor and at least one certificate. Since they are something you have, they’re not a Type I or III authentication factor. Tokens do not necessarily contain certificates.

---

## Q68
**Question:** What term best describes an attack that relies on stolen or falsified authentication credentials to bypass an authentication mechanism?

A. Spoofing
B. Replay
C. Masquerading
D. Modification

**Correct Answer:** C

**Explanation:** Masquerading (or impersonation) attacks use stolen or falsified credentials to bypass authentication mechanisms. Spoofing attacks rely on falsifying an identity like an IP address or hostname without credentials. Replay attacks are a more specific type of masquerading attack that relies on captured network traffic to reestablish authorized connections. Modification attacks occur when captured packets are modified and replayed to a system to attempt to perform an action.

---

## Q69
**Question:** Lisa wants to integrate with a cloud identity provider that uses OAuth 2.0, and she wants to select an appropriate authentication framework. Which of the following best suits her needs?

A. OpenID Connect
B. SAML
C. RADIUS
D. Kerberos

**Correct Answer:** A

**Explanation:** OpenID Connect is an authentication layer that works with OAuth 2.0 as its underlying authorization framework. It has been widely adopted by cloud service providers and is widely supported.

---

## Q70
**Question:** Owen recently designed a security access control structure that prevents a single user from simultaneously holding the role required to create a new vendor and the role required to issue a check. What principle is Owen enforcing?

A. Two-person control
B. Least privilege
C. Separation of duties
D. Job rotation

**Correct Answer:** C

**Explanation:** This scenario describes separation of duties—not allowing the same person to hold two roles that, when combined, are sensitive. While two-person control is a similar concept, it does not apply in this case because the scenario does not say that either action requires the concurrence of two users.

---

## Q71
**Question:** Denise is preparing for a trial relating to a contract dispute between her company and a software vendor. The vendor is claiming that Denise made a verbal agreement that amended their written contract. What rule of evidence should Denise raise in her defense?

A. Real evidence rule
B. Best evidence rule
C. Parol evidence rule
D. Testimonial evidence rule

**Correct Answer:** C

**Explanation:** The parol evidence rule states that when an agreement between two parties is put into written form, it is assumed to be the entire agreement unless amended in writing. The best evidence rule says that a copy of a document is not admissible if the original document is available. Real evidence and testimonial evidence are evidence types, not rules of evidence.

---

## Q72
**Question:** While Lauren is monitoring traffic on two ends of a network connection, she sees traffic that is inbound to a public IP address show up inside the production network bound for an internal host that uses an RFC 1918 reserved address. What technology should she expect is in use at the network border?

A. NAT
B. VLANs
C. S/NAT
D. BGP

**Correct Answer:** A

**Explanation:** Network Address Translation (NAT) translates an internal address to an external address. VLANs are used to logically divide networks, BGP is a routing protocol, and S/NAT is a made-up term.

---

## Q73
**Question:** Which of the following statements about SSAE-18 is not true?

A. It mandates a specific control set.
B. It is an attestation standard.
C. It is used for external audits.
D. It uses a framework, including SOC 1, SOC 2, and SOC 3 reports.

**Correct Answer:** A

**Explanation:** SSAE-18 does not assert specific controls. Instead, it reviews the use and application of controls in an audited organization. It is an attestation standard, used for external audits, and forms part of the underlying framework for SOC 1, 2, and 3 reports.

---

## Q74
**Question:** What does a constrained user interface do?

A. It prevents unauthorized users from logging in.
B. It limits the data visible in an interface based on the content.
C. It limits the access a user is provided based on what activity they are performing.
D. It limits what users can do or see based on privileges.

**Correct Answer:** D

**Explanation:** A constrained user interface restricts what users can see or do based on their privileges. This can result in grayed-out or missing menu items, or other interface changes. Activity-based controls are called context-dependent controls, whereas controls based on the content of an object are content-dependent controls. Preventing unauthorized users from logging in is a basic authentication function.

---

## Q75
**Question:** Greg is building a disaster recovery plan for his organization and would like to determine the amount of time that it should take to restore a particular IT service after an outage. What variable is Greg calculating?

A. MTD
B. RTO
C. RPO
D. SLA

**Correct Answer:** B

**Explanation:** The recovery time objective (RTO) is the amount of time expected to return an IT service or component to operation after a failure. The maximum tolerable downtime (MTD) is the longest amount of time that an IT service or component may be unavailable without causing serious damage to the organization. The recovery point objective (RPO) identifies the maximum amount of data, measured in time, that may be lost during a recovery effort. Service-level agreements (SLAs) are written contracts that document service expectations.

---

## Q76
**Question:** What business process typically requires sign-off from a manager before modifications are made to a system?

A. SDN
B. Release management
C. Change management
D. Versioning

**Correct Answer:** C

**Explanation:** Change management typically requires sign-off from a manager or supervisor before changes are made. This helps to ensure proper awareness and communication. SDN stands for software-defined networking, release management is the process that new software releases go through to be accepted, and versioning is used to differentiate versions of software, code, or other objects.

---

## Q77
**Question:** What type of fire extinguisher is useful against liquid-based fires?

A. Class A
B. Class B
C. Class C
D. Class D

**Correct Answer:** B

**Explanation:** Class B fire extinguishers use carbon dioxide, halon, or soda acid as their suppression material and are useful against liquid-based fires. Water may not be used against liquid-based fires because it may cause the burning liquid to splash, and many burning liquids, such as oil, will float on water.

---

## Q78
**Question:** The company Chris works for has notifications posted at each door reminding employees to be careful to not allow people to enter when they do. Which type of controls best describes this?

A. Detective
B. Physical
C. Preventive
D. Directive

**Correct Answer:** D

**Explanation:** Notifications and procedures like the signs posted at the company Chris works for are examples of directive access controls. Detective controls are designed to operate after the fact. The doors and the locks on them are examples of physical controls. Preventive controls are designed to stop an event, and could also include the locks that are present on the doors.

---

## Q79
**Question:** Which one of the following principles is not included in the seven EU-U.S. Privacy Shield provisions?

A. Access
B. Security
C. Recourse
D. Nonrepudiation

**Correct Answer:** D

**Explanation:** The seven principles that the EU-U.S. Privacy Shield spell out for handling personal information are notice, choice, accountability for onward transfer, security, data integrity and purpose limitation, access, and recourse, enforcement, and liability.

---

## Q80
**Question:** What group is eligible to receive safe harbor protection under the terms of the Digital Millennium Copyright Act (DMCA)?

A. Music producers
B. Book publishers
C. Internet service providers
D. Banks

**Correct Answer:** C

**Explanation:** The DMCA provides safe harbor protection for the operators of Internet service providers who only handle information as a common carrier for transitory purposes.

---

## Q81
**Question:** Alex is the system owner for the HR system at a major university. According to NIST SP 800-18, what action should he take when a significant change occurs in the system?

A. He should develop a data confidentiality plan.
B. He should update the system security plan.
C. He should classify the data the system contains.
D. He should select custodians to handle day-to-day operational tasks.

**Correct Answer:** B

**Explanation:** According to NIST SP 800-18, a system owner should update the system security plan when the system they are responsible for undergoes a significant change. Classification, selection of custodians, and designing ways to protect data confidentiality might occur if new data was added but should have already been done otherwise.

---

**Scenario for Q82-84:** Alex has been with the university he works at for over 10 years. During that time, he has been a system administrator and a database administrator, and he has worked in the university's help desk. He is now a manager for the team that runs the university's web applications. The accompanying provisioning diagram shows a central Provisioning System fed by an upstream source labelled A, which in turn provisions accounts outward to B (Application Servers), C (Database Servers), D (Active Directory Enabled Workstations), E (Directory Server), and F (Incident Management System).

---

## Q82
**Question:** (Alex's provisioning scenario) If Alex hires a new employee and the employee's account is provisioned after HR manually inputs information into the provisioning system based on data Alex provides via a series of forms, what type of provisioning has occurred?

A. Discretionary account provisioning
B. Workflow-based account provisioning
C. Automated account provisioning
D. Self-service account provisioning

**Correct Answer:** B

**Explanation:** Provisioning that occurs through an established workflow, such as through an HR process, is workflow-based account provisioning. If Alex had set up accounts for his new hire on the systems he manages, he would have been using discretionary account provisioning. If the provisioning system allowed the new hire to sign up for an account on their own, they would have used self-service account provisioning, and if there was a central, software-driven process, rather than HR forms, it would have been automated account provisioning.

---

## Q83
**Question:** (Alex's provisioning scenario) Alex has access to B, C, and D — the application servers, the database servers, and the Active Directory enabled workstations. What concern should he raise to the university's identity management team?

A. The provisioning process did not give him the rights he needs.
B. He has excessive privileges.
C. Privilege creep may be taking place.
D. Logging is not properly enabled.

**Correct Answer:** C

**Explanation:** As Alex has changed roles, he retained access to systems that he no longer administers. The provisioning system has provided rights to workstations and the application servers he manages, but he should not have access to the databases he no longer administers. Privilege levels are not specified, so we can’t determine if he has excessive rights. Logging may or may not be enabled, but it isn’t possible to tell from the diagram or problem.

---

## Q84
**Question:** (Alex's provisioning scenario) When Alex changes roles, what should occur?

A. He should be de-provisioned and a new account should be created.
B. He should have his new rights added to his existing account.
C. He should be provisioned for only the rights that match his role.
D. He should have his rights set to match those of the person he is replacing.

**Correct Answer:** C

**Explanation:** When a user’s role changes, they should be provisioned based on their role and other access entitlements. De-provisioning and re-provisioning is time-consuming and can lead to problems with changed IDs and how existing credentials work. Simply adding new rights leads to privilege creep, and matching another user’s rights can lead to excessive privileges due to privilege creep for that other user.

---

## Q85
**Question:** Robert is reviewing a system that has been assigned the EAL2 evaluation assurance level under the Common Criteria. What is the highest level of assurance that he may have about the system?

A. It has been functionally tested.
B. It has been structurally tested.
C. It has been formally verified, designed, and tested.
D. It has been semiformally designed and tested.

**Correct Answer:** B

**Explanation:** EAL2 assurance applies when the system has been structurally tested. It is the second- to-lowest level of assurance under the Common Criteria.

---

## Q86
**Question:** Adam is processing an access request for an end user. What two items should he verify before granting the access?

A. Separation and need to know
B. Clearance and endorsement
C. Clearance and need to know
D. Second factor and clearance

**Correct Answer:** C

**Explanation:** Before granting any user access to information, Adam should verify that the user has an appropriate security clearance as well as a business need to know the information in question.

---

## Q87
**Question:** During what phase of the electronic discovery reference model does an organization ensure that potentially discoverable information is protected against alteration or deletion?

A. Identification
B. Preservation
C. Collection
D. Production

**Correct Answer:** B

**Explanation:** During the preservation phase, the organization ensures that information related to the matter at hand is protected against intentional or unintentional alteration or deletion. The identification phase locates relevant information but does not preserve it. The collection phase occurs after preservation and gathers responsive information. The processing phase performs a rough cut of the collected information for relevance.

---

## Q88
**Question:** Nessus, OpenVAS, and SAINT are all examples of what type of tool?

A. Port scanners
B. Patch management suites
C. Port mappers
D. Vulnerability scanners

**Correct Answer:** D

**Explanation:** Nessus, OpenVAS, the EU-U.S. Privacy Shield scanner and manager, and SAINT are all vulnerability scanning tools. All provide port scanning capabilities as well but are more than simple port scanning tools.

---

## Q89
**Question:** Harry would like to access a document owned by Sally stored on a file server. Applying the subject/object model to this scenario, who or what is the object of the resource request?

A. Harry
B. Sally
C. File server
D. Document

**Correct Answer:** D

**Explanation:** In the subject/object model, the object is the resource being requested by a subject. In this example, Harry would like access to the document, making the document the object of the request.

---

## Q90
**Question:** What is the process that occurs when the Session layer removes the header from data sent by the Transport layer?

A. Encapsulation
B. Packet unwrapping
C. De-encapsulation
D. Payloading

**Correct Answer:** C

**Explanation:** The process of removing a header (and possibly a footer) from the data received from a previous layer in the OSI model is known as de-encapsulation. Encapsulation occurs when the header and/or footer are added. Payloads are part of a virus or malware package that are delivered to a target, and packet unwrapping is a made-up term.

---

## Q91
**Question:** Which of the following tools is best suited to testing known exploits against a system?

A. Nikto
B. Ettercap
C. Metasploit
D. THC Hydra

**Correct Answer:** C

**Explanation:** Metasploit is a tool used to exploit known vulnerabilities. Nikto is a web application and server vulnerability scanning tool, Ettercap is a man-in-the-middle attack tool, and THC Hydra is a password brute-force tool.

---

## Q92
**Question:** What markup language uses the concepts of a Requesting Authority, a Provisioning Service Point, and a Provisioning Service Target to handle its core functionality?

A. SAML
B. SAMPL
C. SPML
D. XACML

**Correct Answer:** C

**Explanation:** Service Provisioning Markup Language (SPML) uses Requesting Authorities to issue SPML requests to a Provisioning Service Point. Provisioning Service Targets are often user accounts, and are required to be allowed unique identification of the data in its implementation. SAML is used for security assertions, SAMPL is an algebraic modeling language, and XACML is an access control markup language used to describe and process access control policies in an XML format.

---

## Q93
**Question:** What type of risk assessment uses tools such as the one shown here — a two-by-two matrix with Probability on the vertical axis and Impact on the horizontal axis, whose four cells are labelled Low Risk, Moderate Risk, Moderate Risk, and High Risk rather than carrying numeric values?

A. Quantitative
B. Loss expectancy
C. Financial
D. Qualitative

**Correct Answer:** D

**Explanation:** The use of a probability/impact matrix is the hallmark of a qualitative risk assessment It uses subjective measures of probability and impact, such as “high” and “low,” in place of quantitative measures.

---

## Q94
**Question:** MAC models use three types of environments. Which of the following is not a mandatory access control design?

A. Hierarchical
B. Bracketed
C. Compartmentalized
D. Hybrid

**Correct Answer:** B

**Explanation:** Mandatory access control systems can be hierarchical, where each domain is ordered and related to other domains above and below it; compartmentalized, where there is no relationship between each domain; or hybrid, where both hierarchy and compartments are used. There is no concept of bracketing in mandatory access control design.

---

## Q95
**Question:** What level of RAID is also called disk striping with parity?

A. RAID 0
B. RAID 1
C. RAID 5
D. RAID 10

**Correct Answer:** C

**Explanation:** RAID level 5 is also known as disk striping with parity. RAID 0 is called disk striping. RAID 1 is called disk mirroring. RAID 10 is known as a stripe of mirrors.

---

## Q96
**Question:** Sally is wiring a gigabit Ethernet network. What cabling choices should she make to ensure she can use her network at the full 1000 Mbps she wants to provide to her users?

A. Cat 5 and Cat 6
B. Cat 5e and Cat 6
C. Cat 4e and Cat 5e
D. Cat 6 and Cat 7

**Correct Answer:** B

**Explanation:** Category 5e and Category 6 UTP cable are both rated to 1000 Mbps. Cat 5 (not Cat 5e) is only rated to 100 Mbps, whereas Cat 7 is rated to 10 Gbps. There is no Cat 4e.

---

## Q97
**Question:** Which one of the following is typically considered a business continuity task?

A. Business impact assessment
B. Alternate facility selection
C. Activation of cold sites
D. Restoration of data from backup

**Correct Answer:** A

**Explanation:** Developing a business impact assessment is an integral part of the business continuity planning effort. The selection of alternate facilities, activation of those facilities, and restoration of data from backup are all disaster recovery tasks.

---

## Q98
**Question:** Robert is the network administrator for a small business and recently installed a new firewall. After seeing signs of unusually heavy network traffic, he checked his intrusion detection system, which reported that a smurf attack was under way. What firewall configuration change can Robert make to most effectively prevent this attack?

A. Block the source IP address of the attack.
B. Block inbound UDP traffic.
C. Block the destination IP address of the attack.
D. Block inbound ICMP traffic.

**Correct Answer:** D

**Explanation:** Smurf attacks use a distributed attack approach to send ICMP echo replies at a targeted system from many different source addresses. The most effective way to block this attack would be to block inbound ICMP traffic. Blocking the source addresses is not feasible because the attacker would likely simply change the source addresses. Blocking destination addresses would likely disrupt normal activity. The smurf attack does not use UDP, so blocking that traffic would have no effect.

---

## Q99
**Question:** Which one of the following types of firewalls does not have the ability to track connection status between different packets?

A. Stateful inspection
B. Application proxy
C. Packet filter
D. Next generation

**Correct Answer:** C

**Explanation:** Static packet filtering firewalls are known as first-generation firewalls and do not track connection state. Stateful inspection, application proxying, and next-generation firewalls all add connection state tracking capability.

---

## Q100
**Question:** Which of the following is used only to encrypt data in transit over a network and cannot be used to encrypt data at rest?

A. TKIP
B. AES
C. 3DES
D. RSA

**Correct Answer:** A

**Explanation:** TKIP is only used as a means to encrypt transmissions and is not used for data at rest. RSA, AES, and 3DES are all used on data at rest as well as data in transit.

---

## Q101
**Question:** What type of fuzzing is known as intelligent fuzzing?

A. Zzuf
B. Mutation
C. Generational
D. Code based

**Correct Answer:** C

**Explanation:** Generational fuzzing is also known as intelligent fuzzing because it relies on the development of data models using an understanding of how the data is used by the program. zzuf is a fuzzing program. Mutation simply modifies the inputs each time, and code based is not a description used for a type of fuzzing.

---

## Q102
**Question:** Matthew is experiencing issues with the quality of network service on his organization's network. The primary symptom is that packets are occasionally taking too long to travel from their source to their destination. The length of this delay changes for individual packets. What term describes the issue Matthew is facing?

A. Latency
B. Jitter
C. Packet loss
D. Interference

**Correct Answer:** B

**Explanation:** Latency is a delay in the delivery of packets from their source to their destination. Jitter is a variation in the latency for different packets. Packet loss is the disappearance of packets in transit that requires retransmission. Interference is electrical noise or other disruptions that corrupt the contents of packets.

---

## Q103
**Question:** Which of the following multifactor authentication technologies provides both low management overhead and flexibility?

A. Biometrics
B. Software tokens
C. Synchronous hardware tokens
D. Asynchronous hardware tokens

**Correct Answer:** B

**Explanation:** Software tokens are flexible, with delivery options including mobile applications, SMS, and phone delivery. They have a relatively low administrative overhead, as users can typically self-manage. Biometrics require significant effort to register users and to deploy and maintain infrastructure, and require hardware at each authentication location. Both types of hardware tokens can require additional overhead for distribution and maintenance, and token failure can cause support challenges.

---

## Q104
**Question:** What type of testing would validate support for all the web browsers that are supported by a web application?

A. Regression testing
B. Interface testing
C. Fuzzing
D. White box testing

**Correct Answer:** B

**Explanation:** Web applications communicate with web browsers via an interface, making interface testing the best answer here. Regression testing might be used as part of the interface test but is too specific to be the best answer. Similarly, the test might be a white box, or full knowledge test, but interface testing better describes this specific example. Fuzzing is less likely as part of a browser compatibility test, as it tests unexpected inputs, rather than functionality.

---

## Q105
**Question:** Kathleen is implementing an access control system for her organization and builds the following array: Reviewers: update files, delete files; Submitters: upload files; Editors: upload files, update files; Archivists: delete files. What type of access control system has Kathleen implemented?

A. Role-based access control
B. Task-based access control
C. Rule-based access control
D. Discretionary access control

**Correct Answer:** A

**Explanation:** Role-based access control gives each user an array of permissions based on their position in the organization, such as the scheme shown here. Task-based access control is not a standard approach. Rule-based access controls use rules that apply to all subjects, which isn’t something we see in the list. Discretionary access control gives object owners rights to choose how the objects they own are accessed, which is not what this list shows.

---

## Q106
**Question:** Alan is installing a fire suppression system that will kick in after a fire breaks out and protect the equipment in the data center from extensive damage. What metric is Alan attempting to lower?

A. Likelihood
B. RTO
C. RPO
D. Impact

**Correct Answer:** D

**Explanation:** Fire suppression systems do not stop a fire from occurring but do reduce the damage that fires cause. This is an example of reducing risk by lowering the impact of an event.

---

## Q107
**Question:** Alan's Wrenches recently developed a new manufacturing process for its product. They plan to use this technology internally and not share it with others. They would like it to remain protected for as long as possible. What type of intellectual property protection is best suited for this situation?

A. Patent
B. Copyright
C. Trademark
D. Trade secret

**Correct Answer:** D

**Explanation:** Patents and trade secrets can both protect intellectual property in the form of a process. Patents require public disclosure and have expiration dates while trade secrets remain in force for as long as they remain secret. Therefore, trade secret protection most closely aligns with the company’s goals.

---

## Q108
**Question:** Ben wants to interface with the National Vulnerability Database using a standardized protocol. What option should he use to ensure that the tools he builds work with the data contained in the NVD?

A. XACML
B. SCML
C. VSML
D. SCAP

**Correct Answer:** D

**Explanation:** The Security Content Automation Protocol (SCAP) is a suite of specifications used to handle vulnerability and security configuration information. The National Vulnerability Database provided by NIST uses SCAP. XACML is the eXtensible Access Control Markup Language, an OASIS standard used for access control decisions, and neither VSML nor SCML are industry terms.

---

## Q109
**Question:** Which of the following is not one of the three components of the DevOps model?

A. Software development
B. Change management
C. Quality assurance
D. Operations

**Correct Answer:** B

**Explanation:** The three components of the DevOps model are software development, operations, and quality assurance.

---

## Q110
**Question:** In the figure shown here, Harry's request to read the data file is blocked. Harry has a Secret security clearance, and the data file has a Top Secret classification. What principle of the Bell-LaPadula model blocked this request?

A. Simple Security Property
B. Simple Integrity Property
C. *-Security Property
D. Discretionary Security Property

**Correct Answer:** A

**Explanation:** The Simple Security Property prevents an individual from reading information at a higher security level than his or her clearance allows. This is also known as the “no read up” rule. The Simple Integrity Property says that a user can’t write data to a higher integrity level than their own. The *-Security Property says that users can’t write data to a lower security level than their own. The Discretionary Security Property allows the use of a matrix to determine access permissions.

---

## Q111
**Question:** Norm is starting a new software project with a vendor that uses an SDLC approach to development. When he arrives on the job, he receives a document with the following sections: an Executive Summary section with a high-level schedule of key activities and milestones; detailed project tasks for the applicable SDLC phases; and special interest areas tracked outside the SDLC phase areas as required. What type of planning document is this?

A. Functional requirements
B. Work breakdown structure
C. Test analysis report
D. Project plan

**Correct Answer:** B

**Explanation:** The work breakdown structure (WBS) is an important project management tool that divides the work done for a large project into smaller components. It is not a project plan because it does not describe timing or resources. Test analyses are used during later phases of the development effort to report test results. Functional requirements may be included in a work breakdown structure, but they are not the full WBS.

---

## Q112
**Question:** Kolin is searching for a network security solution that will allow him to help reduce zero-day attacks while using identities to enforce a security policy on systems before they connect to the network. What type of solution should Kolin implement?

A. A firewall
B. A NAC system
C. An intrusion detection system
D. Port security

**Correct Answer:** B

**Explanation:** Network Access Control (NAC) systems can be used to authenticate users and then validate their system’s compliance with a security standard before they are allowed to connect to the network. Enforcing security profiles can help reduce zero-day attacks, making NAC a useful solution. A firewall can’t enforce system security policies, whereas an IDS can only monitor for attacks and alarm when they happen. Thus, neither a firewall nor an IDS meets Kolin’s needs. Finally, port security is a MAC address–based security feature that can only restrict which systems or devices can connect to a given port.

---

## Q113
**Question:** Gwen comes across an application that is running under a service account on a web server. The service account has full administrative rights to the server. What principle of information security does this violate?

A. Need to know
B. Separation of duties
C. Least privilege
D. Job rotation

**Correct Answer:** C

**Explanation:** This scenario violates the least privilege principle because an application should never require full administrative rights to run. Gwen should update the service account to have only the privileges necessary to support the application.

---

## Q114
**Question:** Which of the following is not a type of structural coverage in a code review process?

A. Statement
B. Trace
C. Loop
D. Data flow

**Correct Answer:** B

**Explanation:** Trace coverage is not a type of structural coverage. Common types of structural coverage include statement, branch or decision coverage, loop coverage, path coverage, and data flow coverage.

---

## Q115
**Question:** Which of the following tools is best suited to the information gathering phase of a penetration test?

A. Whois
B. zzuf
C. Nessus
D. Metasploit

**Correct Answer:** A

**Explanation:** During the information gathering and discovery phase of a penetration test, testers will gather information about the target. Whois can provide information about an organization, including IP ranges, physical addresses, and staff contacts. Nessus would be useful during a vulnerability detection phase, and Metasploit would be useful during exploitation. zzuf is a fuzzing tool and is less likely to be used during a penetration test.

---

**Scenario for Q116-118:** During a web application vulnerability scanning test, Steve runs Nikto against a web server he believes may be vulnerable to attacks. The Nikto output reports the target running Apache 2.2.8 on Ubuntu with PHP 5.2.4, notes that the Apache version appears to be outdated, and lists findings including: the HTTP TRACE method is active, suggesting the host is vulnerable to XST (OSVDB-877); phpinfo.php contains PHP configuration information; directory indexing is found on the /doc/, /test/, and /icons/ directories; the /doc/ directory is browsable; index.php reveals potentially sensitive information via certain HTTP requests containing specific query strings; a phpMyAdmin directory is found and should be protected or limited to authorized hosts; and an Apache default README file is present. The scan checked 6456 items and reported 1 error and 15 items on the remote host.

---

## Q116
**Question:** (Steve's Nikto scan scenario) Why does Nikto flag the /test directory?

A. The /test directory allows administrative access to PHP.
B. It is used to store sensitive data.
C. Test directories often contain scripts that can be misused.
D. It indicates a potential compromise.

**Correct Answer:** C

**Explanation:** Test directories often include scripts that may have poor protections or may have other data that can be misused. There is not a default test directory that allows administrative access to PHP. Test directories are not commonly used to store sensitive data, nor is the existence of a test directory a common indicator of compromise.

---

## Q117
**Question:** (Steve's Nikto scan scenario) Why does Nikto identify directory indexing as an issue?

A. It lists files in a directory.
B. It may allow for XDRF.
C. Directory indexing can result in a denial of service attack.
D. Directory indexing is off by default, potentially indicating compromise.

**Correct Answer:** A

**Explanation:** Directory indexing may not initially seem like an issue during a penetration test, but simply knowing the name and location of files can provide an attacker with quite a bit of information about an organization, as well as a list of potentially accessible files. XDRF is not a type of attack, and indexing is not a denial of service attack vector. Directory indexing being turned on is typically either due to misconfiguration or design, or because the server was not properly configured at setup, rather than being a sign of attack.

---

## Q118
**Question:** (Steve's Nikto scan scenario) Nikto lists OSVDB-877, noting that the system may be vulnerable to XST. What would this type of attack allow an attacker to do?

A. Use cross-site targeting.
B. Steal a user's cookies.
C. Counter SQL tracing.
D. Modify a user's TRACE information.

**Correct Answer:** B

**Explanation:** Cross-site tracing (XST) leverages the HTTP TRACE or TRACK methods and could be used to steal a user’s cookies via cross-site scripting (XSS). The other options are not industry terms for web application or web server attacks or vulnerabilities.

---

## Q119
**Question:** Which one of the following memory types is considered volatile memory?

A. Flash
B. EEPROM
C. EPROM
D. RAM

**Correct Answer:** D

**Explanation:** The contents of RAM are volatile, meaning that they are only available while power is applied to the memory chips. EPROM, EEPROM, and flash memory are all nonvolatile, meaning that they retain their contents even when powered off.

---

## Q120
**Question:** Ursula believes that many individuals in her organization are storing sensitive information on their laptops in a manner that is unsafe and potentially violates the organization's security policy. What control can she use to identify the presence of these files?

A. Network DLP
B. Network IPS
C. Endpoint DLP
D. Endpoint IPS

**Correct Answer:** C

**Explanation:** Data loss prevention (DLP) systems specialize in the identification of sensitive information. In this case, Ursula would like to identify the presence of this information on endpoint devices, so she should choose an endpoint DLP control. Network-based DLP would not detect stored information unless the user transmits it over the network. Intrusion prevention systems (IPSs) are designed to detect and block attacks in progress, not necessarily the presence of sensitive information.

---

## Q121
**Question:** In what cloud computing model does the customer build a cloud computing environment in his or her own data center or build an environment in another data center that is for the customer's exclusive use?

A. Public cloud
B. Private cloud
C. Hybrid cloud
D. Shared cloud

**Correct Answer:** B

**Explanation:** In the private cloud computing model, the cloud computing environment is dedicated to a single organization and does not follow the shared tenancy model. The environment may be built by the company in its own data center or built by a vendor at a co-location site.

---

## Q122
**Question:** Which one of the following technologies is designed to prevent a web server going offline from becoming a single point of failure in a web application architecture?

A. Load balancing
B. Dual-power supplies
C. IPS
D. RAID

**Correct Answer:** A

**Explanation:** Load balancing helps to ensure that a failed server will not take a website or service offline. Dual power supplies only work to prevent failure of a power supply or power source. IPS can help to prevent attacks, and RAID can help prevent a disk failure from taking a system offline.

---

## Q123
**Question:** Alice wants to send Bob a message with the confidence that Bob will know the message was not altered while in transit. What goal of cryptography is Alice trying to achieve?

A. Confidentiality
B. Nonrepudiation
C. Authentication
D. Integrity

**Correct Answer:** D

**Explanation:** Integrity ensures that unauthorized changes are not made to data while stored or in transit.

---

## Q124
**Question:** What network topology is shown here? The diagram shows six end devices — five workstations and one server — each connected by its own individual cable run to a single central switch, with no direct connections between the end devices themselves and no closed loop.

A. A ring
B. A bus
C. A star
D. A mesh

**Correct Answer:** C

**Explanation:** A star topology uses a central connection device. Ethernet networks may look like a star, but they are actually a logical bus topology that is sometimes deployed in a physical star.

---

## Q125
**Question:** Monica is developing a software application that calculates an individual's body mass index for use in medical planning. She would like to include a control on the field where the physician enters an individual's weight to ensure that the weight falls within an expected range. What type of control should Monica use?

A. Fail open
B. Fail secure
C. Limit check
D. Buffer bounds

**Correct Answer:** C

**Explanation:** Input validation ensures that the data provided to a program as input matches the expected parameters. Limit checks are a special form of input validation that ensure that the value remains within an expected range, as is the case described in this scenario. Fail open and fail secure are options when planning for possible system failures. Buffer bounds are not a type of software control.

---
