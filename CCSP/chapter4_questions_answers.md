# Chapter 4: Cloud Application Security (Domain 4) — Questions, Answers, Explanations

Source: "CCSP Official (ISC)2 Practice Tests" (2018) — questions only. For personal study.
The book's answer key was not available: answers and explanations here are independently written.
Where you see "⚠️ Less certain", read the reason before relying on it.

---

## Q1
**Question:** ISO 27034 mandates a framework for application security within an organization. According to the standard, each organization should have a(n) ________, and each application within the organization should have its own ________.

A. Organizational Normative Framework (ONF), Application Normative Framework (ANF)
B. Application Normative Framework (ANF), Organizational Normative Framework (ONF)
C. Standard Application Security (SAS), Application Normative Framework (ANF)
D. Organizational Normative Framework (ONF), Standard Application Security (SAS)

**Correct Answer:** A

**Explanation:** The whole organization has one big rulebook (ONF). Each app has its own small rule card taken from it (ANF). The organizational normative framework establishes common application security rules. An application normative framework selects and adapts those rules for one application.

---

## Q2
**Question:** According to ISO 27034, there is one Organizational Normative Framework (ONF) in the organization, and ________ Application Normative Framework (ANF(s)) for each application within that organization.

A. Many
B. Three
C. No
D. One

**Correct Answer:** D

**Explanation:** One app gets one rule card. So each application has one ANF. The organizational normative framework establishes common application security rules. An application normative framework selects and adapts those rules for one application.

---

## Q3
**Question:** What language is used in the simple object access protocol (SOAP) application design protocol?

A. HTML
B. X.509
C. XML
D. HTTP

**Correct Answer:** C

**Explanation:** SOAP messages are written in XML, like letters that must follow a strict form. XML represents structured data using named elements and attributes. A SOAP envelope and a SAML assertion can both use XML while serving different purposes.

---

## Q4
**Question:** Typically, REST interactions do not require ________.

A. Credentials
B. Sessions
C. Servers
D. Clients

**Correct Answer:** B

**Explanation:** REST doesn't remember you between visits. Each request carries everything needed, so no session is required. SOAP defines an XML messaging envelope. REST organizes interactions around resources and can use multiple representations, including JSON and XML.

---

## Q5
**Question:** REST APIs use ________ protocol verbs.

A. HTML
B. HTTP
C. XML
D. ASCII

**Correct Answer:** B

**Explanation:** REST uses the web's action words: GET, POST, PUT and DELETE. Those belong to HTTP. HTTP defines application messages such as requests with methods, paths, and headers. Inspecting those fields requires more protocol knowledge than filtering only on a port number.

---

## Q6
**Question:** The architecture of the World Wide Web, as it works today, is ________.

A. JSON
B. DoS
C. REST
D. XML

**Correct Answer:** C

**Explanation:** The web works in the REST style: ask for a thing by its address and get it. SOAP defines an XML messaging envelope. REST organizes interactions around resources and can use multiple representations, including JSON and XML.

---

## Q7
**Question:** RESTful responses can come from the server in ________ or ________ formats.

A. XML, JSON
B. HTTP, X.509
C. ASCII, text
D. HTML, XML

**Correct Answer:** A

**Explanation:** REST answers usually come in XML or JSON, two ways of neatly writing data. SOAP defines an XML messaging envelope. REST organizes interactions around resources and can use multiple representations, including JSON and XML.

---

## Q8
**Question:** Which of the following is an informal industry term for moving applications from a legacy environment into the cloud?

A. Instantiation
B. Porting
C. Grandslamming
D. Forklifting

**Correct Answer:** D

**Explanation:** Forklifting means picking up the whole thing and putting it down elsewhere, like moving a box without unpacking. Evaluate identity, dependencies, logging, and performance in the target environment. Moving the same application binary does not guarantee that the original operating assumptions still hold.

---

## Q9
**Question:** Developers creating software for the cloud environment should bear in mind cloud-specific risks such as ________ and ________.

A. DoS and DDoS
B. Multitenancy and third-party administrators
C. Unprotected servers and unprotected clients
D. Default configurations and user error

**Correct Answer:** B

**Explanation:** In the cloud you share with strangers, and strangers run the machines. App builders must plan for both. Evaluate identity, dependencies, logging, and performance in the target environment. Moving the same application binary does not guarantee that the original operating assumptions still hold.

---

## Q10
**Question:** When an organization considers cloud migrations, the organization’s software developers will need to know which ________ and which ________ the organization will be using, in order to properly and securely create suitable applications.

A. Geographic location, native language
B. Legal restrictions, specific ISP
C. Service model, deployment model
D. Available bandwidth, telecommunications country code

**Correct Answer:** C

**Explanation:** Builders must know which cloud kind (IaaS, PaaS, SaaS) and whether it's public or private, like knowing the size of a lot before building a house. Evaluate identity, dependencies, logging, and performance in the target environment. Moving the same application binary does not guarantee that the original operating assumptions still hold.

---

## Q11
**Question:** Which of the following is perhaps the best method for reducing the risk of a specific application not delivering the proper level of functionality and performance when it is moved from the legacy environment into the cloud?

A. Remove the application from the organization’s production environment, and replace it with something else.
B. Negotiate and conduct a trial run in the cloud environment for that application before permanently migrating.
C. Make sure the application is fully updated and patched according to all vendor specifications.
D. Run the application in an emulator.

**Correct Answer:** B

**Explanation:** Try the shoes on before you buy them. A trial run shows whether the app works in the cloud. Evaluate identity, dependencies, logging, and performance in the target environment. Moving the same application binary does not guarantee that the original operating assumptions still hold.

---

## Q12
**Question:** Software developers designing applications for the cloud should expect to include options to ensure all of the following capabilities except ________.

A. Encryption of data at rest
B. Encryption of data in transit
C. Data masking
D. Hashing database fields

**Correct Answer:** D

**Explanation:** Locking stored data, locking moving data and masking are expected. Hashing each database field would make it hard to use. Evaluate identity, dependencies, logging, and performance in the target environment. Moving the same application binary does not guarantee that the original operating assumptions still hold.

---

## Q13
**Question:** In a PaaS model, who should most likely be responsible for the security of the applications in the production environment?

A. Cloud customer
B. Cloud provider
C. Regulator
D. Programmers

**Correct Answer:** A

**Explanation:** In PaaS you bring the app, so you guard it. The provider guards the platform underneath. Evaluate identity, dependencies, logging, and performance in the target environment. Moving the same application binary does not guarantee that the original operating assumptions still hold.

---

## Q14
**Question:** In the testing phase of the software development life cycle (SDLC), software performance and ________ should both be reviewed.

