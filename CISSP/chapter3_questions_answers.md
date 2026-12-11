# Chapter 3: Security Architecture and Engineering (Domain 3) — Questions, Answers, Explanations

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition" — Chapter 3 questions (book pages 52-77) + Appendix answers (book pages 338-347).
Note: Questions that depend on an embedded image (e.g. a diagram, chart, screenshot, or map that must be visually interpreted to answer) are skipped per instruction and listed at the end.

---

## Q1
**Question:** Matthew is the security administrator for a consulting firm and must enforce access controls that restrict users' access based upon their previous activity. For example, once a consultant accesses data belonging to Acme Cola, a consulting client, they may no longer access data belonging to any of Acme's competitors. What security model best fits Matthew's needs?

A. Clark-Wilson
B. Biba
C. Bell-LaPadula
D. Brewer-Nash

**Correct Answer:** D

**Explanation:** The Brewer-Nash model allows access controls to change dynamically based upon a user’s actions. It is often used in environments like Matthew’s to implement a “Chinese wall” between data belonging to different clients.

---

## Q2
**Question:** Referring to the figure shown here, what is the earliest stage of a fire where it is possible to use detection technology to identify it? (The figure shows a temperature/time curve with four labeled stages: Stage 1: Incipient, Stage 2: Smoke, Stage 3: Flame, Stage 4: Heat.)

A. Incipient
B. Smoke
C. Flame
D. Heat

**Correct Answer:** A

**Explanation:** Fires may be detected as early as the incipient stage. During this stage, air ionization takes place, and specialized incipient fire detection systems can identify these changes to provide early warning of a fire.

---

## Q3
**Question:** Ralph is designing a physical security infrastructure for a new computing facility that will remain largely unstaffed. He plans to implement motion detectors in the facility but would also like to include a secondary verification control for physical presence. Which one of the following would best meet his needs?

A. CCTV
B. IPS
C. Turnstiles
D. Faraday cages

**Correct Answer:** A

**Explanation:** Closed-circuit television (CCTV) systems act as a secondary verification mechanism for physical presence because they allow security officials to view the interior of the facility when a motion alarm sounds to determine the current occupants and their activities.

---

## Q4
**Question:** Harry would like to retrieve a lost encryption key from a database that uses m of n control, with m = 4 and n = 8. What is the minimum number of escrow agents required to retrieve the key?

A. 2
B. 4
C. 8
D. 12

**Correct Answer:** B

**Explanation:** In an m of n control system, at least m of n possible escrow agents must collaborate to retrieve an encryption key from the escrow database.

---

## Q5
**Question:** Fran's company is considering purchasing a web-based email service from a vendor and eliminating its own email server environment as a cost-saving measure. What type of cloud computing environment is Fran's company considering?

A. SaaS
B. IaaS
C. CaaS
D. PaaS

**Correct Answer:** A

**Explanation:** This is an example of a vendor offering a fully functional application as a web-based service. Therefore, it fits under the definition of software as a service (SaaS). In infrastructure as a service (IaaS), compute as a service (CaaS), and platform as a service (PaaS) approaches, the customer provides their own software. In this example, the vendor is providing the email software, so none of those choices is appropriate.

---

## Q6
**Question:** Bob is a security administrator with the federal government and wishes to choose a digital signature approach that is an approved part of the federal Digital Signature Standard under FIPS 186-4. Which one of the following encryption algorithms is not an acceptable choice for use in digital signatures?

A. DSA
B. HAVAL
C. RSA
D. ECDSA

**Correct Answer:** B

**Explanation:** The Digital Signature Standard approves three encryption algorithms for use in digital signatures: the Digital Signature Algorithm (DSA); the Rivest, Shamir, Adleman (RSA) algorithm; and the Elliptic Curve DSA (ECDSA) algorithm. HAVAL is a hash function, not an encryption algorithm. While hash functions are used as part of the digital signature process, they do not provide encryption.

---

## Q7
**Question:** Harry would like to access a document owned by Sally and stored on a file server. Applying the subject/object model to this scenario, who or what is the subject of the resource request?

A. Harry
B. Sally
C. Server
D. Document

**Correct Answer:** A

**Explanation:** In the subject/object model of access control, the user or process making the request for a resource is the subject of that request. In this example, Harry is requesting resource access and is, therefore, the subject.

---

## Q8
**Question:** Michael is responsible for forensic investigations and is investigating a medium-severity security incident that involved the defacement of a corporate website. The web server in question ran on a virtualization platform, and the marketing team would like to get the website up and running as quickly as possible. What would be the most reasonable next step for Michael to take?

A. Keep the website offline until the investigation is complete.
B. Take the virtualization platform offline as evidence.
C. Take a snapshot of the compromised system and use that for the investigation.
D. Ignore the incident and focus on quickly restoring the website.

**Correct Answer:** C

**Explanation:** Michael should conduct his investigation, but there is a pressing business need to bring the website back online. The most reasonable course of action would be to take a snapshot of the compromised system and use the snapshot for the investigation, restoring the website to operation as quickly as possible while using the results of the investigation to improve the security of the site.

---

## Q9
**Question:** Helen is a software engineer and is developing code that she would like to restrict to running within an isolated sandbox for security purposes. What software development technique is Helen using?

A. Bounds
B. Input validation
C. Confinement
D. TCB

**Correct Answer:** C

**Explanation:** The use of a sandbox is an example of confinement, where the system restricts the access of a particular process to limit its ability to affect other processes running on the same system.

---

## Q10
**Question:** What concept describes the degree of confidence that an organization has that its controls satisfy security requirements?

A. Trust
B. Credentialing
C. Verification
D. Assurance

**Correct Answer:** D

**Explanation:** Assurance is the degree of confidence that an organization has that its security controls are correctly implemented. It must be continually monitored and reverified.

---

## Q11
**Question:** What type of security vulnerability are developers most likely to introduce into code when they seek to facilitate their own access, for testing purposes, to software they developed?

A. Maintenance hook
B. Cross-site scripting
C. SQL injection
D. Buffer overflow

**Correct Answer:** A

**Explanation:** Maintenance hooks, otherwise known as backdoors, provide developers with easy access to a system, bypassing normal security controls. If not removed prior to finalizing code, they pose a significant security vulnerability if an attacker discovers the maintenance hook.

---

## Q12
**Question:** In the figure shown here, Sally is blocked from reading the file due to the Biba integrity model. Sally has a Secret security clearance, and the file has a Confidential classification. What principle of the Biba model is being enforced? (The figure shows Sally issuing a read request to a Data File, with the request blocked.)

