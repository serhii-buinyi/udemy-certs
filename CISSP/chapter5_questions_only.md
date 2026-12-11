# Chapter 5: Identity and Access Management (Domain 5) — Questions

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition", Chapter 5.

---

## Q1
Which of the following is best described as an access control model that focuses on subjects and identifies the objects that each subject can access?

A. An access control list
B. An implicit denial list
C. A capability table
D. A rights management matrix

---

## Q2
Jim's organization-wide implementation of IDaaS offers broad support for cloud-based applications. Jim's company does not have in-house identity management staff and does not use centralized identity services. Instead, they rely upon Active Directory for AAA services. Which of the following options should Jim recommend to best handle the company's onsite identity needs?

A. Integrate onsite systems using OAuth.
B. Use an on-premises third-party identity service.
C. Integrate onsite systems using SAML.
D. Design an in-house solution to handle the organization's unique needs.

---

## Q3
Which of the following is not a weakness in Kerberos?

A. The KDC is a single point of failure.
B. Compromise of the KDC would allow attackers to impersonate any user.
C. Authentication information is not encrypted.
D. It is susceptible to password guessing.

---

## Q4
Voice pattern recognition is what type of authentication factor?

A. Something you know
B. Something you have
C. Something you are
D. Somewhere you are

---

## Q5
If Susan's organization requires her to log in with her username, a PIN, a password, and a retina scan, how many distinct authentication factor types has she used?

A. One
B. Two
C. Three
D. Four

---

## Q6
Which of the following items are not commonly associated with restricted interfaces?

A. Shells
B. Keyboards
C. Menus
D. Database views

---

## Q7
During a log review, Saria discovers a series of logs that show login failures, as shown here:

```
Jan 31 11:39:12 ip-10-0-0-2 sshd[29092]: Invalid user admin from remotehost passwd=orange
Jan 31 11:39:20 ip-10-0-0-2 sshd[29098]: Invalid user admin from remotehost passwd=Orang3
Jan 31 11:39:23 ip-10-0-0-2 sshd[29100]: Invalid user admin from remotehost passwd=Orange93
Jan 31 11:39:31 ip-10-0-0-2 sshd[29106]: Invalid user admin from remotehost passwd=Orangutan1
Jan 31 20:40:53 ip-10-0-0-254 sshd[30520]: Invalid user admin from remotehost passwd=Orangemonkey
```

What type of attack has Saria discovered?

A. A brute-force attack
B. A man-in-the-middle attack
C. A dictionary attack
D. A rainbow table attack

---

## Q8
Place the following steps in the order in which they occur during the Kerberos authentication process.

A. Client/server ticket generated
B. TGT generated
C. Client/TGS key generated
D. User accesses service
E. User provides authentication credentials

---

## Q9
What major issue often results from decentralized access control?

A. Access outages may occur.
B. Control is not consistent.
C. Control is too granular.
D. Training costs are high.

---

## Q10
Callback to a landline phone number is an example of what type of factor?

A. Something you know
B. Somewhere you are
C. Something you have
D. Something you are

---

## Q11
Kathleen needs to set up an Active Directory trust to allow authentication with an existing Kerberos K5 domain. What type of trust does she need to create?

A. A shortcut trust
B. A forest trust
C. An external trust
D. A realm trust

---

## Q12
Which of the following AAA protocols is the most commonly used?

A. TACACS
B. TACACS+
C. XTACACS
D. Super TACACS

---

## Q13
Which of the following is not a single sign-on implementation?

A. Kerberos
B. ADFS
C. CAS
D. RADIUS

---

## Q14 [SKIPPED - requires image: screenshot of Windows Task Manager Users tab with the "Send Message..." button grayed out]

---

## Q15
What type of access controls allow the owner of a file to grant other users access to it using an access control list?

A. Role based
B. Nondiscretionary
C. Rule based
D. Discretionary

---

## Q16
Alex's job requires him to see protected health information (PHI) to ensure proper treatment of patients. His access to their medical records does not provide access to patient addresses or billing information. What access control concept best describes this control?