A. Quality
B. Brevity
C. Requirements
D. Security

**Correct Answer:** D

**Explanation:** A toy should work well and also be safe. Test both performance and security. Evaluate identity, dependencies, logging, and performance in the target environment. Moving the same application binary does not guarantee that the original operating assumptions still hold.

---

## Q15
**Question:** Regardless of which model the organization uses for system development, in which phase of the SDLC will user input be requested and considered?

A. Define
B. Design
C. Develop
D. Detect

**Correct Answer:** A

**Explanation:** In Define you ask the users, "what do you want?" It's like taking the order before cooking. During requirements definition, stakeholders clarify what the application must accomplish and what constraints apply. Those requirements later become criteria for design and acceptance.

---

## Q16
**Question:** Which phase of the SDLC is most likely to involve crypto-shredding?

A. Define
B. Design
C. Test
D. Disposal

**Correct Answer:** D

**Explanation:** Disposal is throwing away, and crypto-shredding is the safe way to throw away data. Early requirements define what must be protected and how success will be tested. A measurable requirement can be checked again before release and during operation.

---

## Q17
**Question:** Where are business requirements most likely to be mapped to software construction?

A. Define
B. Design
C. Test
D. Secure Operations

**Correct Answer:** A

**Explanation:** In Define you turn what the business wants into what the software must do.

**⚠️ Less certain:** Design (B) is plausible, but the book's index marks Define on this page.

---

## Q18
**Question:** All of the following are usually nonfunctional requirements except ________.

A. Color
B. Sound
C. Security
D. Function

**Correct Answer:** D

**Explanation:** Function is what it does. Color, sound and security describe how it looks or behaves. Early requirements define what must be protected and how success will be tested. A measurable requirement can be checked again before release and during operation.

---

## Q19
**Question:** Designers making applications for the cloud have to take into consideration risks and operational constraints that did not exist or were not as pronounced in the legacy environment. Which of the following is an element cloud app designers may have to consider incorporating in software for the cloud that might not have been as important in the legacy environment?

A. IAM capability
B. DDoS resistance
C. Encryption for data at rest and in motion
D. Field validation

**Correct Answer:** C

**Explanation:** Data sits and travels in other people's places, so locking it matters more. Early requirements define what must be protected and how success will be tested. A measurable requirement can be checked again before release and during operation.

---

## Q20
**Question:** Designers making applications for the cloud have to take into consideration risks and operational constraints that did not exist or were not as pronounced in the legacy environment. Which of the following is an element cloud app designers may have to consider incorporating in software for the cloud that might not have been as important in the legacy environment?

A. Application isolation
B. Inference framing
C. Known secure library components
D. Testing that uses known bad data

**Correct Answer:** A

**Explanation:** With neighbors on the same machine, each app needs its own walls. Early requirements define what must be protected and how success will be tested. A measurable requirement can be checked again before release and during operation.

---

## Q21
**Question:** Designers making applications for the cloud have to take into consideration risks and operational constraints that did not exist or were not as pronounced in the legacy environment. Which of the following is an element cloud app designers may not be able to use as readily in the cloud environment as it was deployed in the legacy environment?

A. Cryptography
B. STRIDE testing
C. Field validation
D. Logging

**Correct Answer:** D

**Explanation:** Logs may live on the provider's machines, so you can't always get them. Useful records identify who performed which action, when it happened, and what resource was affected. Time synchronization and integrity protection make later reconstruction more reliable.

---

## Q22
**Question:** All of these can affect the quality of service expected from an application except ________.

A. Encryption
B. Egress monitoring
C. Anti-malware tools
D. Use of known secure libraries/components

**Correct Answer:** D

**Explanation:** Safe building blocks don't slow you down. Locking, checking and scanning take time. Early requirements define what must be protected and how success will be tested. A measurable requirement can be checked again before release and during operation.

---

## Q23
**Question:** The possibility that a user could gain access or control of an application so as to take on administrator or management capabilities is called ________.

A. Inversion
B. Spoofing
C. Repudiation
D. Escalation of privilege

**Correct Answer:** D

**Explanation:** Going from normal user to boss without permission is escalation of privilege, like a student sneaking into the principal's chair. STRIDE classifies threats by their effect. For example, unauthorized privilege gain is elevation of privilege; modifying stored data without authorization is tampering.

---

## Q24
**Question:** Which of the following is not checked when using the STRIDE threat model?

A. The ability of users to gain administrative access rights without proper permission
B. The ability of internal personnel to trigger business continuity/disaster recovery activities
C. The ability of a participant in a transaction to refute that they’ve taken part in the transaction
D. The ability of an unauthorized user to pretend to be an authorized user

**Correct Answer:** B

**Explanation:** STRIDE looks at pretending, changing, denying, leaking, blocking and gaining power. Starting emergency plans isn't in it. STRIDE classifies threats by their effect. For example, unauthorized privilege gain is elevation of privilege; modifying stored data without authorization is tampering.

---

## Q25
**Question:** It is very likely that your organization’s users will utilize unapproved APIs, especially in a BYOD environment, because ________.

A. Users are constantly trying to break the security of your environment
B. APIs can’t ever be secure
C. Hackers are constantly infiltrating all APIs
D. Users enhance their productivity however they can

**Correct Answer:** D

**Explanation:** People aren't bad; they just want to finish work faster, so they grab any handy tool. Identify the asset and the unwanted action first. For example, unauthorized privilege gain needs an access control, while reconstructing actions later needs attributable event records.

---

## Q26
**Question:** Many current software developers are not aware of security problems within the programs they’re creating because ________.

A. Young programmers are not nearly as disciplined in their coding practices as older programmers
B. Many current programmers don’t write code line by line and instead use code component libraries
C. Coding languages have not been secure for 20 years
D. Users are not clear in defining their requirements at the outset of the SDLC

**Correct Answer:** B

**Explanation:** Many builders use ready-made blocks and don't look inside, so they don't see the cracks. Identify the asset and the unwanted action first. For example, unauthorized privilege gain needs an access control, while reconstructing actions later needs attributable event records.

---

## Q27
**Question:** What is the most secure form of code testing and review?

A. Open source
B. Proprietary/internal
C. Neither open source nor proprietary
D. Combination of open source and proprietary

**Correct Answer:** D

**Explanation:** Your own team looks closely and the whole world looks too. More eyes find more bugs. Identify the asset and the unwanted action first. For example, unauthorized privilege gain needs an access control, while reconstructing actions later needs attributable event records.

---

## Q28
**Question:** What is the major difference between authentication/authorization?