A. Simple Security Property
B. Simple Integrity Property
C. *-Security Property
D. *-Integrity Property

**Correct Answer:** B

**Explanation:** The Simple Integrity Property states that an individual may not read a file classified at a lower security level than the individual’s security clearance.

---

## Q13
**Question:** Tom is responsible for maintaining the security of systems used to control industrial processes located within a power plant. What term is used to describe these systems?

A. POWER
B. SCADA
C. HAVAL
D. COBOL

**Correct Answer:** B

**Explanation:** Supervisory control and data acquisition (SCADA) systems are used to control and gather data from industrial processes. They are commonly found in power plants and other industrial environments.

---

## Q14
**Question:** Sonia recently removed an encrypted hard drive from a laptop and moved it to a new device because of a hardware failure. She is having difficulty accessing encrypted content on the drive despite the fact that she knows the user's password. What hardware security feature is likely causing this problem?

A. TCB
B. TPM
C. NIACAP
D. RSA

**Correct Answer:** B

**Explanation:** The Trusted Platform Module (TPM) is a hardware security technique that stores an encryption key on a chip on the motherboard and prevents someone from accessing an encrypted drive by installing it in another computer.

---

## Q15
**Question:** Chris wants to verify that a software package that he downloaded matches the original version. What hashing tool should he use if he believes that technically sophisticated attackers may have replaced the software package with a version containing a backdoor?

A. MD5
B. 3DES
C. SHA1
D. SHA 256

**Correct Answer:** D

**Explanation:** Intentional collisions have been created with MD5, and a real-world collision attack against SHA 1 was announced in early 2017. 3DES is not a hashing tool, leaving SHA 256 (sometimes called SHA 2) as the only real choice that Chris has in this list.

---

**Scenario for Q16–19:** Alice and Bob would like to use an asymmetric cryptosystem to communicate with each other. They are located in different parts of the country but have exchanged encryption keys by using digital certificates signed by a mutually trusted certificate authority.

---

## Q16
**Question:** (Alice and Bob scenario) If Alice wishes to send Bob an encrypted message, what key does she use to encrypt the message?

A. Alice's public key
B. Alice's private key
C. Bob's public key
D. Bob's private key

**Correct Answer:** C

**Explanation:** In an asymmetric cryptosystem, the sender of a message always encrypts the message using the recipient’s public key.

---

## Q17
**Question:** (Alice and Bob scenario) When Bob receives the encrypted message from Alice, what key does he use to decrypt the message?

A. Alice's public key
B. Alice's private key
C. Bob's public key
D. Bob's private key

**Correct Answer:** D

**Explanation:** When Bob receives the message, he uses his own private key to decrypt it. Since he is the only one with his private key, he is the only one who should be able to decrypt it, thus preserving confidentiality.

---

## Q18
**Question:** (Alice and Bob scenario) Which one of the following keys would Bob not possess in this scenario?

A. Alice's public key
B. Alice's private key
C. Bob's public key
D. Bob's private key

**Correct Answer:** B

**Explanation:** Each user retains their private key as secret information. In this scenario, Bob would only have access to his own private key and would not have access to the private key of Alice or any other user.

---

## Q19
**Question:** (Alice and Bob scenario) Alice would also like to digitally sign the message that she sends to Bob. What key should she use to create the digital signature?

A. Alice's public key
B. Alice's private key
C. Bob's public key
D. Bob's private key

**Correct Answer:** B

**Explanation:** Alice creates the digital signature using her own private key. Then Bob, or any other user, can verify the digital signature using Alice’s public key.

---

## Q20
**Question:** What name is given to the random value added to a password in an attempt to defeat rainbow table attacks?

A. Hash
B. Salt
C. Extender
D. Rebar

**Correct Answer:** B

**Explanation:** The salt is a random value added to a password before it is hashed by the operating system. The salt is then stored in a password file with the hashed password. This increases the complexity of cryptanalytic attacks by negating the usefulness of attacks that use precomputed hash values, such as rainbow tables.

---

## Q21
**Question:** Which one of the following is not an attribute of a hashing algorithm?

A. They require a cryptographic key.
B. They are irreversible.
C. It is very difficult to find two messages with the same hash value.
D. They take variable-length input.

**Correct Answer:** A

**Explanation:** Hash functions do not include any element of secrecy and, therefore, do not require a cryptographic key.

---

## Q22
**Question:** What type of fire suppression system fills with water when the initial stages of a fire are detected and then requires a sprinkler head heat activation before dispensing water?

A. Wet pipe
B. Dry pipe
C. Deluge
D. Preaction

**Correct Answer:** D

**Explanation:** A preaction fire suppression system activates in two steps. The pipes fill with water once the early signs of a fire are detected. The system does not dispense water until heat sensors on the sprinkler heads trigger the second phase.

---

## Q23
**Question:** Susan would like to configure IPsec in a manner that provides confidentiality for the content of packets. What component of IPsec provides this capability?

A. AH
B. ESP
C. IKE
D. ISAKMP

**Correct Answer:** B

**Explanation:** The Encapsulating Security Payload (ESP) protocol provides confidentiality and integrity for packet contents. It encrypts packet payloads and provides limited authentication and protection against replay attacks.

---

## Q24
**Question:** Which one of the following cryptographic goals protects against the risks posed when a device is lost or stolen?

A. Nonrepudiation
B. Authentication
C. Integrity
D. Confidentiality

**Correct Answer:** D

**Explanation:** The greatest risk when a device is lost or stolen is that sensitive data contained on the device will fall into the wrong hands. Confidentiality protects against this risk.

---

## Q25
**Question:** What logical operation is described by the truth table shown here? (Input 1, Input 2 → Output: 0,0→0; 0,1→1; 1,0→1; 1,1→0)

A. OR
B. AND
C. XOR
D. NOR

**Correct Answer:** C

**Explanation:** The exclusive or (XOR) operation is true when one and only one of the input values is true.

---

## Q26
**Question:** How many bits of keying material does the Data Encryption Standard use for encrypting information?

A. 56 bits
B. 64 bits
C. 128 bits
D. 256 bits

**Correct Answer:** A

**Explanation:** DES uses a 64-bit encryption key, but only 56 of those bits are actually used as keying material in the encryption operation. The remaining 8 bits are used to detect tampering or corruption of the key.

---

## Q28
**Question:** Florian and Tobias would like to begin communicating using a symmetric cryptosystem, but they have no prearranged secret and are not able to meet in person to exchange keys. What algorithm can they use to securely exchange the secret key?

A. IDEA
B. Diffie-Hellman
C. RSA
D. MD5