A. Separation of duties
B. Constrained interfaces
C. Context-dependent control
D. Need to know

---

**Scenario for Q17-19:** Use your knowledge of the Kerberos logon process and the following diagram to answer questions 17–19. *(Diagram shows a client workstation sending username and password to the KDC at point A, the KDC responding to the client workstation at point B, and the client workstation accessing Services at point C.)*

---

## Q17 [SKIPPED - requires image: Kerberos logon process diagram showing points A, B, and C]

---

## Q18 [SKIPPED - requires image: Kerberos logon process diagram showing points A, B, and C]

---

## Q19
(Kerberos logon scenario) What tasks must the client perform before it can use the TGT?

A. It must generate a hash of the TGT and decrypt the symmetric key.
B. It must accept the TGT and decrypt the symmetric key.
C. It must decrypt the TGT and the symmetric key.
D. It must send a valid response using the symmetric key to the KDC and must install the TGT.

---

## Q20
Jacob is planning his organization's biometric authentication system and is considering retina scans. What concern may be raised about retina scans by others in his organization?

A. Retina scans can reveal information about medical conditions.
B. Retina scans are painful because they require a puff of air in the user's eye.
C. Retina scanners are the most expensive type of biometric device.
D. Retina scanners have a high false positive rate and will cause support issues.

---

## Q21
Mandatory Access Control is based on what type of model?

A. Discretionary
B. Group based
C. Lattice based
D. Rule based

---

## Q22
Which of the following is not a type of attack used against access controls?

A. Dictionary attack
B. Brute-force attack
C. Teardrop
D. Man-in-the-middle attack

---

## Q23
What is the best way to provide accountability for the use of identities?

A. Logging
B. Authorization
C. Digital signatures
D. Type 1 authentication

---

## Q24
Jim has worked in human relations, payroll, and customer service roles in his company over the past few years. What type of process should his company perform to ensure that he has appropriate rights?

A. Re-provisioning
B. Account review
C. Privilege creep
D. Account revocation

---

## Q25
Biba is what type of access control model?

A. MAC
B. DAC
C. Role BAC
D. ABAC

---

## Q26
Which of the following is a client/server protocol designed to allow network access servers to authenticate remote users by sending access request messages to a central server?

A. Kerberos
B. EAP
C. RADIUS
D. OAuth

---

## Q27
What type of access control is being used in the following permission listing:

```
Storage Device X
User1: Can read, write, list
User2: Can read, list
User3: Can read, write, list, delete
User4: Can list
```

A. Resource-based access controls
B. Role-based access controls
C. Mandatory access controls
D. Rule-based access controls

---

## Q28
Angela uses a sniffer to monitor traffic from a RADIUS server configured with default settings. What protocol should she monitor, and what traffic will she be able to read?

A. UDP, none. All RADIUS traffic is encrypted.
B. TCP, all traffic but the passwords, which are encrypted.
C. UDP, all traffic but the passwords, which are encrypted.
D. TCP, none. All RADIUS traffic is encrypted.

---

## Q29
Which of the following is not part of a Kerberos authentication system?

A. KDC
B. TGT
C. AS
D. TS

---

## Q30
When an application or system allows a logged-in user to perform specific actions, it is an example of what?

A. Roles
B. Group management
C. Logins
D. Authorization

---

## Q31
Alex has been employed by his company for more than a decade and has held a number of positions in the company. During an audit, it is discovered that he has access to shared folders and applications because of his former roles. What issue has Alex's company encountered?

A. Excessive provisioning
B. Unauthorized access
C. Privilege creep
D. Account review

---

## Q32
Which of the following is not a common threat to access control mechanisms?

A. Fake login pages
B. Phishing
C. Dictionary attacks
D. Man-in-the-middle attacks

---

## Q33
What term properly describes what occurs when two or more processes require access to the same resource and must complete their tasks in the proper order for normal function?

A. Collisions
B. Race conditions
C. Determinism
D. Out-of-order execution

---