A. Code verification/code implementation
B. Identity validation/access permission
C. Inverse incantation/obverse instantiation
D. User access/privileged access

**Correct Answer:** B

**Explanation:** Authentication asks "who are you?" and authorization asks "what may you do?" Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q29
**Question:** Access should be based on ________.

A. Regulatory mandates
B. Business needs and acceptable risk
C. User requirements and management requests
D. Optimum performance and security provision

**Correct Answer:** B

**Explanation:** Give a key only if the job needs it and the danger is acceptable. Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q30
**Question:** Who should determine which users have access to which specific objects?

A. The cloud provider
B. Senior management
C. Data owners
D. System administrators

**Correct Answer:** C

**Explanation:** The owner of the toys decides who may play with them. Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q31
**Question:** All of the following are identity federation standards commonly found in use today except ________.

A. WS-Federation
B. OpenID
C. OAuth
D. PGP

**Correct Answer:** D

**Explanation:** PGP is for scrambling emails. The others help websites share logins. Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q32
**Question:** Which of the following is a federation standard/protocol that does not rely on SOAP/ SAML/XML?

A. WS-Federation
B. OpenID Connect
C. SOC 2
D. OWASP

**Correct Answer:** B

**Explanation:** OpenID Connect uses simpler JSON messages and OAuth, not the heavy XML ones. Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q33
**Question:** Authentication mechanisms typically include any or all of the following except ________.

A. Something you know
B. Someone you know
C. Something you have
D. Something you are

**Correct Answer:** B

**Explanation:** Proof comes from what you know, have or are. Your friend isn't a proof. Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q34
**Question:** Which of the following constitutes a multifactor authentication process/procedure?

A. Using an ATM to get cash with your credit/debit card
B. Using a password and PIN to log in to a website
C. Presenting a voice sample and fingerprint to access a secure facility
D. Displaying a Social Security card and a credit card

**Correct Answer:** A

**Explanation:** The card is something you have and the PIN is something you know. Two different kinds make multifactor. Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q35
**Question:** Typically, multifactor authentication should be used ________.

A. In every IT transaction
B. For high-risk operations and data that is particularly sensitive
C. When remote users are logging into the cloud environment
D. Only in the legacy environment

**Correct Answer:** B

**Explanation:** Extra checks are for treasure, not for every cookie. Use them where danger is high. Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q36
**Question:** A web application firewall (WAF) usually operates at layer ________ of the OSI model.

A. 2
B. 3
C. 7
D. Q

**Correct Answer:** C

**Explanation:** Layer 7 is the application layer, where web pages live. That's where a WAF works. An application-layer control can interpret a request's structure and operation. Its visibility depends on the supported protocol and where any traffic encryption terminates.

---

## Q37
**Question:** A web application firewall (WAF) can understand and act on ________ traffic.

A. Malicious
B. SMTP
C. ICMP
D. HTTP

**Correct Answer:** D

**Explanation:** A web application firewall can interpret HTTP methods, paths, headers, and request bodies. That lets it apply rules about application content that a firewall filtering only by IP address and port cannot apply.

---

## Q38
**Question:** WAFs can be used to reduce the likelihood that ________ attacks will be successful.

A. Social engineering
B. Physical theft
C. Obverse inflection
D. Cross-site scripting

**Correct Answer:** D

**Explanation:** A WAF reads web traffic and can spot sneaky scripts like cross-site scripting. An application-layer control can interpret a request's structure and operation. Its visibility depends on the supported protocol and where any traffic encryption terminates.

---

## Q39
**Question:** A database activity monitor (DAM) tool usually operates at layer ________ of the OSI model.

A. 2
B. 3
C. 7
D. Q

**Correct Answer:** C

**Explanation:** A DAM understands database talk, which happens at layer 7, the application layer. An application-layer control can interpret a request's structure and operation. Its visibility depends on the supported protocol and where any traffic encryption terminates.

---

## Q40
**Question:** Database activity monitors (DAMs) can be used to reduce the potential success of ________ attacks.

A. SQL injection
B. Cross-site scripting
C. Insecure direct-object reference
D. Social engineering

**Correct Answer:** A

**Explanation:** A DAM watches the questions sent to the database, so it can stop SQL injection. An application-layer control can interpret a request's structure and operation. Its visibility depends on the supported protocol and where any traffic encryption terminates.

---

## Q41
**Question:** This security tool can do content inspection of SFTP communications.

A. WAF
B. DAM
C. XML gateway
D. SSO

**Correct Answer:** C

**Explanation:** An XML gateway can look inside transferred files such as SFTP traffic. An application-layer control can interpret a request's structure and operation. Its visibility depends on the supported protocol and where any traffic encryption terminates.

---

## Q42
**Question:** In order to deploy a set of microservices to clients instead of building one monolithic application, it is best to use a(n) ________ to coordinate client requests.

A. XML gateway
B. API gateway
C. WAF
D. DAM

**Correct Answer:** B

**Explanation:** An API gateway is like a receptionist who sends each visitor to the right little office. An application-layer control can interpret a request's structure and operation. Its visibility depends on the supported protocol and where any traffic encryption terminates.

---

## Q43
**Question:** Firewalls can detect attack traffic by using all these methods except ________.

A. Known past behavior in the environment
B. Identity of the malicious user
C. Point of origination
D. Signature matching

**Correct Answer:** B

**Explanation:** A firewall sees where traffic is from and what it looks like, but not the name of the bad person. An application-layer control can interpret a request's structure and operation. Its visibility depends on the supported protocol and where any traffic encryption terminates.

---

## Q44
**Question:** TLS provides ________ and ________ for communications.

A. Privacy, security
B. Security, optimization
C. Privacy, integrity
D. Enhancement, privacy

**Correct Answer:** C

**Explanation:** TLS hides messages (privacy) and makes sure nobody changed them (integrity). Transport encryption protects a connection between its endpoints. Data can be exposed again after it reaches an endpoint unless separate controls protect it there.

---

## Q45
**Question:** TLS uses a new ________ for each secure connection.

A. Symmetric key
B. Asymmetric key
C. Public-private key pair
D. Inverse comparison

**Correct Answer:** A

**Explanation:** Each new chat gets a fresh shared secret key, so stealing an old one doesn't help. Transport encryption protects a connection between its endpoints. Data can be exposed again after it reaches an endpoint unless separate controls protect it there.

---

## Q46
**Question:** A virtual private network is used to protect data in transit by ________.

A. Securing each end of a client-server connection
B. Creating an encrypted tunnel between two endpoints
C. Encrypting databases
D. Restricting key access to only eight parties

**Correct Answer:** B