**Correct Answer:** B

**Explanation:** The Diffie-Hellman algorithm allows for the secure exchange of symmetric encryption keys over a public network.

---

## Q29
**Question:** Under the Common Criteria, what element describes the security requirements for a product?

A. TCSEC
B. ITSEC
C. PP
D. ST

**Correct Answer:** C

**Explanation:** Protection Profiles (PPs) specify the security requirements and protections that must be in place for a product to be accepted under the Common Criteria.

---

## Q30
**Question:** Which one of the following is not one of the basic requirements for a cryptographic hash function?

A. The function must work on fixed-length input.
B. The function must be relatively easy to compute for any input.
C. The function must be one way.
D. The function must be collision free.

**Correct Answer:** A

**Explanation:** Hash functions must be able to work on any variable-length input and produce a fixed-length output from that input, regardless of the length of the input.

---

## Q31
**Question:** How many possible keys exist for a cipher that uses a key containing 5 bits?

A. 10
B. 16
C. 32
D. 64

**Correct Answer:** C

**Explanation:** Binary keyspaces contain a number of keys equal to two raised to the power of the number of bits. Two to the fifth power is 32, so a 5-bit keyspace contains 32 possible keys.

---

## Q32
**Question:** What cryptographic principle stands behind the idea that cryptographic algorithms should be open to public inspection?

A. Security through obscurity
B. Kerckhoff's principle
C. Defense in depth
D. Heisenburg principle

**Correct Answer:** B

**Explanation:** Kerckhoff’s principle says that a cryptographic system should be secure even if everything about the system, except the key, is public knowledge.

---

## Q34
**Question:** Which one of the following does not describe a standard physical security requirement for wiring closets?

A. Place only in areas monitored by security guards.
B. Do not store flammable items in the closet.
C. Use sensors on doors to log entries.
D. Perform regular inspections of the closet.

**Correct Answer:** A

**Explanation:** While it would be ideal to have wiring closets in a location where they are monitored by security staff, this is not feasible in most environments. Wiring closets must be distributed geographically in multiple locations across each building used by an organization.

---

## Q35
**Question:** In the figure shown here, Sally is blocked from writing to the data file by the Biba integrity model. Sally has a Secret security clearance, and the file is classified Top Secret. What principle is preventing her from writing to the file? (The figure shows Sally issuing a write request to a Data File, with the request blocked.)

A. Simple Security Property
B. Simple Integrity Property
C. *-Security Property
D. *-Integrity Property

**Correct Answer:** D

**Explanation:** The *-Integrity Property states that a subject cannot modify an object at a higher integrity level than that possessed by the subject.

---

## Q36
**Question:** Match each of these following numbered architecture security concepts with the appropriate lettered description:

Architectural security concepts:
1. Time of check
2. Covert channel
3. Time of use
4. Maintenance hooks
5. Parameter checking
6. Race condition

Descriptions:
A. A method used to pass information over a path not normally used for communication
B. The exploitation of the difference between time of check and time of use
C. The time at which the subject checks whether an object is available
D. The time at which a subject can access an object
E. An access method known only to the developer of the system
F. A method that can help prevent buffer overflow attacks

**Correct Answer:** 1=C, 2=A, 3=D, 4=E, 5=F, 6=B

**Explanation:** The architecture security concepts match with the descriptions as follows: 1.   Time of check: C. The time at which the subject checks whether an object is available. 2.   Covert channel: A. A method used to pass information over a path not normally used for communication. 3.   Time of use: D. The time at which a subject can access an object. 4.   Maintenance hooks: E. An access method known only to the developer of the system. 5.   Parameter checking: F. A method that can help prevent buffer overflow attacks. 6.   Race condition: B. The exploitation of difference between time of check and time of use.

---

## Q37
**Question:** What is the minimum number of independent parties necessary to implement the Fair Cryptosystems approach to key escrow?

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** B

**Explanation:** In the Fair Cryptosystem approach to key escrow, the secret keys used in communications are divided into two or more pieces, each of which is given to an independent third party.

---

## Q38
**Question:** In what state does a processor's scheduler place a process when it is prepared to execute but the CPU is not currently available?

A. Ready
B. Running
C. Waiting
D. Stopped

**Correct Answer:** A

**Explanation:** The Ready state is used when a process is prepared to execute but the CPU is not available. The Running state is used when a process is executing on the CPU. The Waiting state is used when a process is blocked waiting for an external event. The Stopped state is used when a process terminates.

---

## Q39
**Question:** Alan is reviewing a system that has been assigned the EAL1 evaluation assurance level under the Common Criteria. What is the degree of assurance that he may have about the system?

A. It has been functionally tested.
B. It has been structurally tested.
C. It has been formally verified, designed, and tested.
D. It has been methodically designed, tested, and reviewed.

**Correct Answer:** A

**Explanation:** EAL1 assurance applies when the system in question has been functionally tested. It is the lowest level of assurance under the Common Criteria.

---

## Q40
**Question:** Which one of the following components is used to assign classifications to objects in a mandatory access control system?

A. Security label
B. Security token
C. Security descriptor
D. Security capability

**Correct Answer:** A

**Explanation:** Administrators and processes may attach security labels to objects that provide information on an object’s attributes. Labels are commonly used to apply classifications in a mandatory access control system.

---

## Q41
**Question:** What type of software program exposes the code to anyone who wishes to inspect it?

A. Closed source
B. Open source
C. Fixed source
D. Unrestricted source

**Correct Answer:** B

**Explanation:** Open-source software exposes the source code to public inspection and modification. The open-source community includes major software packages such as the Linux operating system.

---

## Q42
**Question:** Adam recently configured permissions on an NTFS filesystem to describe the access that different users may have to a file by listing each user individually. What did Adam create?

A. An access control list
B. An access control entry
C. Role-based access control
D. Mandatory access control

**Correct Answer:** A

**Explanation:** Adam created a list of individual users that may access the file. This is an access control list, which consists of multiple access control entries. It includes the names of users, so it is not role-based, and Adam was able to modify the list, so it is not mandatory access control.

---

## Q43
**Question:** Betty is concerned about the use of buffer overflow attacks against a custom application developed for use in her organization. What security control would provide the strongest defense against these attacks?

A. Firewall
B. Intrusion detection system
C. Parameter checking
D. Vulnerability scanning

**Correct Answer:** C

**Explanation:** Parameter checking, or input validation, is used to ensure that input provided by users to an application matches the expected parameters for the application. Developers may use parameter checking to ensure that input does not exceed the expected length, preventing a buffer overflow attack.

---

