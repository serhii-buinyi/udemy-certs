# Chapter 3: Security Architecture and Engineering (Domain 3) — Questions

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition".

---

## Q1
Matthew is the security administrator for a consulting firm and must enforce access controls that restrict users' access based upon their previous activity. For example, once a consultant accesses data belonging to Acme Cola, a consulting client, they may no longer access data belonging to any of Acme's competitors. What security model best fits Matthew's needs?

A. Clark-Wilson
B. Biba
C. Bell-LaPadula
D. Brewer-Nash

---

## Q2
Referring to the figure shown here, what is the earliest stage of a fire where it is possible to use detection technology to identify it? (The figure shows a temperature/time curve with four labeled stages: Stage 1: Incipient, Stage 2: Smoke, Stage 3: Flame, Stage 4: Heat.)

A. Incipient
B. Smoke
C. Flame
D. Heat

---

## Q3
Ralph is designing a physical security infrastructure for a new computing facility that will remain largely unstaffed. He plans to implement motion detectors in the facility but would also like to include a secondary verification control for physical presence. Which one of the following would best meet his needs?

A. CCTV
B. IPS
C. Turnstiles
D. Faraday cages

---

## Q4
Harry would like to retrieve a lost encryption key from a database that uses m of n control, with m = 4 and n = 8. What is the minimum number of escrow agents required to retrieve the key?

A. 2
B. 4
C. 8
D. 12

---

## Q5
Fran's company is considering purchasing a web-based email service from a vendor and eliminating its own email server environment as a cost-saving measure. What type of cloud computing environment is Fran's company considering?

A. SaaS
B. IaaS
C. CaaS
D. PaaS

---

## Q6
Bob is a security administrator with the federal government and wishes to choose a digital signature approach that is an approved part of the federal Digital Signature Standard under FIPS 186-4. Which one of the following encryption algorithms is not an acceptable choice for use in digital signatures?

A. DSA
B. HAVAL
C. RSA
D. ECDSA

---

## Q7
Harry would like to access a document owned by Sally and stored on a file server. Applying the subject/object model to this scenario, who or what is the subject of the resource request?

A. Harry
B. Sally
C. Server
D. Document

---

## Q8
Michael is responsible for forensic investigations and is investigating a medium-severity security incident that involved the defacement of a corporate website. The web server in question ran on a virtualization platform, and the marketing team would like to get the website up and running as quickly as possible. What would be the most reasonable next step for Michael to take?

A. Keep the website offline until the investigation is complete.
B. Take the virtualization platform offline as evidence.
C. Take a snapshot of the compromised system and use that for the investigation.
D. Ignore the incident and focus on quickly restoring the website.

---

## Q9
Helen is a software engineer and is developing code that she would like to restrict to running within an isolated sandbox for security purposes. What software development technique is Helen using?

A. Bounds
B. Input validation
C. Confinement
D. TCB

---

## Q10
What concept describes the degree of confidence that an organization has that its controls satisfy security requirements?

A. Trust
B. Credentialing
C. Verification
D. Assurance

---

## Q11
What type of security vulnerability are developers most likely to introduce into code when they seek to facilitate their own access, for testing purposes, to software they developed?

A. Maintenance hook
B. Cross-site scripting
C. SQL injection
D. Buffer overflow

---

## Q12
In the figure shown here, Sally is blocked from reading the file due to the Biba integrity model. Sally has a Secret security clearance, and the file has a Confidential classification. What principle of the Biba model is being enforced? (The figure shows Sally issuing a read request to a Data File, with the request blocked.)

A. Simple Security Property
B. Simple Integrity Property
C. *-Security Property
D. *-Integrity Property

---

## Q13
Tom is responsible for maintaining the security of systems used to control industrial processes located within a power plant. What term is used to describe these systems?

A. POWER
B. SCADA
C. HAVAL
D. COBOL

---

## Q14
Sonia recently removed an encrypted hard drive from a laptop and moved it to a new device because of a hardware failure. She is having difficulty accessing encrypted content on the drive despite the fact that she knows the user's password. What hardware security feature is likely causing this problem?

A. TCB
B. TPM
C. NIACAP
D. RSA

---

## Q15
Chris wants to verify that a software package that he downloaded matches the original version. What hashing tool should he use if he believes that technically sophisticated attackers may have replaced the software package with a version containing a backdoor?

A. MD5
B. 3DES
C. SHA1
D. SHA 256

---