**Explanation:** A VPN is a secret tunnel: whatever goes through it can't be seen from outside. Transport encryption protects a connection between its endpoints. Data can be exposed again after it reaches an endpoint unless separate controls protect it there.

---

## Q47
**Question:** The process of tokenization can be most likened to ________.

A. Taking a ticket at the sandwich shop and waiting to be called
B. Giving your car to a valet and getting a ticket in return
C. Buying a ticket to see a movie
D. Being issued a ticket by a traffic cop

**Correct Answer:** B

**Explanation:** You hand over your valuable car and get a worthless ticket. Only the valet can match the ticket to the car. A token substitutes for the sensitive value. Masking changes what a user or test system sees; preserving format can allow an application to function with reduced exposure.

---

## Q48
**Question:** Typically, masking data is a way to ________.

A. Obscure data content while retaining format
B. Obscure data format while retaining content
C. Secure data content by obscuring access credentials
D. Secure data content by obscuring access permissions

**Correct Answer:** A

**Explanation:** Masking hides the real thing but keeps the shape, like showing ****1234 for a card. A token substitutes for the sensitive value. Masking changes what a user or test system sees; preserving format can allow an application to function with reduced exposure.

---

## Q49
**Question:** Sandboxing can often be used for ________.

A. Optimizing the production environment by moving processes that are not frequently used into the sandbox
B. Allowing secure remote access for users who need resources in the cloud environment
C. Running malware for analysis purposes
D. Creating secure subnets of the production environment

**Correct Answer:** C

**Explanation:** A sandbox is a safe box where a bad bug can wriggle and be studied without escaping. An isolated execution environment limits interaction with the surrounding system. Its network access, credentials, and available data still need deliberate restrictions.

---

## Q50
**Question:** Sandboxing can often be used for ________.

A. Testing user awareness and training
B. Testing security response capabilities
C. Testing software before putting it into production
D. Testing regulatory response to new configurations and modifications

**Correct Answer:** C

**Explanation:** Try new software in the sandbox first, so it can't break real things. An isolated execution environment limits interaction with the surrounding system. Its network access, credentials, and available data still need deliberate restrictions.

---

## Q51
**Question:** Application virtualization can typically be used for ________.

A. Running an application in a non-native environment
B. Installing updates to a system’s OS
C. Preventing escalation of privilege by untrusted users
D. Enhancing performance of systems

**Correct Answer:** A

**Explanation:** It lets an app run somewhere it wasn't made for, like wearing a space suit underwater. An isolated execution environment limits interaction with the surrounding system. Its network access, credentials, and available data still need deliberate restrictions.

---

## Q52
**Question:** Application virtualization can typically be used for ________.

A. Denying access to untrusted users
B. Detecting and mitigating DDoS attacks
C. Replacing encryption as a necessary control
D. Running an application on an endpoint without installing it

**Correct Answer:** D

**Explanation:** You can use the app without putting it on your computer, like watching a movie without owning the disc. An isolated execution environment limits interaction with the surrounding system. Its network access, credentials, and available data still need deliberate restrictions.

---

## Q53
**Question:** Any organization that complies with ISO 27034 will have a maximum of ________ ONF(s).

A. 0
B. 1
C. 5
D. 25

**Correct Answer:** B

**Explanation:** One organization, one big rulebook: just one ONF. The organizational normative framework establishes common application security rules. An application normative framework selects and adapts those rules for one application.

---

## Q54
**Question:** Under ISO 27034, every application within a given organization will have an attendant set of controls assigned to it; the controls for a given application are listed in the ________.

A. ONF
B. ANF
C. TTF
D. FTP

**Correct Answer:** B

**Explanation:** The ANF is the app's own card listing its safety controls. The organizational normative framework establishes common application security rules. An application normative framework selects and adapts those rules for one application.

---

## Q55
**Question:** Static application security testing (SAST) is usually considered a ________ form of testing.

A. White-box
B. Black-box
C. Gray-box
D. Parched field

**Correct Answer:** A

**Explanation:** White-box means you can see inside. SAST reads the code itself. Static analysis inspects an artifact such as source code. Dynamic analysis interacts with running software and can observe failures that depend on configuration or runtime state.

---

## Q56
**Question:** SAST examines ________.

A. Software outcomes
B. User performance
C. System durability
D. Source code

**Correct Answer:** D

**Explanation:** SAST examines source code, like a teacher checking your written work before you read it aloud. Static analysis inspects an artifact such as source code. Dynamic analysis interacts with running software and can observe failures that depend on configuration or runtime state.

---

## Q57
**Question:** Dynamic application security testing (DAST) is usually considered a ________ form of testing.

A. White-box
B. Black-box
C. Gray-box
D. Parched field

**Correct Answer:** B

**Explanation:** Black-box means you can't see inside. DAST only tries buttons and watches what happens. Static analysis inspects an artifact such as source code. Dynamic analysis interacts with running software and can observe failures that depend on configuration or runtime state.

---

## Q58
**Question:** DAST checks software functionality in ________.

A. The production environment
B. A runtime state
C. The cloud
D. An IaaS configuration

**Correct Answer:** B

**Explanation:** Runtime means while it's running, like testing a bike by riding it. Static analysis inspects an artifact such as source code. Dynamic analysis interacts with running software and can observe failures that depend on configuration or runtime state.

---

## Q59
**Question:** Vulnerability scans are dependent on ________ in order to function.

A. Privileged access
B. Vulnerability signatures
C. Malware libraries
D. Forensic analysis

**Correct Answer:** B

**Explanation:** Scanners look for known bad patterns, like matching wanted posters. Signature-based scanning looks for recognized patterns and can miss unfamiliar flaws. Exercise expected and unexpected inputs to complement the findings of automated scans.

---

## Q60
**Question:** Due to their reliance on vulnerability signatures, vulnerability scanners will not detect ________.

A. User error
B. Improper control selection
C. Cloud vulnerabilities
D. Unknown vulnerabilities

**Correct Answer:** D

**Explanation:** If nobody has made a wanted poster yet, the scanner doesn't know the crook. Signature-based scanning looks for recognized patterns and can miss unfamiliar flaws. Exercise expected and unexpected inputs to complement the findings of automated scans.

---

## Q61
**Question:** Penetration testing is a(n) ________ form of security assessment.

A. Active
B. Comprehensive
C. Total
D. Inexpensive

**Correct Answer:** A

**Explanation:** Pen testing really tries to break in, rather than only looking. That's active. Signature-based scanning looks for recognized patterns and can miss unfamiliar flaws. Exercise expected and unexpected inputs to complement the findings of automated scans.

---

## Q62
**Question:** Dynamic software security testing should include ________.