## Q44
**Question:** Which one of the following terms is not used to describe a privileged mode of system operation?

A. User mode
B. Kernel mode
C. Supervisory mode
D. System mode

**Correct Answer:** A

**Explanation:** Kernel mode, supervisory mode, and system mode are all terms used to describe privileged modes of system operation. User mode is an unprivileged mode.

---

## Q45
**Question:** James is working with a Department of Defense system that is authorized to simultaneously handle information classified at the Secret and Top Secret levels. What type of system is he using?

A. Single state
B. Unclassified
C. Compartmented
D. Multistate

**Correct Answer:** D

**Explanation:** Multistate systems are certified to handle data from different security classifications simultaneously by implementing protection mechanisms that segregate data appropriately.

---

## Q46
**Question:** Kyle is being granted access to a military computer system that uses System High mode. What is not true about Kyle's security clearance requirements?

A. Kyle must have a clearance for the highest level of classification processed by the system, regardless of his access.
B. Kyle must have access approval for all information processed by the system.
C. Kyle must have a valid need to know for all information processed by the system.
D. Kyle must have a valid security clearance.

**Correct Answer:** C

**Explanation:** For systems running in System High mode, the user must have a valid security clearance for all information processed by the system, access approval for all information processed by the system, and a valid need to know for some, but not necessarily all, information processed by the system.

---

## Q47
**Question:** Gary intercepts a communication between two individuals and suspects that they are exchanging secret messages. The content of the communication appears to be an ordinary photograph (a beach and cruise-ship scene). What type of technique may the individuals use to hide messages inside this image?

A. Visual cryptography
B. Steganography
C. Cryptographic hashing
D. Transport layer security

**Correct Answer:** B

**Explanation:** Steganography is the art of using cryptographic techniques to embed secret messages within other content. Some steganographic algorithms work by making alterations to the least significant bits of the many bits that make up image files.

---

## Q48
**Question:** Which one of the following terms accurately describes the Caesar cipher?

A. Transposition cipher
B. Block cipher
C. Shift cipher
D. Strong cipher

**Correct Answer:** C

**Explanation:** The Caesar cipher is a shift cipher that works on a stream of text and is also a substitution cipher. It is not a block cipher or a transposition cipher. It is extremely weak as a cryptographic algorithm.

---

## Q49
**Question:** In the ring protection model shown here, what ring contains the operating system's kernel? (The figure shows four concentric rings labeled, from outer to inner, Ring 3, Ring 2, Ring 1, Ring 0.)

A. Ring 0
B. Ring 1
C. Ring 2
D. Ring 3

**Correct Answer:** A

**Explanation:** The kernel lies within the central ring, Ring 0. Conceptually, Ring 1 contains other operating system components. Ring 2 is used for drivers and protocols. User-level programs and applications run at Ring 3. Rings 0 through 2 run in privileged mode while Ring 3 runs in user mode. It is important to note that many modern operating systems do not fully implement this model.

---

## Q50
**Question:** In an infrastructure as a service (IaaS) environment where a vendor supplies a customer with access to storage services, who is normally responsible for removing sensitive data from drives that are taken out of service?

A. Customer's security team
B. Customer's storage team
C. Customer's vendor management team
D. Vendor

**Correct Answer:** D

**Explanation:** In an infrastructure as a service environment, security duties follow a shared responsibility model. Since the vendor is responsible for managing the storage hardware, the vendor would retain responsibility for destroying or wiping drives as they are taken out of service. However, it is still the customer’s responsibility to validate that the vendor’s sanitization procedures meet their requirements prior to utilizing the vendor’s storage services.

---

## Q51
**Question:** Which one of the following is an example of a code, not a cipher?

A. Data Encryption Standard
B. "One if by land; two if by sea"
C. Shifting letters by three
D. Word scramble

**Correct Answer:** B

**Explanation:** The major difference between a code and a cipher is that ciphers alter messages at the character or bit level, not at the word level. DES, shift ciphers, and word scrambles all work at the character or bit level and are ciphers. “One if by land; two if by sea” is a message with hidden meaning in the words and is an example of a code.

---

## Q52
**Question:** Which one of the following systems assurance processes provides an independent third-party evaluation of a system's controls that may be trusted by many different organizations?

A. Certification
B. Definition
C. Verification
D. Accreditation

**Correct Answer:** C

**Explanation:** The verification process is similar to the certification process in that it validates security controls. Verification may go a step further by involving a third-party testing service and compiling results that may be trusted by many different organizations. Accreditation is the act of management formally accepting an evaluating system, not evaluating the system itself.

---

## Q53
**Question:** Process __________ ensures that any behavior will affect only the memory and resources associated with a process.

A. Restriction
B. Isolation
C. Limitation
D. Parameters

**Correct Answer:** B

**Explanation:** When a process is confined within certain access bounds, that process runs in isolation. Isolation protects the operating environment, the operating system kernel, and other processes running on the system.

---

## Q54
**Question:** Harold is assessing the susceptibility of his environment to hardware failures and would like to identify the expected lifetime of a piece of hardware. What measure should he use for this?

A. MTTR
B. MTTF
C. RTO
D. MTO

**Correct Answer:** B

**Explanation:** The mean time to failure (MTTF) provides the average amount of time before a device of that particular specification fails.

---

## Q55
**Question:** What type of fire extinguisher is useful only against common combustibles?

A. Class A
B. Class B
C. Class C
D. Class D

**Correct Answer:** A

**Explanation:** Class A fire extinguishers are useful only against common combustible materials. They use water or soda acid as their suppressant. Class B extinguishers are for liquid fires. Class C extinguishers are for electrical fires, and Class D fire extinguishers are for combustible metals.

---

## Q56
**Question:** Gary is concerned about applying consistent security settings to the many mobile devices used throughout his organization. What technology would best assist with this challenge?

A. MDM
B. IPS
C. IDS
D. SIEM

**Correct Answer:** A

**Explanation:** Mobile Device Management (MDM) products provide a consistent, centralized interface for applying security configuration settings to mobile devices.

---

## Q57
**Question:** Alice sent a message to Bob. Bob would like to demonstrate to Charlie that the message he received definitely came from Alice. What goal of cryptography is Bob attempting to achieve?

A. Authentication
B. Confidentiality
C. Nonrepudiation
D. Integrity

**Correct Answer:** C

**Explanation:** Nonrepudiation occurs when the recipient of a message is able to demonstrate to a third party that the message came from the purported sender.

---