**Scenario for Q16–19:** Alice and Bob would like to use an asymmetric cryptosystem to communicate with each other. They are located in different parts of the country but have exchanged encryption keys by using digital certificates signed by a mutually trusted certificate authority.

---

## Q16
(Alice and Bob scenario) If Alice wishes to send Bob an encrypted message, what key does she use to encrypt the message?

A. Alice's public key
B. Alice's private key
C. Bob's public key
D. Bob's private key

---

## Q17
(Alice and Bob scenario) When Bob receives the encrypted message from Alice, what key does he use to decrypt the message?

A. Alice's public key
B. Alice's private key
C. Bob's public key
D. Bob's private key

---

## Q18
(Alice and Bob scenario) Which one of the following keys would Bob not possess in this scenario?

A. Alice's public key
B. Alice's private key
C. Bob's public key
D. Bob's private key

---

## Q19
(Alice and Bob scenario) Alice would also like to digitally sign the message that she sends to Bob. What key should she use to create the digital signature?

A. Alice's public key
B. Alice's private key
C. Bob's public key
D. Bob's private key

---

## Q20
What name is given to the random value added to a password in an attempt to defeat rainbow table attacks?

A. Hash
B. Salt
C. Extender
D. Rebar

---

## Q21
Which one of the following is not an attribute of a hashing algorithm?

A. They require a cryptographic key.
B. They are irreversible.
C. It is very difficult to find two messages with the same hash value.
D. They take variable-length input.

---

## Q22
What type of fire suppression system fills with water when the initial stages of a fire are detected and then requires a sprinkler head heat activation before dispensing water?

A. Wet pipe
B. Dry pipe
C. Deluge
D. Preaction

---

## Q23
Susan would like to configure IPsec in a manner that provides confidentiality for the content of packets. What component of IPsec provides this capability?

A. AH
B. ESP
C. IKE
D. ISAKMP

---

## Q24
Which one of the following cryptographic goals protects against the risks posed when a device is lost or stolen?

A. Nonrepudiation
B. Authentication
C. Integrity
D. Confidentiality

---

## Q25
What logical operation is described by the truth table shown here? (Input 1, Input 2 → Output: 0,0→0; 0,1→1; 1,0→1; 1,1→0)

A. OR
B. AND
C. XOR
D. NOR

---

## Q26
How many bits of keying material does the Data Encryption Standard use for encrypting information?

A. 56 bits
B. 64 bits
C. 128 bits
D. 256 bits

---

## Q28
Florian and Tobias would like to begin communicating using a symmetric cryptosystem, but they have no prearranged secret and are not able to meet in person to exchange keys. What algorithm can they use to securely exchange the secret key?

A. IDEA
B. Diffie-Hellman
C. RSA
D. MD5

---

## Q29
Under the Common Criteria, what element describes the security requirements for a product?

A. TCSEC
B. ITSEC
C. PP
D. ST

---

## Q30
Which one of the following is not one of the basic requirements for a cryptographic hash function?

A. The function must work on fixed-length input.
B. The function must be relatively easy to compute for any input.
C. The function must be one way.
D. The function must be collision free.

---

## Q31
How many possible keys exist for a cipher that uses a key containing 5 bits?

A. 10
B. 16
C. 32
D. 64

---

## Q32
What cryptographic principle stands behind the idea that cryptographic algorithms should be open to public inspection?

A. Security through obscurity
B. Kerckhoff's principle
C. Defense in depth
D. Heisenburg principle

---

## Q34
Which one of the following does not describe a standard physical security requirement for wiring closets?

A. Place only in areas monitored by security guards.
B. Do not store flammable items in the closet.
C. Use sensors on doors to log entries.
D. Perform regular inspections of the closet.

---

## Q35
In the figure shown here, Sally is blocked from writing to the data file by the Biba integrity model. Sally has a Secret security clearance, and the file is classified Top Secret. What principle is preventing her from writing to the file? (The figure shows Sally issuing a write request to a Data File, with the request blocked.)

A. Simple Security Property
B. Simple Integrity Property
C. *-Security Property
D. *-Integrity Property

---

## Q36
Match each of these following numbered architecture security concepts with the appropriate lettered description:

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

---

## Q37
What is the minimum number of independent parties necessary to implement the Fair Cryptosystems approach to key escrow?

A. 1
B. 2
C. 3
D. 4

---

## Q38
In what state does a processor's scheduler place a process when it is prepared to execute but the CPU is not currently available?

A. Ready
B. Running
C. Waiting
D. Stopped

---

## Q39
Alan is reviewing a system that has been assigned the EAL1 evaluation assurance level under the Common Criteria. What is the degree of assurance that he may have about the system?