A. Source code review
B. User training
C. Penetration testing
D. Known bad data

**Correct Answer:** D

**Explanation:** Give it bad input on purpose, like pouring sand in a toy, to see if it breaks. Signature-based scanning looks for recognized patterns and can miss unfamiliar flaws. Exercise expected and unexpected inputs to complement the findings of automated scans.

---

## Q63
**Question:** According to OWASP recommendations, active software security testing should include all of the following except ________.

A. Information gathering
B. User surveys
C. Configuration and deployment management testing
D. Identity management testing

**Correct Answer:** B

**Explanation:** Asking users' opinions doesn't test security. The others are on OWASP's list. Static analysis examines code without executing it. Dynamic analysis observes a running application; coverage measurements show which code or paths tests exercised.

---

## Q64
**Question:** According to OWASP recommendations, active software security testing should include all of the following except ________.

A. Authentication testing
B. Authorization testing
C. Session management testing
D. Privacy review testing

**Correct Answer:** D

**Explanation:** Privacy review isn't one of OWASP's testing groups; login, permission and session tests are. Static analysis examines code without executing it. Dynamic analysis observes a running application; coverage measurements show which code or paths tests exercised.

---

## Q65
**Question:** According to OWASP recommendations, active software security testing should include all of the following except ________.

A. Session initiation testing
B. Input validation testing
C. Testing for error handling
D. Testing for weak cryptography

**Correct Answer:** A

**Explanation:** "Session initiation" isn't in the list; OWASP has session management instead. Static analysis examines code without executing it. Dynamic analysis observes a running application; coverage measurements show which code or paths tests exercised.

---

## Q66
**Question:** According to OWASP recommendations, active software security testing should include all of the following except ________.

A. Business logic testing
B. Client-side testing
C. Intuition testing
D. Information gathering

**Correct Answer:** C

**Explanation:** There's no "intuition testing." Tests use evidence, not feelings. Static analysis examines code without executing it. Dynamic analysis observes a running application; coverage measurements show which code or paths tests exercised.

---

## Q67
**Question:** Static software security testing typically uses ________ as a measure of how thorough the testing was.

A. Number of testers
B. Flaws detected
C. Code coverage
D. Malware hits

**Correct Answer:** C

**Explanation:** Code coverage is how much of the code was read, like how many pages of a book you read. Executing a line demonstrates that it was reached. Exercising alternative branches or paths provides different evidence; neither measurement alone proves correct behavior.

---

## Q68
**Question:** Dynamic software security testing typically uses ________ as a measure of how thorough the testing was.

A. User coverage
B. Code coverage
C. Path coverage
D. Total coverage

**Correct Answer:** C

**Explanation:** Path coverage is how many different routes through the program were tried, like paths in a maze. Executing a line demonstrates that it was reached. Exercising alternative branches or paths provides different evidence; neither measurement alone proves correct behavior.

---

## Q69
**Question:** Software security testing should involve both known good and known bad data in order to simulate both ________ and ________.

A. Managers, users
B. Regulators, users
C. Vendors, users
D. Users, attackers

**Correct Answer:** D

**Explanation:** Good data acts like normal users and bad data acts like attackers. Executing a line demonstrates that it was reached. Exercising alternative branches or paths provides different evidence; neither measurement alone proves correct behavior.

---

## Q70
**Question:** Training programs should be tracked and monitored in order to fulfill both ________ and ________ requirements. Choose the best response.

A. Business, security
B. Regulatory, legal
C. User, managerial
D. Vendor, supplier

**Correct Answer:** B

**Explanation:** Keeping records proves to the law and its inspectors that people were trained.

**⚠️ Less certain:** Business/security (A) is arguable; the wording is vague.

---

## Q71
**Question:** Training is typically for ________.

A. All personnel
B. Specific personnel
C. Management personnel
D. HR personnel

**Correct Answer:** B

**Explanation:** Training teaches a skill to those who need it, like piano lessons for piano players. Role-specific training teaches a person how to perform a task securely. Awareness material helps a broader audience recognize when a security decision or escalation is needed.

---

## Q72
**Question:** Awareness training is typically for ________.

A. All personnel
B. Specific personnel
C. Management personnel
D. HR personnel

**Correct Answer:** A

**Explanation:** Awareness is for everyone, like a fire safety poster. Role-specific training teaches a person how to perform a task securely. Awareness material helps a broader audience recognize when a security decision or escalation is needed.

---

## Q73
**Question:** Why is cloud security training particularly important for software developers?

A. Software developers are the mainstay of every cloud environment.
B. You can’t have a cloud environment without software developers.
C. Security controls cannot be added to software after the fact and must be included from the very first steps of software development.
D. Most modern software developers don’t understand how the code underlying the libraries they use actually works.

**Correct Answer:** D

**Explanation:** Builders use ready-made blocks without knowing what's inside, so training helps.

**⚠️ Less certain:** C is arguable and the book may prefer it, but "cannot be added later" is literally untrue.

---

## Q74
**Question:** Software developers should receive cloud-specific training that highlights the specific challenges involved with having a production environment that operates in the cloud. One of these challenges is ________.

A. The massive additional hacking threat, especially from foreign sources
B. The prevalent use of encryption in all data life cycle phases
C. Drastic increase of risk due to DDoS attacks
D. Additional regulatory mandates

**Correct Answer:** B

**Explanation:** In the cloud, data is locked nearly all the time, so builders must learn to handle locked data. Role-specific training teaches a person how to perform a task securely. Awareness material helps a broader audience recognize when a security decision or escalation is needed.

---

## Q75
**Question:** Software developers should receive cloud-specific training that highlights the specific challenges involved with having a production environment that operates in the cloud. One of these challenges is ________.

A. Lack of management oversight
B. Additional workload in creating governance for two environments (the cloud data center and client devices)
C. Increased threat of malware
D. The need for process isolation

**Correct Answer:** D

**Explanation:** Because programs share machines with strangers, they must be kept apart. Role-specific training teaches a person how to perform a task securely. Awareness material helps a broader audience recognize when a security decision or escalation is needed.

---

## Q76
**Question:** Which security technique is most preferable when creating a limited functionality for customer service personnel to review account data related to sales made to your clientele?

A. Anonymization
B. Masking
C. Encryption
D. Training

**Correct Answer:** B

**Explanation:** Show the helper only a covered version, such as the last four digits. They can still help without seeing everything. Masking obscures sensitive values while preserving enough structure for a specific use. For testing, confirm that the replacement values still exercise realistic validation rules.

---

## Q77
**Question:** At which phase of the software development life cycle (SDLC) is user involvement most crucial?

A. Define
B. Design
C. Develop
D. Test