## Q34
What type of access control scheme is shown in the following table?

| Highly Sensitive | Red | Blue | Green |
| --- | --- | --- | --- |
| Confidential | Purple | Orange | Yellow |
| Internal Use | Black | Gray | White |
| Public | Clear | Clear | Clear |

A. RBAC
B. DAC
C. MAC
D. TBAC

---

## Q35
Which of the following is not a valid LDAP DN (distinguished name)?

A. cn=ben+ou=sales
B. ou=example
C. cn=ben,ou=example;
D. ou=example,dc=example,dc=com+dc=org

---

## Q36
When a subject claims an identity, what process is occurring?

A. Login
B. Identification
C. Authorization
D. Token presentation

---

## Q37
Dogs, guards, and fences are all common examples of what type of control?

A. Detective
B. Recovery
C. Administrative
D. Physical

---

## Q38
Susan's organization is updating its password policy and wants to use the strongest possible passwords. What password requirement will have the highest impact in preventing brute-force attacks?

A. Change maximum age from 1 year to 180 days.
B. Increase the minimum password length from 8 characters to 16 characters.
C. Increase the password complexity so that at least three character classes (such as uppercase, lowercase, numbers, and symbols) are required.
D. Retain a password history of at least four passwords to prevent reuse.

---

## Q39
What is the stored sample of a biometric factor called?

A. A reference template
B. A token store
C. A biometric password
D. An enrollment artifact

---

## Q40
When might an organization using biometrics choose to allow a higher FRR instead of a higher FAR?

A. When security is more important than usability
B. When false rejection is not a concern due to data quality
C. When the CER of the system is not known
D. When the CER of the system is very high

---

## Q41
Susan is working to improve the strength of her organization's passwords by changing the password policy. The password system that she is using allows uppercase and lowercase letters as well as numbers but no other characters. How much additional complexity does adding a single character to the minimum length of passwords for her organization create?

A. 26 times more complex
B. 62 times more complex
C. 36 times more complex
D. 2^62 times more complex

---

## Q42
Which pair of the following factors is key for user acceptance of biometric identification systems?

A. The FAR
B. The throughput rate and the time required to enroll
C. The CER and the ERR
D. How often users must reenroll and the reference profile requirements

---

**Scenario for Q43-45:** Alex is in charge of SAML integration with a major third-party partner that provides a variety of business productivity services for his organization. The accompanying diagram shows the SAML flow between three parties — the Home Organization Identity Provider, the User's web browser, and the SAML Integrated Third-Party Service — in seven numbered steps: (1) the user attempts to access the application; (2) the third-party service redirects the browser to the SSO URL; (3) the browser accesses the SSO URL at the home organization; (4) the home organization authenticates the user and sends a SAML response; (5) the SAML response is sent to the browser; (6) the browser sends the SAML response to the third party; and (7) the SAML response is verified and the user is logged into the third-party application.

---