A. It has been functionally tested.
B. It has been structurally tested.
C. It has been formally verified, designed, and tested.
D. It has been methodically designed, tested, and reviewed.

---

## Q40
Which one of the following components is used to assign classifications to objects in a mandatory access control system?

A. Security label
B. Security token
C. Security descriptor
D. Security capability

---

## Q41
What type of software program exposes the code to anyone who wishes to inspect it?

A. Closed source
B. Open source
C. Fixed source
D. Unrestricted source

---

## Q42
Adam recently configured permissions on an NTFS filesystem to describe the access that different users may have to a file by listing each user individually. What did Adam create?

A. An access control list
B. An access control entry
C. Role-based access control
D. Mandatory access control

---

## Q43
Betty is concerned about the use of buffer overflow attacks against a custom application developed for use in her organization. What security control would provide the strongest defense against these attacks?

A. Firewall
B. Intrusion detection system
C. Parameter checking
D. Vulnerability scanning

---

## Q44
Which one of the following terms is not used to describe a privileged mode of system operation?

A. User mode
B. Kernel mode
C. Supervisory mode
D. System mode

---

## Q45
James is working with a Department of Defense system that is authorized to simultaneously handle information classified at the Secret and Top Secret levels. What type of system is he using?

A. Single state
B. Unclassified
C. Compartmented
D. Multistate

---

## Q46
Kyle is being granted access to a military computer system that uses System High mode. What is not true about Kyle's security clearance requirements?

A. Kyle must have a clearance for the highest level of classification processed by the system, regardless of his access.
B. Kyle must have access approval for all information processed by the system.
C. Kyle must have a valid need to know for all information processed by the system.
D. Kyle must have a valid security clearance.

---

## Q47
Gary intercepts a communication between two individuals and suspects that they are exchanging secret messages. The content of the communication appears to be an ordinary photograph (a beach and cruise-ship scene). What type of technique may the individuals use to hide messages inside this image?

A. Visual cryptography
B. Steganography
C. Cryptographic hashing
D. Transport layer security

---

## Q48
Which one of the following terms accurately describes the Caesar cipher?

A. Transposition cipher
B. Block cipher
C. Shift cipher
D. Strong cipher

---

## Q49
In the ring protection model shown here, what ring contains the operating system's kernel? (The figure shows four concentric rings labeled, from outer to inner, Ring 3, Ring 2, Ring 1, Ring 0.)

A. Ring 0
B. Ring 1
C. Ring 2
D. Ring 3

---

## Q50
In an infrastructure as a service (IaaS) environment where a vendor supplies a customer with access to storage services, who is normally responsible for removing sensitive data from drives that are taken out of service?

A. Customer's security team
B. Customer's storage team
C. Customer's vendor management team
D. Vendor

---

## Q51
Which one of the following is an example of a code, not a cipher?

A. Data Encryption Standard
B. "One if by land; two if by sea"
C. Shifting letters by three
D. Word scramble

---

## Q52
Which one of the following systems assurance processes provides an independent third-party evaluation of a system's controls that may be trusted by many different organizations?

A. Certification
B. Definition
C. Verification
D. Accreditation

---

## Q53
Process __________ ensures that any behavior will affect only the memory and resources associated with a process.

A. Restriction
B. Isolation
C. Limitation
D. Parameters

---

## Q54
Harold is assessing the susceptibility of his environment to hardware failures and would like to identify the expected lifetime of a piece of hardware. What measure should he use for this?

A. MTTR
B. MTTF
C. RTO
D. MTO

---

## Q55
What type of fire extinguisher is useful only against common combustibles?

A. Class A
B. Class B
C. Class C
D. Class D

---

## Q56
Gary is concerned about applying consistent security settings to the many mobile devices used throughout his organization. What technology would best assist with this challenge?

A. MDM
B. IPS
C. IDS
D. SIEM

---

## Q57
Alice sent a message to Bob. Bob would like to demonstrate to Charlie that the message he received definitely came from Alice. What goal of cryptography is Bob attempting to achieve?

A. Authentication
B. Confidentiality
C. Nonrepudiation
D. Integrity

---

## Q58
Rhonda is considering the use of new identification cards for physical access control in her organization. She comes across a military system that uses a United States Government Geneva Conventions Identification Card bearing the holder's photograph, name, affiliation, pay grade and rank, a printed barcode, and a gold embedded contact chip pad on the face of the card. What type of card is this?