**Correct Answer:** A

**Explanation:** At Define you learn what users want. If you get that wrong, everything after is wrong. During requirements definition, stakeholders clarify what the application must accomplish and what constraints apply. Those requirements later become criteria for design and acceptance.

---

## Q78
**Question:** At which phase of the SDLC should security personnel first be involved?

A. Define
B. Design
C. Develop
D. Test

**Correct Answer:** A

**Explanation:** Invite the safety people at the very beginning, like planning exits before building the house. During requirements definition, stakeholders clarify what the application must accomplish and what constraints apply. Those requirements later become criteria for design and acceptance.

---

## Q79
**Question:** At which phase of the SDLC is it probably most useful to involve third-party personnel?

A. Define
B. Design
C. Develop
D. Test

**Correct Answer:** D

**Explanation:** Someone else should check your homework. Outside testers see mistakes you miss. Users help define acceptable behavior, developers implement it, and independent tests provide evidence about the result. Involve security early enough to influence the design.

---

## Q80
**Question:** In SDLC implementations that include a Secure Operations phase, which of the following security techniques/tools are implemented during that phase?

A. Vulnerability assessments and penetration testing
B. Performance testing and security control validation
C. Requirements fulfillment testing
D. Threat modeling and secure design review

**Correct Answer:** A

**Explanation:** Once it's running, keep checking for holes by scanning and testing. Users help define acceptable behavior, developers implement it, and independent tests provide evidence about the result. Involve security early enough to influence the design.

---

## Q81
**Question:** A cloud environment that lacks security controls is vulnerable to exploitation, data loss, and interruptions. Conversely, excessive use of security controls ________.

A. Can lead to data breaches
B. Causes electromagnetic interference
C. Will affect quality of service
D. Can cause regulatory noncompliance

**Correct Answer:** C

**Explanation:** Security controls consume resources and can add latency. For example, inspecting every application request takes processing time. Measure the resulting response time against the service target when deciding how much inspection to deploy.

---

## Q82
**Question:** A cloud environment that lacks security controls is vulnerable to exploitation, data loss, and interruptions. Conversely, excessive use of security controls ________.

A. Can lead to DDoS
B. Allows malware infections
C. Increases the risk of adverse environmental effects
D. Is an unnecessary expense

**Correct Answer:** D

**Explanation:** Buying ten locks for one little box is a waste of money. Evaluate a proposed control against the actual workflow. A control that blocks approved work can introduce downtime or encourage users to adopt unmonitored alternatives.

---

## Q83
**Question:** A cloud environment that lacks security controls is vulnerable to exploitation, data loss, and interruptions. Conversely, excessive use of security controls ________.

A. Can lead to customer dissatisfaction
B. Is a risk to health and human safety
C. Brings down the organization’s stock price
D. Negates the need for insurance

**Correct Answer:** A

**Explanation:** If customers must solve five puzzles to enter, they'll get upset. Evaluate a proposed control against the actual workflow. A control that blocks approved work can introduce downtime or encourage users to adopt unmonitored alternatives.

---

## Q84
**Question:** You are the security manager for an online retail sales company with 100 employees and a production environment hosted in a PaaS model with a major cloud provider. Your company policies have allowed for a bring your own device (BYOD) workforce that work equally from the company offices and their own homes or other locations. The policies also dictate which APIs can be utilized to access and manipulate company data and the process for getting an API added to the list of approved programs. You conduct an approved scan of the company data set in the cloud, with the provider’s permission. This allows you to catalog all APIs that have accessed and manipulated company data through authorized user accounts in the last month. The scan reveals that 300 different APIs were used by authorized personnel. Of these, 30 had been approved by the company and were on the list. Of the following, what is the most reasonable immediate action?

A. Delete accounts of all users who had utilized unapproved APIs to access company data.
B. Suspend access for all users who had utilized unapproved APIs to access company data.
C. Block all unapproved APIs from accessing company data.
D. Notify whomever you report to in the company hierarchy, and suggest bringing the matter to the attention of senior management immediately.

**Correct Answer:** D

**Explanation:** First tell your bosses. Breaking people's tools suddenly could stop the whole company. Before changing a BYOD policy, establish what data the devices handle and how employees actually use them. That evidence helps match the control to the risk and avoid disrupting legitimate work.

---

## Q85
**Question:** You are the security manager for an online retail sales company with 100 employees and a production environment hosted in a PaaS model with a major cloud provider. Your company policies have allowed for a BYOD workforce that work equally from the company offices and their own homes or other locations. The policies also dictate which APIs can be utilized to access and manipulate company data and the process for getting an API added to the list of approved programs. You conduct an approved scan of the company data set in the cloud, with the provider’s permission. This allows you to catalog all APIs that have accessed and manipulated company data through authorized user accounts in the last month. The scan reveals that 300 different APIs were used by authorized personnel. Of these, 30 had been approved by the company and were on the list. You’ve brought the matter to the attention of the CEO, who understands the issue and asks for your recommendation. What is probably the best suggestion?

A. Gather more data about how users are utilizing the APIs and for what purposes.
B. Delete accounts of all users who had utilized unapproved APIs to access company data.
C. Suspend access for all users who had utilized unapproved APIs to access company data.
D. Block all unapproved APIs from accessing company data.

**Correct Answer:** A

**Explanation:** Ask why before acting. Learn what people do and why they need these tools. Before changing a BYOD policy, establish what data the devices handle and how employees actually use them. That evidence helps match the control to the risk and avoid disrupting legitimate work.

---

## Q86
**Question:** You are the security manager for an online retail sales company with 100 employees and a production environment hosted in a PaaS model with a major cloud provider. Your company policies have allowed for a BYOD workforce that work equally from the company offices and their own homes or other locations. The policies also dictate which APIs can be utilized to access and manipulate company data and the process for getting an API added to the list of approved programs. You conduct an approved scan of the company data set in the cloud, with the provider’s permission. This allows you to catalog all APIs that have accessed and manipulated company data through authorized user accounts in the last month. The scan reveals that 300 different APIs were used by authorized personnel. Of these, 30 had been approved by the company and were on the list. Upon performing an information-gathering investigation at the behest of the CEO, you determine that these APIs increased productivity 387 percent over the period since they were adopted, at a cost that is negligible compared to shepherding even one API through the company’s current approval process. What is your suggestion on how to handle the situation?

A. Retroactively put all the APIs currently in use through the formal approval process, and require that all future APIs users want to install also get approved.
B. Have the CEO waive formal approval processing for all APIs currently in use, granting them approval, but require all future APIs be approved through that process.
C. Punish all employees who have installed or used any of the rogue APIs for violating company policy.
D. Change the policy.