## Q58
**Question:** Rhonda is considering the use of new identification cards for physical access control in her organization. She comes across a military system that uses a United States Government Geneva Conventions Identification Card bearing the holder's photograph, name, affiliation, pay grade and rank, a printed barcode, and a gold embedded contact chip pad on the face of the card. What type of card is this?

A. Smart card
B. Proximity card
C. Magnetic stripe card
D. Phase three card

**Correct Answer:** A

**Explanation:** The card shown in the image has a smart chip underneath the American flag. Therefore, it is an example of a smart card. This is the most secure type of identification card technology.

---

## Q59
**Question:** Gordon is concerned about the possibility that hackers may be able to use the Van Eck radiation phenomenon to remotely read the contents of computer monitors in his facility. What technology would protect against this type of attack?

A. TCSEC
B. SCSI
C. GHOST
D. TEMPEST

**Correct Answer:** D

**Explanation:** The TEMPEST program creates technology that is not susceptible to Van Eck phreaking attacks because it reduces or suppresses natural electromagnetic emanations.

---

## Q60
**Question:** In the diagram shown here of security boundaries within a computer system, what component's name has been replaced with XXX? The diagram shows an outer region labelled User Space containing three boxes each labelled Process. Below that is a region labelled Kernel, and inside the Kernel sits a box labelled XXX, which in turn encloses a smaller box labelled Reference Monitor.

A. Kernel
B. TCB
C. Security perimeter
D. User execution

**Correct Answer:** B

**Explanation:** The Trusted Computing Base (TCB) is a small subset of the system contained within the kernel that carries out critical system activities.

---

## Q61
**Question:** Sherry conducted an inventory of the cryptographic technologies in use within her organization and found the following algorithms and protocols in use. Which one of these technologies should she replace because it is no longer considered secure?

A. MD5
B. 3DES
C. PGP
D. WPA2

**Correct Answer:** A

**Explanation:** The MD5 hash algorithm has known collisions and, as of 2005, is no longer considered secure for use in modern environments.

---

## Q62
**Question:** What action can you take to prevent accidental data disclosure due to wear leveling on an SSD device before reusing the drive?

A. Reformatting
B. Disk encryption
C. Degaussing
D. Physical destruction

**Correct Answer:** B

**Explanation:** Encrypting data on SSD drives does protect against wear leveling. Disk formatting does not effectively remove data from any device. Degaussing is only effective for magnetic media. Physically destroying the drive would not permit reuse.

---

## Q63
**Question:** Tom is a cryptanalyst and is working on breaking a cryptographic algorithm's secret key. He has a copy of an intercepted message that is encrypted, and he also has a copy of the decrypted version of that message. He wants to use both the encrypted message and its decrypted plaintext to retrieve the secret key for use in decrypting other messages. What type of attack is Tom engaging in?

A. Chosen ciphertext
B. Chosen plaintext
C. Known plaintext
D. Brute force

**Correct Answer:** C

**Explanation:** In a known plaintext attack, the attacker has a copy of the encrypted message along with the plaintext message used to generate that ciphertext.

---

## Q64
**Question:** A hacker recently violated the integrity of data in James's company by modifying a file using a precise timing attack. The attacker waited until James verified the integrity of a file's contents using a hash value and then modified the file between the time that James verified the integrity and read the contents of the file. What type of attack took place?

A. Social engineering
B. TOCTOU
C. Data diddling
D. Parameter checking

**Correct Answer:** B

**Explanation:** In a time of check to time of use (TOCTOU) attack, the attacker exploits the difference in time between when a security control is verified and the data protected by the control is actually used.

---

## Q65
**Question:** What standard governs the creation and validation of digital certificates for use in a public key infrastructure?

A. X.509
B. TLS
C. SSL
D. 802.1x

**Correct Answer:** A

**Explanation:** The X.509 standard, developed by the International Telecommunications Union, contains the specification for digital certificates.

---

## Q66
**Question:** What is the minimum fence height that makes a fence difficult to climb easily, deterring most intruders?

A. 3 feet
B. 4 feet
C. 5 feet
D. 6 feet

**Correct Answer:** D

**Explanation:** Fences designed to deter more than the casual intruder should be at least 6 feet high. If a physical security system is designed to deter even determined intruders, it should be at least 8 feet high and topped with three strands of barbed wire.

---

## Q67
**Question:** Johnson Widgets strictly limits access to total sales volume information, classifying it as a competitive secret. However, shipping clerks have unrestricted access to order records to facilitate transaction completion. A shipping clerk recently pulled all of the individual sales records for a quarter and totaled them up to determine the total sales volume. What type of attack occurred?

A. Social engineering
B. Inference
C. Aggregation
D. Data diddling

**Correct Answer:** C

**Explanation:** In an aggregation attack, individual(s) use their access to specific pieces of information to piece together a larger picture that they are not authorized to access.

---

## Q68
**Question:** What physical security control broadcasts false emanations constantly to mask the presence of true electromagnetic emanations from computing equipment?

A. Faraday cage
B. Copper-infused windows
C. Shielded cabling
D. White noise

**Correct Answer:** D

**Explanation:** While all of the controls mentioned protect against unwanted electromagnetic emanations, only white noise is an active control. White noise generates false emanations that effectively “jam” the true emanations from electronic equipment.

---

## Q69
**Question:** In a software as a service cloud computing environment, who is normally responsible for ensuring that appropriate firewall controls are in place to protect the application?

A. Customer's security team
B. Vendor
C. Customer's networking team
D. Customer's infrastructure management team

**Correct Answer:** B

**Explanation:** In a software as a service environment, the customer has no access to any underlying infrastructure, so firewall management is a vendor responsibility under the cloud computing shared responsibility model.

---

## Q70
**Question:** Alice has read permissions on an object, and she would like Bob to have those same rights. Which one of the rules in the Take-Grant protection model would allow her to complete this operation?

A. Create rule
B. Remove rule
C. Grant rule
D. Take rule

**Correct Answer:** C

**Explanation:** The grant rule allows a subject to grant rights that it possesses on an object to another subject.

---

## Q71
**Question:** As part of his incident response process, Charles securely wipes the drive of a compromised machine and reinstalls the operating system (OS) from original media. Once he is done, he patches the machine fully and applies his organization's security templates before reconnecting the system to the network. Almost immediately after the system is returned to service, he discovers that it has reconnected to the same botnet it was part of before. Where should Charles look for the malware that is causing this behavior?

A. The operating system partition
B. The system BIOS or firmware
C. The system memory
D. The installation media

**Correct Answer:** D