A. Smart card
B. Proximity card
C. Magnetic stripe card
D. Phase three card

---

## Q59
Gordon is concerned about the possibility that hackers may be able to use the Van Eck radiation phenomenon to remotely read the contents of computer monitors in his facility. What technology would protect against this type of attack?

A. TCSEC
B. SCSI
C. GHOST
D. TEMPEST

---

## Q60
In the diagram shown here of security boundaries within a computer system, what component's name has been replaced with XXX? The diagram shows an outer region labelled User Space containing three boxes each labelled Process. Below that is a region labelled Kernel, and inside the Kernel sits a box labelled XXX, which in turn encloses a smaller box labelled Reference Monitor.

A. Kernel
B. TCB
C. Security perimeter
D. User execution

---

## Q61
Sherry conducted an inventory of the cryptographic technologies in use within her organization and found the following algorithms and protocols in use. Which one of these technologies should she replace because it is no longer considered secure?

A. MD5
B. 3DES
C. PGP
D. WPA2

---

## Q62
What action can you take to prevent accidental data disclosure due to wear leveling on an SSD device before reusing the drive?

A. Reformatting
B. Disk encryption
C. Degaussing
D. Physical destruction

---

## Q63
Tom is a cryptanalyst and is working on breaking a cryptographic algorithm's secret key. He has a copy of an intercepted message that is encrypted, and he also has a copy of the decrypted version of that message. He wants to use both the encrypted message and its decrypted plaintext to retrieve the secret key for use in decrypting other messages. What type of attack is Tom engaging in?

A. Chosen ciphertext
B. Chosen plaintext
C. Known plaintext
D. Brute force

---

## Q64
A hacker recently violated the integrity of data in James's company by modifying a file using a precise timing attack. The attacker waited until James verified the integrity of a file's contents using a hash value and then modified the file between the time that James verified the integrity and read the contents of the file. What type of attack took place?

A. Social engineering
B. TOCTOU
C. Data diddling
D. Parameter checking

---

## Q65
What standard governs the creation and validation of digital certificates for use in a public key infrastructure?

A. X.509
B. TLS
C. SSL
D. 802.1x

---

## Q66
What is the minimum fence height that makes a fence difficult to climb easily, deterring most intruders?

A. 3 feet
B. 4 feet
C. 5 feet
D. 6 feet

---

## Q67
Johnson Widgets strictly limits access to total sales volume information, classifying it as a competitive secret. However, shipping clerks have unrestricted access to order records to facilitate transaction completion. A shipping clerk recently pulled all of the individual sales records for a quarter and totaled them up to determine the total sales volume. What type of attack occurred?

A. Social engineering
B. Inference
C. Aggregation
D. Data diddling

---

## Q68
What physical security control broadcasts false emanations constantly to mask the presence of true electromagnetic emanations from computing equipment?

A. Faraday cage
B. Copper-infused windows
C. Shielded cabling
D. White noise

---

## Q69
In a software as a service cloud computing environment, who is normally responsible for ensuring that appropriate firewall controls are in place to protect the application?

A. Customer's security team
B. Vendor
C. Customer's networking team
D. Customer's infrastructure management team

---

## Q70
Alice has read permissions on an object, and she would like Bob to have those same rights. Which one of the rules in the Take-Grant protection model would allow her to complete this operation?

A. Create rule
B. Remove rule
C. Grant rule
D. Take rule

---

## Q71
As part of his incident response process, Charles securely wipes the drive of a compromised machine and reinstalls the operating system (OS) from original media. Once he is done, he patches the machine fully and applies his organization's security templates before reconnecting the system to the network. Almost immediately after the system is returned to service, he discovers that it has reconnected to the same botnet it was part of before. Where should Charles look for the malware that is causing this behavior?

A. The operating system partition
B. The system BIOS or firmware
C. The system memory
D. The installation media

---

## Q72
Which one of the following computing models allows the execution of multiple concurrent tasks within a single process?

A. Multitasking
B. Multiprocessing
C. Multiprogramming
D. Multithreading

---

## Q73
Alan intercepts an encrypted message and wants to determine what type of algorithm was used to create the message. He first performs a frequency analysis and notes that the frequency of letters in the message closely matches the distribution of letters in the English language. What type of cipher was most likely used to create this message?

A. Substitution cipher
B. AES
C. Transposition cipher
D. 3DES

---

## Q74
The Double DES (2DES) encryption algorithm was never used as a viable alternative to the original DES algorithm. What attack is 2DES vulnerable to that does not exist for the DES or 3DES approach?