**Correct Answer:** D

**Explanation:** The rule is slower and worse than what people do, so it's the rule that should be changed. Before changing a BYOD policy, establish what data the devices handle and how employees actually use them. That evidence helps match the control to the risk and avoid disrupting legitimate work.

---

## Q87
**Question:** You are the security manager for an online retail sales company with 100 employees and a production environment hosted in a PaaS model with a major cloud provider. Your company policies have allowed for a BYOD workforce that work equally from the company offices and their own homes or other locations. The policies also dictate which APIs can be utilized to access and manipulate company data, and the process for getting an API added to the list of approved programs. After finding that users were routinely violating the API approval process but that the result of their violation was a massive increase in productivity and no appreciable increase in company expense, the CEO changed the company policies to allow users to select APIs with which to access and manipulate company data. As a subject matter expert, what should you also recommend to the CEO?

A. Reward the users who committed the infractions, for aiding the company even when they were violating the policy.
B. Replace all the personnel that violated the policy, and have the new personnel use the new policy from their start of hire.
C. Restrict user access to possible APIs.
D. Augment the current set of security controls used by the company in order to offset risks posed by the anticipated use of even more APIs from unknown sources.

**Correct Answer:** D

**Explanation:** If more doors are allowed, add more guards. Strengthen the controls for the new risk. Before changing a BYOD policy, establish what data the devices handle and how employees actually use them. That evidence helps match the control to the risk and avoid disrupting legitimate work.

---

## Q88
**Question:** You are the security manager for an online retail sales company with 100 employees and a production environment hosted in a PaaS model with a major cloud provider. Your company policies have allowed for a BYOD workforce that work equally from the company offices and their own homes or other locations. The policies also allow users to select which APIs they install and use on their own devices in order to access and manipulate company data. Of the following, what is a security control you’d like to implement to offset the risk(s) incurred by this practice?

A. Encrypt all routers between mobile users and the cloud.
B. Use additional anti-malware detection capabilities on both user devices and the environment to which they connect.
C. Implement strong multifactor authentication on all user-owned devices.
D. Employ regular performance monitoring in the cloud environment to ensure that the cloud provider is meeting the SLA targets.

**Correct Answer:** B

**Explanation:** Unknown tools may carry germs, so scan both the devices and the place they connect to. Before changing a BYOD policy, establish what data the devices handle and how employees actually use them. That evidence helps match the control to the risk and avoid disrupting legitimate work.

---

## Q89
**Question:** You are the security manager for an online retail sales company with 100 employees and a production environment hosted in a PaaS model with a major cloud provider. Your company policies have allowed for a BYOD workforce that work equally from the company offices and their own homes or other locations. The policies also allow users to select which APIs they install and use on their own devices in order to access and manipulate company data. Of the following, what is a security control you’d like to implement to offset the risk(s) incurred by this practice?

A. Regular and widespread integrity checks on sampled data throughout the managed environment
B. More extensive and granular background checks on all employees, particularly new hires
C. Inclusion of references to all applicable regulations in the policy documents
D. Increased enforcement of separation of duties for all workflows

**Correct Answer:** A

**Explanation:** Strange tools may change data wrongly, so regularly check that data is still correct.

**⚠️ Less certain:** Separation of duties helps too, but A targets this risk directly.

---

## Q90
**Question:** You are the security manager for an online retail sales company with 100 employees and a production environment hosted in a PaaS model with a major cloud provider. Your company policies have allowed for a BYOD workforce that work equally from the company offices and their own homes or other locations. The policies also allow users to select which APIs they install and use on their own devices in order to access and manipulate company data. Of the following, what is a security control you’d like to implement to offset the risk(s) incurred by this practice?

A. Enact secure connections between the user devices and the cloud environment using end-to-end encryption.
B. Enact secure connections between the user devices and the cloud environment using link encryption.
C. Employ additional user training.
D. Tunnel all connections with a VPN.

**Correct Answer:** C

**Explanation:** Teach users how to choose and use tools safely, since they're the ones choosing.

**⚠️ Less certain:** Encryption (A) is arguable, but it doesn't fix bad APIs on devices.

---

## Q91
**Question:** Users in your organization have been leveraging APIs for enhancing their productivity in the cloud environment. In order to ensure that you are securing API access to the production environment, you should deploy ________ and ________.

A. SSL and message-level cryptography
B. TLS and message-level cryptography
C. SSL and whole drive encryption
D. TLS and whole drive encryption

**Correct Answer:** B

**Explanation:** TLS protects the road and message-level encryption protects the letter. SSL is old and broken. Identify the asset and the unwanted action first. For example, unauthorized privilege gain needs an access control, while reconstructing actions later needs attributable event records.

---

## Q92
**Question:** We implement IAM in order to control access between subjects and objects. What is the ultimate purpose of this effort?

A. Identification. Determine who the specific, individual subjects are.
B. Authentication. Verify and validate any identification assertions.
C. Authorization. Grant subjects permissions to objects once they’ve been authenticated.
D. Accountability. Be able to reconstruct a narrative of who accessed what.

**Correct Answer:** D

**Explanation:** All of this is done so that later we can say who did what. That's accountability. Identify the asset and the unwanted action first. For example, unauthorized privilege gain needs an access control, while reconstructing actions later needs attributable event records.

---

## Q93
**Question:** ________ is perhaps the main external factor driving IAM efforts.

A. Regulation
B. Business need
C. The evolving threat landscape
D. Monetary value

**Correct Answer:** A

**Explanation:** From outside, laws are the main thing making companies control access. Identify the asset and the unwanted action first. For example, unauthorized privilege gain needs an access control, while reconstructing actions later needs attributable event records.

---

## Q94
**Question:** Whether in a cloud or legacy environment, it is important to implement both ________ and ________ access controls.

A. Internal and managed
B. Provider and customer
C. Physical and logical
D. Administrative and technical

**Correct Answer:** C

**Explanation:** Guard both real doors (physical) and computer doors (logical). Identify the asset and the unwanted action first. For example, unauthorized privilege gain needs an access control, while reconstructing actions later needs attributable event records.

---

## Q95
**Question:** Access to specific data sets should be granted by ________.

A. The data subjects
B. The data owners
C. The data processors
D. The data regulators

**Correct Answer:** B

**Explanation:** The data owner determines who has a business need to access a dataset. An administrator can implement that decision by assigning permissions, and the owner can review those assignments when roles change.

---

## Q96
**Question:** Access should be granted based on all of the following except ________.

A. Policy
B. Business needs
C. Performance
D. Acceptable risk

**Correct Answer:** C