## Q43
(Alex's SAML integration scenario) Alex is concerned about eavesdropping on the SAML traffic and also wants to ensure that forged assertions will not be successful. What should he do to prevent these potential attacks?

A. Use SAML's secure mode to provide secure authentication.
B. Implement TLS using a strong cipher suite, which will protect against both types of attacks.
C. Implement TLS using a strong cipher suite and use digital signatures.
D. Implement TLS using a strong cipher suite and message hashing.

---

## Q44
(Alex's SAML integration scenario) If Alex's organization is one that is primarily made up of offsite, traveling users, what availability risk does integration of critical business applications to onsite authentication create, and how could he solve it?

A. Third-party integration may not be trustworthy; use SSL and digital signatures.
B. If the home organization is offline, traveling users won't be able to access third-party applications; implement a hybrid cloud/local authentication system.
C. Local users may not be properly redirected to the third-party services; implement a local gateway.
D. Browsers may not properly redirect; use host files to ensure that issues with redirects are resolved.

---

## Q45
(Alex's SAML integration scenario) What solution can best help address concerns about third parties that control SSO redirects as shown in step 2 in the diagram, where the third-party service redirects the browser to the SSO URL?

A. An awareness campaign about trusted third parties
B. TLS
C. Handling redirects at the local site
D. Implementing an IPS to capture SSO redirect attacks

---

## Q46
Susan has been asked to recommend whether her organization should use a MAC scheme or a DAC scheme. If flexibility and scalability are important requirements for implementing access controls, which scheme should she recommend and why?

A. MAC, because it provides greater scalability and flexibility because you can simply add more labels as needed
B. DAC, because allowing individual administrators to make choices about the objects they control provides scalability and flexibility
C. MAC, because compartmentalization is well suited to flexibility and adding compartments will allow it to scale well
D. DAC, because a central decision process allows quick responses and will provide scalability by reducing the number of decisions required and flexibility by moving those decisions to a central authority

---

## Q47
Which of the following tools is not typically used to verify that a provisioning process was followed in a way that ensures that the organization's security policy is being followed?

A. Log review
B. Manual review of permissions
C. Signature-based detection
D. Review the audit trail

---

## Q48
Lauren needs to send information about services she is provisioning to a third-party organization. What standards-based markup language should she choose to build the interface?

A. SAML
B. SOAP
C. SPML
D. XACML

---

## Q49
During a penetration test, Chris recovers a file containing hashed passwords for the system he is attempting to access. What type of attack is most likely to succeed against the hashed passwords?

A. A brute-force attack
B. A pass-the-hash attack
C. A rainbow table attack
D. A salt recovery attack

---

## Q50
Google's identity integration with a variety of organizations and applications across domains is an example of which of the following?

A. PKI
B. Federation
C. Single sign-on
D. Provisioning

---

## Q51
Lauren starts at her new job and finds that she has access to a variety of systems that she does not need to accomplish her job. What problem has she encountered?

A. Privilege creep
B. Rights collision
C. Least privilege
D. Excessive privileges

---

## Q52
When Chris verifies an individual's identity and adds a unique identifier like a user ID to an identity system, what process has occurred?

A. Identity proofing
B. Registration
C. Directory management
D. Session management

---

## Q53
Jim configures his LDAP client to connect to an LDAP directory server. According to the configuration guide, his client should connect to the server on port 636. What does this indicate to Jim about the configuration of the LDAP server?

A. It requires connections over SSL/TLS.
B. It supports only unencrypted connections.
C. It provides global catalog services.
D. It does not provide global catalog services.

---

## Q54
The X.500 standards cover what type of important identity systems?

A. Kerberos
B. Provisioning services
C. Biometric authentication systems
D. Directory services

---

## Q55
Microsoft's Active Directory Domain Services is based on which of the following technologies?

A. RADIUS
B. LDAP
C. SSO
D. PKI

---

## Q56
Lauren is responsible for building a banking website. She needs proof of the identity of the users who register for the site. How should she validate user identities?

A. Require users to create unique questions that only they will know.
B. Require new users to bring their driver's license or passport in person to the bank.
C. Use information that both the bank and the user have such as questions pulled from their credit report.
D. Call the user on their registered phone number to verify that they are who they claim to be.

---

## Q57
By default, in what format does OpenLDAP store the value of the userPassword attribute?

A. In the clear
B. Salted and hashed
C. MD5 hashed
D. Encrypted using AES256 encryption

---

## Q58
A new customer at a bank that uses fingerprint scanners to authenticate its users is surprised when he scans his fingerprint and is logged in to another customer's account. What type of biometric factor error occurred?

A. A registration error
B. A Type 1 error
C. A Type 2 error
D. A time of use, method of use error

---

## Q59
What type of access control is typically used by firewalls?

A. Discretionary access controls
B. Rule-based access controls
C. Task-based access control
D. Mandatory access controls

---

## Q60
When you input a user ID and password, you are performing what important identity and access management activity?

A. Authorization
B. Validation
C. Authentication
D. Login

---

## Q61
Kathleen works for a data center hosting facility that provides physical data center space for individuals and organizations. Until recently, each client was given a magnetic-strip-based keycard to access the section of the facility where their servers are located, and they were also given a key to access the cage or rack where their servers reside. In the past month, a number of servers have been stolen, but the logs for the passcards show only valid IDs. What is Kathleen's best option to make sure that the users of the passcards are who they are supposed to be?

A. Add a reader that requires a PIN for passcard users.
B. Add a camera system to the facility to observe who is accessing servers.
C. Add a biometric factor.
D. Replace the magnetic stripe keycards with smartcards.

---

## Q62
Which of the following is a ticket-based authentication protocol designed to provide secure communication?

A. RADIUS
B. OAuth
C. SAML
D. Kerberos

---

## Q63
What type of access control is composed of policies and procedures that support regulations, requirements, and the organization's own policies?

A. Corrective
B. Logical
C. Compensating
D. Administrative

---

## Q64
In a Kerberos environment, when a user needs to access a network resource, what is sent to the TGS?

A. A TGT
B. An AS
C. The SS
D. A session key

---

## Q65
Which objects and subjects have a label in a MAC model?

A. Objects and subjects that are classified as Confidential, Secret, or Top Secret have a label.
B. All objects have a label, and all subjects have a compartment.
C. All objects and subjects have a label.
D. All subjects have a label and all objects have a compartment.

---

**Scenario for Q66-68:** Chris is the identity architect for a growing e-commerce website that wants to leverage social identity. To do this, he and his team intend to allow users to use their existing Google accounts as their primary accounts when using the e-commerce site. This means that when a new user initially connects to the e-commerce platform, they are given the choice between using their Google account using OAuth 2.0 or creating a new account on the platform using their own email address and a password of their choice. The accompanying diagram shows an example authentication flow between the Client, the E-commerce Application Servers, and the Google Servers in six numbered steps: (1) an anti-forgery token is created; (2) user login and consent to data release; (3) the token is confirmed and an authorization code is sent back; (4) the code is exchanged for an access and ID token; (5) the token response is returned; and (6) the Google API is called using the token.

---

## Q66
(Chris's social identity scenario) When the e-commerce application creates an account for a Google user, where should that user's password be stored?

A. The password is stored in the e-commerce application's database.
B. The password is stored in memory on the e-commerce application's server.
C. The password is stored in Google's account management system.
D. The password is never stored; instead, a salted hash is stored in Google's account management system.

---

## Q67
(Chris's social identity scenario) Which system or systems is/are responsible for user authentication for Google users?

A. The e-commerce application.
B. Both the e-commerce application and Google servers.
C. Google servers.
D. The diagram does not provide enough information to determine this.

---

## Q68
(Chris's social identity scenario) What type of attack is the creation and exchange of state tokens intended to prevent?

A. XSS
B. CSRF
C. SQL injection
D. XACML

---

## Q69
Questions like "What is your pet's name?" are examples of what type of identity proofing?

A. Knowledge-based authentication
B. Dynamic knowledge-based authentication
C. Out-of-band identity proofing
D. A Type 3 authentication factor

---

## Q70
Lauren builds a table that includes assigned privileges, objects, and subjects to manage access control for the systems she is responsible for. Each time a subject attempts to access an object, the systems check the table to ensure that the subject has the appropriate rights to the objects. What type of access control system is Lauren using?

A. A capability table
B. An access control list
C. An access control matrix
D. A subject/object rights management system

---

## Q71
During a review of support incidents, Ben's organization discovered that password changes accounted for more than a quarter of its help desk's cases. Which of the following options would be most likely to decrease that number significantly?

A. Two-factor authentication
B. Biometric authentication
C. Self-service password reset
D. Passphrases

---

## Q72
Brian's large organization has used RADIUS for AAA services for its network devices for years and has recently become aware of security issues with the unencrypted information transferred during authentication. How should Brian implement encryption for RADIUS?

A. Use the built-in encryption in RADIUS.
B. Implement RADIUS over its native UDP using TLS for protection.
C. Implement RADIUS over TCP using TLS for protection.
D. Use an AES256 pre-shared cipher between devices.

---

## Q73
Jim wants to allow cloud-based applications to act on his behalf to access information from other sites. Which of the following tools can allow that?

A. Kerberos
B. OAuth
C. OpenID
D. LDAP

---

## Q74
Ben's organization has had an issue with unauthorized access to applications and workstations during the lunch hour when employees aren't at their desk. What are the best types of session management solutions for Ben to recommend to help prevent this type of access?

A. Use session IDs for all access and verify system IP addresses of all workstations.
B. Set session time-outs for applications and use password-protected screensavers with inactivity time-outs on workstations.
C. Use session IDs for all applications, and use password protected screensavers with inactivity time-outs on workstations.
D. Set session time-outs for applications and verify system IP addresses of all workstations.

---

## Q75
Match each of the numbered security controls listed with exactly one of the lettered categories shown. Choose the category that best describes each control. You may use each control category once, more than once, or not at all.

Controls:
1. Password
2. Account reviews
3. Badge readers
4. MFA
5. IDP

Categories:
A. Administrative
B. Technical
C. Physical

---

## Q76
The financial services company that Susan works for provides a web portal for its users. When users need to verify their identity, the company uses information from third-party sources to ask questions based on their past credit reports, such as "Which of the following streets did you live on in 2007?" What process is Susan's organization using?

A. Identity proofing
B. Password verification
C. Authenticating with Type 2 authentication factor
D. Out-of-band identity proofing

---

## Q77
The United States (U.S.) government CAC is an example of what form of Type 2 authentication factor?

A. A token
B. A biometric identifier
C. A smart card
D. A PIV

---

## Q78
What authentication technology can be paired with OAuth to perform identity verification and obtain user profile information using a RESTful API?

A. SAML
B. Shibboleth
C. OpenID Connect
D. Higgins

---

## Q79
Jim has Secret clearance and is accessing files that use a mandatory access control scheme to apply the Top Secret, Secret, Confidential, and Unclassified label scheme. What classification levels of data can he access, provided that he has a valid need-to-know?

A. Top Secret and Secret
B. Secret, Confidential, and Unclassified
C. Secret data only
D. Secret and Unclassified

---

## Q80
The security administrators at the company that Susan works for have configured the workstation she uses to allow her to log in only during her work hours. What type of access control best describes this limitation?

A. Constrained interface
B. Context-dependent control
C. Content-dependent control
D. Least privilege

---

## Q81
Match each of the numbered authentication techniques with the appropriate lettered category. Each technique should be matched with exactly one category. Each category may be used once, more than once, or not at all.

Authentication technique:
1. Password
2. ID card
3. Retinal scan
4. Smartphone token
5. Fingerprint analysis

Category:
A. Something you have
B. Something you know
C. Something you are

---

## Q82
Which of the following is not an access control layer?

A. Physical
B. Policy
C. Administrative
D. Technical

---

## Q83
Ben uses a software-based token that changes its code every minute. What type of token is he using?

A. Asynchronous
B. Smart card
C. Synchronous
D. Static

---

## Q84
What type of token-based authentication system uses a challenge/response process in which the challenge has to be entered on the token?

A. Asynchronous
B. Smart card
C. Synchronous
D. RFID

---

**Scenario for Q85-87:** Ben's organization is adopting biometric authentication for its high-security building's access control system. The accompanying chart plots Percent on the vertical axis against Sensitivity on the horizontal axis. The FAR curve begins high at low sensitivity and falls as sensitivity increases; the FRR curve begins low and rises as sensitivity increases. The two curves intersect near the middle of the chart. Point A is marked at that intersection of the FAR and FRR curves. Point B is marked to the left of the intersection, at a lower sensitivity setting where the FAR curve is still high and the FRR curve is still low.

---

## Q85
(Ben's biometric authentication scenario) Ben's company is considering configuring its systems to work at the level shown by point A on the diagram — the point where the FAR and FRR curves intersect. To what level is it setting the sensitivity?

A. The FRR crossover
B. The FAR point
C. The CER
D. The CFR

---

## Q86
(Ben's biometric authentication scenario) At point B — the lower sensitivity setting left of the crossover, where the FAR curve remains high — what problem is likely to occur?

A. False acceptance will be very high.
B. False rejection will be very high.
C. False rejection will be very low.
D. False acceptance will be very low.

---

## Q87
(Ben's biometric authentication scenario) What should Ben do if the FAR and FRR shown in this diagram does not provide an acceptable performance level for his organization's needs?

A. Adjust the sensitivity of the biometric devices.
B. Assess other biometric systems to compare them.
C. Move the CER.
D. Adjust the FRR settings in software.

---

## Q88
What LDAP authentication mode can provide secure authentication?

A. Anonymous
B. SASL
C. Simple
D. S-LDAP

---

## Q89
Which of the following Type 3 authenticators is appropriate to use by itself rather than in combination with other biometric factors?

A. Voice pattern recognition
B. Hand geometry
C. Palm scans
D. Heart/pulse patterns

---

## Q90
What danger is created by allowing the OpenID relying party to control the connection to the OpenID provider?

A. It may cause incorrect selection of the proper OpenID provider.
B. It creates the possibility of a phishing attack by sending data to a fake OpenID provider.
C. The relying party may be able to steal the client's username and password.
D. The relying party may not send a signed assertion.

---

## Q91
Jim is implementing a cloud identity solution for his organization. What type of technology is he putting in place?

A. Identity as a service
B. Employee ID as a service
C. Cloud-based RADIUS
D. OAuth

---

## Q92
RAID-5 is an example of what type of control?

A. Administrative
B. Recovery
C. Compensation
D. Logical

---

## Q93
When Alex, as one of many users on a Linux server, runs "chmod 731 alex.txt" and the resulting listing shows the file alex.txt owned by user alex with permissions -rwx-wx--x, what type of access control model is he leveraging?

A. Role Based Access Control
B. Rule-based Access control
C. Mandatory Access Control (MAC)
D. Discretionary Access Control (DAC)

---

## Q94
What open protocol was designed to replace RADIUS—including support for additional commands and protocols, replacing UDP traffic with TCP, and providing for extensible commands—but does not preserve backward compatibility with RADIUS?

A. TACACS
B. RADIUS-NG
C. Kerberos
D. Diameter

---

## Q95
LDAP distinguished names (DNs) are made up of comma-separated components called relative distinguished names (RDNs) that have an attribute name and a value. DNs become less specific as they progress from left to right. Which of the following LDAP DNs best fits this rule?

A. uid=ben,ou=sales,dc=example,dc=com
B. uid=ben,dc=com,dc=example
C. dc=com,dc=example,ou=sales,uid=ben
D. ou=sales,dc=com,dc=example

---

## Q96
Susan is troubleshooting Kerberos authentication problems with symptoms including TGTs that are not accepted as valid and an inability to receive new tickets. If the system she is troubleshooting is properly configured for Kerberos authentication, her username and password are correct, and her network connection is functioning, what is the most likely issue?

A. The Kerberos server is offline.
B. There is a protocol mismatch.
C. The client's TGTs have been marked as compromised and de-authorized.
D. The Kerberos server and the local client's time clocks are not synchronized.

---

## Q97
Kerberos, KryptoKnight, and SESAME are all examples of what type of system?

A. SSO
B. PKI
C. CMS
D. Directory

---

## Q98
Which of the following access control categories would not include a door lock?

A. Physical
B. Directive
C. Preventative
D. Deterrent

---

## Q99
What authentication protocol does Windows use by default for Active Directory systems?

A. RADIUS
B. Kerberos
C. OAuth
D. TACACS+

---

## Q100
Alex configures his LDAP server to provide services on 636 and 3269. What type of LDAP services has he configured based on LDAP's default ports?

A. Unsecure LDAP and unsecure global directory
B. Unsecure LDAP and secure global directory
C. Secure LDAP and secure global directory
D. Secure LDAP and unsecure global directory

---