A. Chosen ciphertext
B. Brute force
C. Man in the middle
D. Meet in the middle

---

## Q75
Grace would like to implement application control technology in her organization. Users often need to install new applications for research and testing purposes, and she does not want to interfere with that process. At the same time, she would like to block the use of known malicious software. What type of application control would be appropriate in this situation?

A. Blacklisting
B. Graylisting
C. Whitelisting
D. Bluelisting

---

## Q76
Warren is designing a physical intrusion detection system for his data center and wants to include technology that issues an alert if the communications lines for the alarm system are unexpectedly cut. What technology would meet this requirement?

A. Heartbeat sensor
B. Emanation security
C. Motion detector
D. Faraday cage

---

## Q77
John and Gary are negotiating a business transaction, and John must demonstrate to Gary that he has access to a system. He engages in an electronic version of the "magic door" scenario shown here, in which a person stands outside a ring-shaped cave with a single locked door deep inside it, and proves they can open that door by entering along one branch of the ring (path 1) and emerging from the other branch (path 2), without ever revealing the key or the secret itself. What technique is John using?

A. Split-knowledge proof
B. Zero-knowledge proof
C. Logical proof
D. Mathematical proof

---

## Q78
Raj is selecting an encryption algorithm for use in his organization and would like to be able to vary the strength of the encryption with the sensitivity of the information. Which one of the following algorithms allows the use of different key strengths?

A. Blowfish
B. DES
C. Skipjack
D. IDEA

---

## Q79
Referring to the fire triangle shown here — a triangle whose three vertices are labelled Heat, Oxygen, and Fuel, with Chemical Reaction at its centre — which one of the following suppression materials attacks a fire by removing the fuel source?

A. Water
B. Soda acid
C. Carbon dioxide
D. Halon

---

## Q80
Howard is choosing a cryptographic algorithm for his organization, and he would like to choose an algorithm that supports the creation of digital signatures. Which one of the following algorithms would meet his requirement?

A. RSA
B. DES
C. AES
D. Blowfish

---

## Q81
Laura is responsible for securing her company's web-based applications and wishes to conduct an educational program for developers on common web application security vulnerabilities. Where can she turn for a concise listing of the most common web application issues?

A. CVE
B. NSA
C. OWASP
D. CSA

---

## Q82
The Bell-LaPadula and Biba models implement state machines in a fashion that uses what specific state machine model?

A. Information flow
B. Noninterference
C. Cascading
D. Feedback

---

## Q83
The ________ of a process consist(s) of the limits set on the memory addresses and resources that the process may access.

A. Perimeter
B. Confinement limits
C. Metes
D. Bounds

---

## Q84
What type of motion detector senses changes in the electromagnetic fields in monitored areas?

A. Infrared
B. Wave pattern
C. Capacitance
D. Photoelectric

---

## Q85
Which one of the following fire suppression systems uses a suppressant that is no longer manufactured due to environmental concerns?

A. FM-200
B. Argon
C. Inergen
D. Halon

---

## Q86
Which one of the following statements is correct about the Biba model of access control?

A. It addresses confidentiality and integrity.
B. It addresses integrity and availability.
C. It prevents covert channel attacks.
D. It focuses on protecting objects from integrity threats.

---

## Q87
In Transport Layer Security, what type of key is used to encrypt the actual content of communications between a web server and a client?

A. Ephemeral session key
B. Client's public key
C. Server's public key
D. Server's private key

---

## Q88
Beth would like to include technology in a secure area of her data center to protect against unwanted electromagnetic emanations. What technology would assist her with this goal?

A. Heartbeat sensor
B. Faraday cage
C. Piggybacking
D. WPA2

---

## Q89
In a virtualized computing environment, what component is responsible for enforcing separation between guest machines?

A. Guest operating system
B. Hypervisor
C. Kernel
D. Protection manager

---

## Q90
Rick is an application developer who works primarily in Python. He recently decided to evaluate a new service where he provides his Python code to a vendor who then executes it on their server environment. What type of cloud computing environment is this service?

A. SaaS
B. PaaS
C. IaaS
D. CaaS

---

## Q91
A software company developed two systems that share information. System A provides information to the input of System B, which then reciprocates by providing information back to System A as input. What type of composition theory best describes this practice?

A. Cascading
B. Feedback
C. Hookup
D. Elementary

---

## Q92
Tommy is planning to implement a power conditioning UPS for a rack of servers in his data center. Which one of the following conditions will the UPS be unable to protect against if it persists for an extended period of time?