**Explanation:** How fast a person or machine is doesn't earn access. Rules, need and safe risk do. Identify the asset and the unwanted action first. For example, unauthorized privilege gain needs an access control, while reconstructing actions later needs attributable event records.

---

## Q97
**Question:** Federation allows ________ across organizations.

A. Role replication
B. Encryption
C. Policy
D. Access

**Correct Answer:** D

**Explanation:** Federation lets you use your one login to access things at other organizations. Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q98
**Question:** Federation should be ________ to the users.

A. Hostile
B. Proportional
C. Transparent
D. Expensive

**Correct Answer:** C

**Explanation:** Transparent means users don't notice it, like clean glass. Authentication establishes an identity, and authorization evaluates the requested action. A federated login or a second factor strengthens identity assurance but does not grant every permission.

---

## Q99
**Question:** A web application firewall (WAF) understands which protocol(s)?

A. All protocols that use the Internet as a medium
B. TLS
C. HTTP
D. FTP

**Correct Answer:** C

**Explanation:** A WAF understands HTTP, the language of websites. HTTP defines application messages such as requests with methods, paths, and headers. Inspecting those fields requires more protocol knowledge than filtering only on a port number.

---

## Q100
**Question:** Web application firewalls and database activity monitors function at levels ________ and ________ of the OSI model, respectively.

A. 1 and 7
B. 7 and 1
C. 7 and 7
D. 3 and 4

**Correct Answer:** C

**Explanation:** Both work at layer 7, the top layer, where apps talk. An application-layer control can interpret a request's structure and operation. Its visibility depends on the supported protocol and where any traffic encryption terminates.

---

## Q101
**Question:** What can tokenization be used for?

A. Encryption
B. Compliance with PCI DSS
C. Enhancing the user experience
D. Giving management oversight to e-commerce functions

**Correct Answer:** B

**Explanation:** Swapping card numbers for tokens helps follow card rules (PCI DSS). A token substitutes for the sensitive value. Masking changes what a user or test system sees; preserving format can allow an application to function with reduced exposure.

---

## Q102
**Question:** Merchants who accept credit card payments can avoid some of the compliance burden for PCI DSS by outsourcing the tokenization function to ________.

A. A third party
B. The data owner
C. The data subject
D. The PCI Security Standards Council

**Correct Answer:** A

**Explanation:** If a trusted helper holds the real card numbers, you have fewer to protect. A token substitutes for the sensitive value. Masking changes what a user or test system sees; preserving format can allow an application to function with reduced exposure.

---

## Q103
**Question:** Which of the following is an example of useful and sufficient data masking of the string “CCSP”?

A. XCSP
B. PSCC
C. TtLp
D. 3X91

**Correct Answer:** C

**Explanation:** It keeps the same shape, four letters, but shows none of the original. The first two choices give clues and the last adds numbers. A token substitutes for the sensitive value. Masking changes what a user or test system sees; preserving format can allow an application to function with reduced exposure.

---

## Q104
**Question:** A cloud-based sandbox should not be used for ________.

A. Application interoperability testing
B. Processing sensitive data
C. Application security testing
D. Malware analysis

**Correct Answer:** B

**Explanation:** A sandbox is for playing and testing, so don't bring the family jewels there. An isolated execution environment limits interaction with the surrounding system. Its network access, credentials, and available data still need deliberate restrictions.

---

## Q105
**Question:** Which of the following should occur at each stage of the SDLC?

A. Added functionality
B. Management review
C. Verification and validation
D. Repurposing of any newly developed components

**Correct Answer:** C

**Explanation:** At each step ask "did we build it right?" and "is it the right thing?" Early requirements define what must be protected and how success will be tested. A measurable requirement can be checked again before release and during operation.

---

## Q106
**Question:** Software that includes security elements from the outset of the SDLC process will be ________.

A. More secure in deployment
B. Less secure in deployment
C. More likely to malfunction
D. Less likely to malfunction

**Correct Answer:** A

**Explanation:** Putting seat belts in while building the car makes it safer than tying them on later. Early requirements define what must be protected and how success will be tested. A measurable requirement can be checked again before release and during operation.

---

## Q107
**Question:** Software that includes security elements from the outset of the SDLC process will ________.

A. Be less expensive to operate securely in the production environment
B. Be more expensive to operate securely in the production environment
C. Not be interoperable with other software and systems in the production environment
D. Have a greater likelihood of interoperability with other software and systems in the production environment

**Correct Answer:** A

**Explanation:** Safety built in from the start is cheaper than fixing things later. Early requirements define what must be protected and how success will be tested. A measurable requirement can be checked again before release and during operation.

---

## Q108
**Question:** The inclusion of security controls in the software design process is dictated by ________.

A. NIST 800-37
B. AICPA
C. ISO 27034
D. HIPAA

**Correct Answer:** C

**Explanation:** ISO 27034 is the standard about building security into applications. The organizational normative framework establishes common application security rules. An application normative framework selects and adapts those rules for one application.

---

## Q109
**Question:** Software development should be perceived as ________.

A. Including all members of the organization
B. The paramount goal of the organization
C. The greatest risk to the organization
D. A life cycle

**Correct Answer:** D

**Explanation:** Software is born, used, cared for and retired. That's a life cycle. Early requirements define what must be protected and how success will be tested. A measurable requirement can be checked again before release and during operation.

---

## Q110
**Question:** Dynamic testing of software is perhaps most useful for ________.

A. Simulating negative test cases
B. Finding errors in the source code
C. Determining the effect of social engineering
D. Penetration tests

**Correct Answer:** A

**Explanation:** While it runs, you can do naughty things to it and see how it reacts.

**⚠️ Less certain:** Pen testing (D) also fits in practice; the wording is debatable.

---

## Q111
**Question:** The employment of users in dynamic software testing should best be augmented by ________.

A. Having the developers review the code
B. Having the developers perform dynamic testing
C. Using automated agents to perform dynamic testing
D. Social engineering

**Correct Answer:** C

**Explanation:** Robots can press more buttons, faster than people. They help users find more problems. Static analysis examines code without executing it. Dynamic analysis observes a running application; coverage measurements show which code or paths tests exercised.

---

## Q112
**Question:** Why do developers have an inherent conflict of interest in testing software they’ve created?

A. They are notoriously bad, as a group, at testing.
B. They work for the same department as the testing personnel.
C. They have a vested interest in having the software perform well.
D. They are never trained on testing procedures.

**Correct Answer:** C

**Explanation:** You want your own drawing to win. It's hard to judge your own work fairly. Static analysis examines code without executing it. Dynamic analysis observes a running application; coverage measurements show which code or paths tests exercised.

---