**Explanation:** The system Charles is remediating may have a firmware or BIOS infection, with malware resident on the system board. While uncommon, this type of malware can be difficult to find and remove. Since he used original media, it is unlikely that the malware came from the software vendor. Charles wiped the system partition, and the system would have been rebooted before being rebuilt, thus clearing system memory.

---

## Q72
**Question:** Which one of the following computing models allows the execution of multiple concurrent tasks within a single process?

A. Multitasking
B. Multiprocessing
C. Multiprogramming
D. Multithreading

**Correct Answer:** D

**Explanation:** Multithreading permits multiple tasks to execute concurrently within a single process. These tasks are known as threads and may be alternated between without switching processes.

---

## Q73
**Question:** Alan intercepts an encrypted message and wants to determine what type of algorithm was used to create the message. He first performs a frequency analysis and notes that the frequency of letters in the message closely matches the distribution of letters in the English language. What type of cipher was most likely used to create this message?

A. Substitution cipher
B. AES
C. Transposition cipher
D. 3DES

**Correct Answer:** C

**Explanation:** This message was most likely encrypted with a transposition cipher. The use of a substitution cipher, a category that includes AES and 3DES, would change the frequency distribution so that it did not mirror that of the English language.

---

## Q74
**Question:** The Double DES (2DES) encryption algorithm was never used as a viable alternative to the original DES algorithm. What attack is 2DES vulnerable to that does not exist for the DES or 3DES approach?

A. Chosen ciphertext
B. Brute force
C. Man in the middle
D. Meet in the middle

**Correct Answer:** D

**Explanation:** The meet-in-the-middle attack uses a known plaintext message and uses both encryption of the plaintext and decryption of the ciphertext simultaneously in a brute-force manner to identify the encryption key in approximately double the time of a brute-force attack against the basic DES algorithm.

---

## Q75
**Question:** Grace would like to implement application control technology in her organization. Users often need to install new applications for research and testing purposes, and she does not want to interfere with that process. At the same time, she would like to block the use of known malicious software. What type of application control would be appropriate in this situation?

A. Blacklisting
B. Graylisting
C. Whitelisting
D. Bluelisting

**Correct Answer:** A

**Explanation:** The blacklisting approach to application control allows users to install any software they wish except for packages specifically identified by the administrator as prohibited. This would be an appropriate approach in a scenario where users should be able to install any nonmalicious software they wish to use.

---

## Q76
**Question:** Warren is designing a physical intrusion detection system for his data center and wants to include technology that issues an alert if the communications lines for the alarm system are unexpectedly cut. What technology would meet this requirement?

A. Heartbeat sensor
B. Emanation security
C. Motion detector
D. Faraday cage

**Correct Answer:** A

**Explanation:** Heartbeat sensors send periodic status messages from the alarm system to the monitoring center. The monitoring center triggers an alarm if it does not receive a status message for a prolonged period of time, indicating that communications were disrupted.

---

## Q77
**Question:** John and Gary are negotiating a business transaction, and John must demonstrate to Gary that he has access to a system. He engages in an electronic version of the "magic door" scenario shown here, in which a person stands outside a ring-shaped cave with a single locked door deep inside it, and proves they can open that door by entering along one branch of the ring (path 1) and emerging from the other branch (path 2), without ever revealing the key or the secret itself. What technique is John using?

A. Split-knowledge proof
B. Zero-knowledge proof
C. Logical proof
D. Mathematical proof

**Correct Answer:** B

**Explanation:** In a zero-knowledge proof, one individual demonstrates to another that they can achieve a result that requires sensitive information without actually disclosing the sensitive information.

---

## Q78
**Question:** Raj is selecting an encryption algorithm for use in his organization and would like to be able to vary the strength of the encryption with the sensitivity of the information. Which one of the following algorithms allows the use of different key strengths?

A. Blowfish
B. DES
C. Skipjack
D. IDEA

**Correct Answer:** A

**Explanation:** Blowfish allows the user to select any key length between 32 and 448 bits.

---

## Q79
**Question:** Referring to the fire triangle shown here — a triangle whose three vertices are labelled Heat, Oxygen, and Fuel, with Chemical Reaction at its centre — which one of the following suppression materials attacks a fire by removing the fuel source?

A. Water
B. Soda acid
C. Carbon dioxide
D. Halon

**Correct Answer:** B

**Explanation:** Soda acid and other dry powder extinguishers work to remove the fuel supply. Water suppresses temperature, while halon and carbon dioxide remove the oxygen supply from a fire.

---

## Q80
**Question:** Howard is choosing a cryptographic algorithm for his organization, and he would like to choose an algorithm that supports the creation of digital signatures. Which one of the following algorithms would meet his requirement?

A. RSA
B. DES
C. AES
D. Blowfish

**Correct Answer:** A

**Explanation:** Digital signatures are possible only when using an asymmetric encryption algorithm. Of the algorithms listed, only RSA is asymmetric and supports digital signature capabilities.

---

## Q81
**Question:** Laura is responsible for securing her company's web-based applications and wishes to conduct an educational program for developers on common web application security vulnerabilities. Where can she turn for a concise listing of the most common web application issues?

A. CVE
B. NSA
C. OWASP
D. CSA

**Correct Answer:** C

**Explanation:** The Open Web Application Security Project (OWASP) produces an annual list of the top ten web application security issues that developers and security professionals around the world rely upon for education and training purposes. The OWASP vulnerabilities form the basis for many web application security testing products.

---

## Q82
**Question:** The Bell-LaPadula and Biba models implement state machines in a fashion that uses what specific state machine model?

A. Information flow
B. Noninterference
C. Cascading
D. Feedback

**Correct Answer:** A

**Explanation:** The information flow model applies state machines to the flow of information. The Bell-LaPadula model applies the information flow model to confidentiality while the Biba model applies it to integrity.

---

## Q83
**Question:** The ________ of a process consist(s) of the limits set on the memory addresses and resources that the process may access.

A. Perimeter
B. Confinement limits
C. Metes
D. Bounds

**Correct Answer:** D

**Explanation:** Each process that runs on a system is assigned certain physical or logical bounds for resource access, such as memory.

---

## Q84
**Question:** What type of motion detector senses changes in the electromagnetic fields in monitored areas?

A. Infrared
B. Wave pattern
C. Capacitance
D. Photoelectric

**Correct Answer:** C

**Explanation:** Capacitance motion detectors monitor the electromagnetic field in a monitored area, sensing disturbances that correspond to motion.

---

## Q85
**Question:** Which one of the following fire suppression systems uses a suppressant that is no longer manufactured due to environmental concerns?

A. FM-200
B. Argon
C. Inergen
D. Halon

**Correct Answer:** D