A. Fault
B. Blackout
C. Sag
D. Noise

---

## Q93
Which one of the following humidity values is within the acceptable range for a data center operation?

A. 0%
B. 10%
C. 25%
D. 40%

---

## Q94
Chris is designing a cryptographic system for use within his company. The company has 1,000 employees, and they plan to use an asymmetric encryption system. How many total keys will they need?

A. 500
B. 1,000
C. 2,000
D. 4,950

---

## Q95
What term is used to describe the formal declaration by a designated approving authority (DAA) that an information technology (IT) system is approved to operate in a specific environment?

A. Certification
B. Accreditation
C. Evaluation
D. Approval

---

## Q96
Object-oriented programming languages use a black box approach to development, where users of an object do not necessarily need to know the object's implementation details. What term is used to describe this concept?

A. Layering
B. Abstraction
C. Data hiding
D. Process isolation

---

## Q97
Todd wants to add a certificate to a certificate revocation list. What element of the certificate goes on the list?

A. Serial number
B. Public key
C. Digital signature
D. Private key

---

## Q98
Alison is examining a digital certificate presented to her by her bank's website. Which one of the following requirements is not necessary for her to trust the digital certificate?

A. She knows that the server belongs to the bank.
B. She trusts the certificate authority.
C. She verifies that the certificate is not listed on a CRL.
D. She verifies the digital signature on the certificate.

---

## Q99
Which one of the following is an example of a covert timing channel when used to exfiltrate information from an organization?

A. Sending an electronic mail message
B. Posting a file on a peer-to-peer file sharing service
C. Typing with the rhythm of Morse code
D. Writing data to a shared memory space

---

## Q100
Which one of the following would be a reasonable application for the use of self-signed digital certificates?

A. E-commerce website
B. Banking application
C. Internal scheduling application
D. Customer portal

---

## Q101
Mike has been tasked with preventing an outbreak of malware like Mirai. What type of systems should be protected in his organization?

A. Servers
B. SCADA
C. Mobile devices
D. Internet of Things (IoT) devices

---

## Q102
A component failure in the primary HVAC system leads to a high temperature alarm in the data center that Kim manages. After resolving the issue, what should Kim consider to prevent future issues like this?

A. A closed loop chiller
B. Redundant cooling systems
C. Swamp coolers
D. Relocating the data center to a colder climate

---

## Q103
As part of his team's forensic investigation process, Matt signs drives and other evidence out of storage before working with them. What type of documentation is he creating?

A. Criminal
B. Chain of custody
C. Civil
D. CYA

---

## Q104
Lauren implements ASLR to help prevent system compromises. What technique has she used to protect her system?

A. Encryption
B. Mandatory access control
C. Memory address randomization
D. Discretionary access control

---

## Q105
During a system audit, Casey notices that the private key for her organization's web server has been stored in a public Amazon S3 storage bucket for more than a year. What should she do?

A. Remove the key from the bucket
B. Notify all customers that their data may have been exposed
C. Request a new certificate using a new key
D. Nothing, because the private key should be accessible for validation

---

## Q106
Joanna wants to review the status of the industrial control systems her organization uses for building control. What type of systems should she inquire about access to?

A. SCADA
B. DSS
C. BAS
D. ICS-CSS

---

## Q107
After scanning all of the systems on his wireless network, Mike notices that one system is identified as an iOS device running a massively out-of-date version of Apple's mobile operating system. When he investigates further, he discovers that the device is an original iPad and that it cannot be updated to a current secure version of the operating system. What should Mike recommend?

A. Retire or replace the device
B. Isolate the device on a dedicated wireless network
C. Install a firewall on the tablet
D. Reinstall the OS

---

## Q108
During a third-party vulnerability scan and security test, Danielle's employer recently discovered that the embedded systems that were installed to manage her company's new buildings have a severe remote access vulnerability. The manufacturer has gone out of business, and there is no patch or update for the devices. What should Danielle recommend that her employer do about the hundreds of devices that are vulnerable?

A. Identify a replacement device model and replace every device
B. Turn off all of the devices
C. Move the devices to a secured network segment
D. Reverse engineer the devices and build an in-house patch

---

## Q109
Alex's employer creates most of their work output as PDF files. Alex is concerned about limiting the audience for the PDF files to those individuals who have paid for them. What technology can he use to most effectively control the access to and distribution of these files?

A. EDM
B. Encryption
C. Digital signatures
D. DRM

---

## Q110
Match the following numbered security models with the appropriate lettered security descriptions:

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

---