**Explanation:** Halon fire suppression systems use a chlorofluorocarbon (CFC) suppressant material that was banned in the Montreal Protocol because it depletes the ozone layer.

---

## Q86
**Question:** Which one of the following statements is correct about the Biba model of access control?

A. It addresses confidentiality and integrity.
B. It addresses integrity and availability.
C. It prevents covert channel attacks.
D. It focuses on protecting objects from integrity threats.

**Correct Answer:** D

**Explanation:** The Biba model focuses only on protecting integrity and does not provide protection against confidentiality or availability threats. It also does not provide protection against covert channel attacks. The Biba model focuses on external threats and assumes that internal threats are addressed programmatically.

---

## Q87
**Question:** In Transport Layer Security, what type of key is used to encrypt the actual content of communications between a web server and a client?

A. Ephemeral session key
B. Client's public key
C. Server's public key
D. Server's private key

**Correct Answer:** A

**Explanation:** In TLS, both the server and the client first communicate using an ephemeral symmetric session key. They exchange this key using asymmetric cryptography, but all encrypted content is protected using symmetric cryptography.

---

## Q88
**Question:** Beth would like to include technology in a secure area of her data center to protect against unwanted electromagnetic emanations. What technology would assist her with this goal?

A. Heartbeat sensor
B. Faraday cage
C. Piggybacking
D. WPA2

**Correct Answer:** B

**Explanation:** A Faraday cage is a metal skin that prevents electromagnetic emanations from exiting. It is a rarely used technology because it is unwieldy and expensive, but it is quite effective at blocking unwanted radiation.

---

## Q89
**Question:** In a virtualized computing environment, what component is responsible for enforcing separation between guest machines?

A. Guest operating system
B. Hypervisor
C. Kernel
D. Protection manager

**Correct Answer:** B

**Explanation:** The hypervisor is responsible for coordinating access to physical hardware and enforcing isolation between different virtual machines running on the same physical platform.

---

## Q90
**Question:** Rick is an application developer who works primarily in Python. He recently decided to evaluate a new service where he provides his Python code to a vendor who then executes it on their server environment. What type of cloud computing environment is this service?

A. SaaS
B. PaaS
C. IaaS
D. CaaS

**Correct Answer:** B

**Explanation:** Cloud computing systems where the customer only provides application code for execution on a vendor-supplied computing platform are examples of platform as a service (PaaS) computing.

---

## Q91
**Question:** A software company developed two systems that share information. System A provides information to the input of System B, which then reciprocates by providing information back to System A as input. What type of composition theory best describes this practice?

A. Cascading
B. Feedback
C. Hookup
D. Elementary

**Correct Answer:** B

**Explanation:** The feedback model of composition theory occurs when one system provides input for a second system and then the second system provides input for the first system. This is a specialized case of the cascading model, so the feedback model is the most appropriate answer.

---

## Q92
**Question:** Tommy is planning to implement a power conditioning UPS for a rack of servers in his data center. Which one of the following conditions will the UPS be unable to protect against if it persists for an extended period of time?

A. Fault
B. Blackout
C. Sag
D. Noise

**Correct Answer:** B

**Explanation:** UPSs are designed to protect against short-term power losses, such as power faults. When they conduct power conditioning, they are also able to protect against sags and noise. UPSs have limited-life batteries and are not able to maintain continuous operating during a sustained blackout.

---

## Q93
**Question:** Which one of the following humidity values is within the acceptable range for a data center operation?

A. 0%
B. 10%
C. 25%
D. 40%

**Correct Answer:** D

**Explanation:** Data center humidity should be maintained between 40% and 60%. Values below this range increase the risk of static electricity, while values above this range may generate moisture that damages equipment.

---

## Q94
**Question:** Chris is designing a cryptographic system for use within his company. The company has 1,000 employees, and they plan to use an asymmetric encryption system. How many total keys will they need?

A. 500
B. 1,000
C. 2,000
D. 4,950

**Correct Answer:** C

**Explanation:** Asymmetric cryptosystems use a pair of keys for each user. In this case, with 1,000 users, the system will require 2,000 keys.

---

## Q95
**Question:** What term is used to describe the formal declaration by a designated approving authority (DAA) that an information technology (IT) system is approved to operate in a specific environment?

A. Certification
B. Accreditation
C. Evaluation
D. Approval

**Correct Answer:** B

**Explanation:** Accreditation is the formal approval by a DAA that an IT system may operate in a described risk environment.

---

## Q96
**Question:** Object-oriented programming languages use a black box approach to development, where users of an object do not necessarily need to know the object's implementation details. What term is used to describe this concept?

A. Layering
B. Abstraction
C. Data hiding
D. Process isolation

**Correct Answer:** B

**Explanation:** Abstraction uses a black box approach to hide the implementation details of an object from the users of that object.

---

## Q97
**Question:** Todd wants to add a certificate to a certificate revocation list. What element of the certificate goes on the list?

A. Serial number
B. Public key
C. Digital signature
D. Private key

**Correct Answer:** A

**Explanation:** The certificate revocation list contains the serial numbers of digital certificates issued by a certificate authority that have later been revoked.

---

## Q98
**Question:** Alison is examining a digital certificate presented to her by her bank's website. Which one of the following requirements is not necessary for her to trust the digital certificate?

A. She knows that the server belongs to the bank.
B. She trusts the certificate authority.
C. She verifies that the certificate is not listed on a CRL.
D. She verifies the digital signature on the certificate.

**Correct Answer:** A

**Explanation:** The point of the digital certificate is to prove to Alison that the server belongs to the bank, so she does not need to have this trust in advance. To trust the certificate, she must verify the CA’s digital signature on the certificate, trust the CA, verify that the certificate is not listed on a CRL, and verify that the certificate contains the name of the bank.

---

## Q99
**Question:** Which one of the following is an example of a covert timing channel when used to exfiltrate information from an organization?

A. Sending an electronic mail message
B. Posting a file on a peer-to-peer file sharing service
C. Typing with the rhythm of Morse code
D. Writing data to a shared memory space

**Correct Answer:** C

**Explanation:** Covert channels use surreptitious communications’ paths. Covert timing channels alter the use of a resource in a measurable fashion to exfiltrate information. If a user types using a specific rhythm of Morse code, this is an example of a covert timing channel. Someone watching or listening to the keystrokes could receive a secret message with no trace of the message left in logs.

---

## Q100
**Question:** Which one of the following would be a reasonable application for the use of self-signed digital certificates?

A. E-commerce website
B. Banking application
C. Internal scheduling application
D. Customer portal

**Correct Answer:** C

**Explanation:** Self-signed digital certificates should be used only for internal-facing applications, where the user base trusts the internally generated digital certificate.

---

## Q101
**Question:** Mike has been tasked with preventing an outbreak of malware like Mirai. What type of systems should be protected in his organization?

A. Servers
B. SCADA
C. Mobile devices
D. Internet of Things (IoT) devices

**Correct Answer:** D

**Explanation:** Mirai targeted “Internet of Things” devices, including routers, cameras, and DVRs. As organizations bring an increasing number of devices like these into their corporate networks, protecting both internal and external targets from insecure, infrequently updated, and often vulnerable IoT devices is increasing important.

---

## Q102
**Question:** A component failure in the primary HVAC system leads to a high temperature alarm in the data center that Kim manages. After resolving the issue, what should Kim consider to prevent future issues like this?

A. A closed loop chiller
B. Redundant cooling systems
C. Swamp coolers
D. Relocating the data center to a colder climate

**Correct Answer:** B

**Explanation:** A well-designed data center should have redundant systems and capabilities for each critical part of its infrastructure. That means that power, cooling, and network connectivity should all be redundant. Kim should determine how to ensure that a single system failure cannot take her data center offline.

---

## Q103
**Question:** As part of his team's forensic investigation process, Matt signs drives and other evidence out of storage before working with them. What type of documentation is he creating?

A. Criminal
B. Chain of custody
C. Civil
D. CYA

**Correct Answer:** B

**Explanation:** Matt is helping to maintain the chain of custody documentation for his electronic evidence. This can be important if his organization needs to prove that the digital evidence they handled has not been tampered with. A better process would involve more than one person to ensure that no tampering was possible.

---

## Q104
**Question:** Lauren implements ASLR to help prevent system compromises. What technique has she used to protect her system?

A. Encryption
B. Mandatory access control
C. Memory address randomization
D. Discretionary access control

**Correct Answer:** C

**Explanation:** Lauren has implemented address space layout randomization, a memory protection methodology that randomizes memory locations, which prevents attackers from using known address spaces and contiguous memory regions to execute code via overflow or stack smashing attacks.

---

## Q105
**Question:** During a system audit, Casey notices that the private key for her organization's web server has been stored in a public Amazon S3 storage bucket for more than a year. What should she do?

A. Remove the key from the bucket
B. Notify all customers that their data may have been exposed
C. Request a new certificate using a new key
D. Nothing, because the private key should be accessible for validation

**Correct Answer:** C

**Explanation:** The first thing Casey should do is notify her management, but after that, replacing the certificate and using proper key management practices with the new certificate’s key should be at the top of her list.

---

## Q106
**Question:** Joanna wants to review the status of the industrial control systems her organization uses for building control. What type of systems should she inquire about access to?

A. SCADA
B. DSS
C. BAS
D. ICS-CSS

**Correct Answer:** A

**Explanation:** Supervisory Control and Data Acquisition systems, or SCADA systems, provide a graphical interface to monitor industrial control systems (ICS). Joanna should ask about access to her organization’s SCADA systems.

---

## Q107
**Question:** After scanning all of the systems on his wireless network, Mike notices that one system is identified as an iOS device running a massively out-of-date version of Apple's mobile operating system. When he investigates further, he discovers that the device is an original iPad and that it cannot be updated to a current secure version of the operating system. What should Mike recommend?

A. Retire or replace the device
B. Isolate the device on a dedicated wireless network
C. Install a firewall on the tablet
D. Reinstall the OS

**Correct Answer:** A

**Explanation:** When operating system patches are no longer available for mobile devices, the best option is typically to retire or replace the device. Building isolated networks will not stop the device from being used for browsing or other purposes, which means it is likely to continue to be exposed to threats. Installing a firewall will not remediate the security flaws in the OS, although it may help somewhat. Finally, reinstalling the OS will not allow new updates or fix the root issue.

---

## Q108
**Question:** During a third-party vulnerability scan and security test, Danielle's employer recently discovered that the embedded systems that were installed to manage her company's new buildings have a severe remote access vulnerability. The manufacturer has gone out of business, and there is no patch or update for the devices. What should Danielle recommend that her employer do about the hundreds of devices that are vulnerable?

A. Identify a replacement device model and replace every device
B. Turn off all of the devices
C. Move the devices to a secured network segment
D. Reverse engineer the devices and build an in-house patch

**Correct Answer:** C

**Explanation:** The most reasonable choice presented is to move the devices to a secure and isolated network segment. This will allow the devices to continue to serve their intended function while preventing them from being compromised. All of the other scenarios either create major new costs or deprive her organization of the functionality that the devices were purchased to provide.

---

## Q109
**Question:** Alex's employer creates most of their work output as PDF files. Alex is concerned about limiting the audience for the PDF files to those individuals who have paid for them. What technology can he use to most effectively control the access to and distribution of these files?

A. EDM
B. Encryption
C. Digital signatures
D. DRM

**Correct Answer:** D

**Explanation:** Alex can use digital rights management technology to limit use of the PDFs to paying customers. While DRM is rarely a perfect solution, in this case, it may fit his organization’s needs. EDM is electronic dance music, which his customers may appreciate but which won’t solve the problem. Encryption and digital signatures can help to keep the files secure and to prove who they came from but won’t solve the rights management issue Alex is tackling.

---

## Q110
**Question:** Match the following numbered security models with the appropriate lettered security descriptions:

Security models:
1. Clark-Wilson
2. Graham-Denning
3. Bell-LaPadula
4. Sutherland
5. Biba

Descriptions:
A. This model blocks lower-classified objects from accessing higher-classified objects, thus ensuring confidentiality.
B. The * property of this model can be summarized as "no write-up."
C. This model uses security labels to grant access to objects via transformation procedures and a restricted interface model.
D. This model focuses on the secure creation and deletion of subjects and objects using eight primary protection rules or actions.
E. This integrity model focuses on preventing interference in support of integrity.

**Correct Answer:** 1=C, 2=D, 3=A, 4=E, 5=B

**Explanation:** The security models match with the descriptions as follows: 1.   Clark-Wilson: C. This model uses security labels to grant access to objects via transformation procedures and a restricted interface model. 2.   Graham-Denning: D. This model focuses on the secure creation and deletion of subjects and objects using eight primary protection rules or actions. 3.   Bell-LaPadula: A. This model blocks lower-classified objects from accessing higher-classified objects, thus ensuring confidentiality. 4.   Sutherland: E. This integrity model focuses on preventing interference in support of integrity. 5.   Biba: B. The * property of this model can be summarized as “no write-up.”

---
