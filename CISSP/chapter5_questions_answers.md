# Chapter 5: Identity and Access Management (Domain 5) — Questions, Answers, Explanations

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition" — PDF pages 128-151 + answers 383-393.
Note: image-dependent questions are recorded as [SKIPPED - see note below] placeholders.

---

## Q1
**Question:** Which of the following is best described as an access control model that focuses on subjects and identifies the objects that each subject can access?

A. An access control list
B. An implicit denial list
C. A capability table
D. A rights management matrix

**Correct Answer:** C

**Explanation:** Capability tables list the privileges assigned to subjects and identify the objects that subjects can access. Access control lists are object-focused rather than subject-focused. Implicit deny is a principle that states that anything that is not explicitly allowed is denied, and a rights management matrix is not an access control model.

---

## Q2
**Question:** Jim's organization-wide implementation of IDaaS offers broad support for cloud-based applications. Jim's company does not have in-house identity management staff and does not use centralized identity services. Instead, they rely upon Active Directory for AAA services. Which of the following options should Jim recommend to best handle the company's onsite identity needs?

A. Integrate onsite systems using OAuth.
B. Use an on-premises third-party identity service.
C. Integrate onsite systems using SAML.
D. Design an in-house solution to handle the organization's unique needs.

**Correct Answer:** B

**Explanation:** Since Jim’s organization is using a cloud-based identity as a service solution, a third-party, on-premises identity service can provide the ability to integrate with the IDaaS solution, and the company’s use of Active Directory is widely supported by third-party vendors. OAuth is used to log into third-party websites using existing credentials and would not meet the needs described. SAML is a markup language and would not meet the full set of AAA needs. Since the organization is using Active Directory, a custom in-house solution is unlikely to be as effective as a preexisting third-party solution and may take far more time and expense to implement.

---

## Q3
**Question:** Which of the following is not a weakness in Kerberos?

A. The KDC is a single point of failure.
B. Compromise of the KDC would allow attackers to impersonate any user.
C. Authentication information is not encrypted.
D. It is susceptible to password guessing.

**Correct Answer:** C

**Explanation:** Kerberos encrypts messages using secret keys, providing protection for authentication traffic. The KDC both is a single point of failure and can cause problems if compromised because keys are stored on the KDC that would allow attackers to impersonate any user. Like many authentication methods, Kerberos can be susceptible to password guessing.

---

## Q4
**Question:** Voice pattern recognition is what type of authentication factor?

A. Something you know
B. Something you have
C. Something you are
D. Somewhere you are

**Correct Answer:** C

**Explanation:** Voice pattern recognition is “something you are,” a biometric authentication factor, because it measures a physical characteristic of the individual authenticating.

---

## Q5
**Question:** If Susan's organization requires her to log in with her username, a PIN, a password, and a retina scan, how many distinct authentication factor types has she used?

A. One
B. Two
C. Three
D. Four

**Correct Answer:** B

**Explanation:** Susan has used two distinct types of factors: the PIN and password are both Type 1 factors, and the retina scan is a Type 3 factor. Her username is not a factor.

---

## Q6
**Question:** Which of the following items are not commonly associated with restricted interfaces?

A. Shells
B. Keyboards
C. Menus
D. Database views

**Correct Answer:** B

**Explanation:** Menus, shells, and database views are all commonly used for constrained interfaces. A keyboard is not typically a constrained interface, although physically constrained interfaces like those found on ATMs, card readers, and other devices are common.

---

## Q7
**Question:** During a log review, Saria discovers a series of logs that show login failures, as shown here:

A. A brute-force attack
B. A man-in-the-middle attack
C. A dictionary attack
D. A rainbow table attack

**Correct Answer:** C

**Explanation:** Dictionary attacks use a dictionary or list of common passwords as well as variations of those words to attempt to log in as an authorized user. This attack shows a variety of passwords based on a similar base word, which is often a good indicator of a dictionary attack. A brute-force attack will typically show simple iteration of passwords, while a man-in-the-middle attack would not be visible in the authentication log. A rainbow table attack is used when attackers already have password hashes in their possession and would also not show up in logs.

---

## Q8
**Question:** Place the following steps in the order in which they occur during the Kerberos authentication process.

A. Client/server ticket generated
B. TGT generated
C. Client/TGS key generated
D. User accesses service
E. User provides authentication credentials

**Correct Answer:** E, C, B, A, D

**Explanation:** During the Kerberos authentication process, the steps take place in the following order: E.   User provides authentication credentials C.   Client/TGS key generated B.   TGT generated A. Client/server ticket generated D.   User accesses service

---

## Q9
**Question:** What major issue often results from decentralized access control?

A. Access outages may occur.
B. Control is not consistent.
C. Control is too granular.
D. Training costs are high.

**Correct Answer:** B

**Explanation:** Decentralized access control can result in less consistency because the individuals tasked with control may interpret policies and requirements differently and may perform their roles in different ways. Access outages, overly granular control, and training costs may occur, depending on specific implementations, but they are not commonly identified issues with decentralized access control.

---

## Q10
**Question:** Callback to a landline phone number is an example of what type of factor?

A. Something you know
B. Somewhere you are
C. Something you have
D. Something you are

**Correct Answer:** B

**Explanation:** A callback to a landline phone number is an example of a “somewhere you are” factor because of the fixed physical location of a wired phone. A callback to a mobile phone would be a “something you have” factor.

---

## Q11
**Question:** Kathleen needs to set up an Active Directory trust to allow authentication with an existing Kerberos K5 domain. What type of trust does she need to create?

A. A shortcut trust
B. A forest trust
C. An external trust
D. A realm trust

**Correct Answer:** D

**Explanation:** Kerberos uses realms, and the proper type of trust to set up for an Active Directory environment that needs to connect to a K5 domain is a realm trust. A shortcut trust is a transitive trust between parts of a domain tree or forest that shortens the trust path, a forest trust is a transitive trust between two forest root domains, and an external trust is a nontransitive trust between AD domains in separate forests.

---

## Q12
**Question:** Which of the following AAA protocols is the most commonly used?

A. TACACS
B. TACACS+
C. XTACACS
D. Super TACACS

**Correct Answer:** B

**Explanation:** TACACS+ is the only modern protocol on the list. It provides advantages of both TACACS and XTACACS as well as some benefits over RADIUS, including encryption of all authentication information. Super TACACS is not an actual protocol.

---

## Q13
**Question:** Which of the following is not a single sign-on implementation?

A. Kerberos
B. ADFS
C. CAS
D. RADIUS

**Correct Answer:** D

**Explanation:** Kerberos, Active Directory Federation Services (ADFS), and Central Authentication Services (CAS) are all SSO implementations. RADIUS is not a single sign-on implementation, although some vendors use it behind the scenes to provide authentication for proprietary SSO.

---

## Q14 [SKIPPED - requires image: screenshot of Windows Task Manager Users tab with the "Send Message..." button grayed out]

---

## Q15
**Question:** What type of access controls allow the owner of a file to grant other users access to it using an access control list?

A. Role based
B. Nondiscretionary
C. Rule based
D. Discretionary

**Correct Answer:** D

**Explanation:** When the owner of a file makes the decisions about who has rights or access privileges to it, they are using discretionary access control. Role-based access controls would grant access based on a subject’s role, while rule-based controls would base the decision on a set of rules or requirements. Nondiscretionary access controls apply a fixed set of rules to an environment to manage access. Nondiscretionary access controls include rule-, role-, and lattice-based access controls.

---

## Q16
**Question:** Alex's job requires him to see protected health information (PHI) to ensure proper treatment of patients. His access to their medical records does not provide access to patient addresses or billing information. What access control concept best describes this control?

A. Separation of duties
B. Constrained interfaces
C. Context-dependent control
D. Need to know

**Correct Answer:** D

**Explanation:** Need to know is applied when subjects like Alex have access to only the data they need to accomplish their job. Separation of duties is used to limit fraud and abuse by having multiple employees perform parts of a task. Constrained interfaces restrict what a user can see or do and would be a reasonable answer if need to know did not describe his access more completely in this scenario. Context-dependent control relies on the activity being performed to apply controls, and this question does not specify a workflow or process.

---

## Q17 [SKIPPED - requires image: Kerberos logon process diagram showing points A, B, and C]

---

## Q18 [SKIPPED - requires image: Kerberos logon process diagram showing points A, B, and C]

---

## Q19
**Question:** (Kerberos logon scenario) What tasks must the client perform before it can use the TGT?

A. It must generate a hash of the TGT and decrypt the symmetric key.
B. It must accept the TGT and decrypt the symmetric key.
C. It must decrypt the TGT and the symmetric key.
D. It must send a valid response using the symmetric key to the KDC and must install the TGT.

**Correct Answer:** B

**Explanation:** The client needs to install the TGT for use until it expires and must also decrypt the symmetric key using a hash of the user’s password.

---

## Q20
**Question:** Jacob is planning his organization's biometric authentication system and is considering retina scans. What concern may be raised about retina scans by others in his organization?

A. Retina scans can reveal information about medical conditions.
B. Retina scans are painful because they require a puff of air in the user's eye.
C. Retina scanners are the most expensive type of biometric device.
D. Retina scanners have a high false positive rate and will cause support issues.

**Correct Answer:** A

**Explanation:** Retina scans can reveal additional information, including high blood pressure and pregnancy, causing privacy concerns. Newer retina scans don’t require a puff of air, and retina scanners are not the most expensive biometric factor. Their false positive rate can typically be adjusted in software, allowing administrators to adjust their acceptance rate as needed to balance usability and security.

---

## Q21
**Question:** Mandatory Access Control is based on what type of model?

A. Discretionary
B. Group based
C. Lattice based
D. Rule based

**Correct Answer:** C

**Explanation:** Mandatory access control systems are based on a lattice-based model. Lattice-based models use a matrix of classification labels to compartmentalize data. Discretionary access models allow object owners to determine access to the objects they control, role-based access controls are often group based, and rule-based access controls like firewall ACLs apply rules to all subjects they apply to.

---

## Q22
**Question:** Which of the following is not a type of attack used against access controls?

A. Dictionary attack
B. Brute-force attack
C. Teardrop
D. Man-in-the-middle attack

**Correct Answer:** C

**Explanation:** Dictionary, brute-force, and man-in-the-middle attacks are all types of attacks that are frequently aimed at access controls. Teardrop attacks are a type of denial of service attack.

---

## Q23
**Question:** What is the best way to provide accountability for the use of identities?

A. Logging
B. Authorization
C. Digital signatures
D. Type 1 authentication

**Correct Answer:** A

**Explanation:** Logging systems can provide accountability for identity systems by tracking the actions, changes, and other activities a user or account performs.

---

## Q24
**Question:** Jim has worked in human relations, payroll, and customer service roles in his company over the past few years. What type of process should his company perform to ensure that he has appropriate rights?

A. Re-provisioning
B. Account review
C. Privilege creep
D. Account revocation

**Correct Answer:** B

**Explanation:** As an employee’s role changes, they often experience privilege creep, which is the accumulation of old rights and roles. Account review is the process of reviewing accounts and ensuring that their rights match their owners’ role and job requirements. Account revocation removes accounts, while re-provisioning might occur if an employee was terminated and returned or took a leave of absence and returned.

---

## Q25
**Question:** Biba is what type of access control model?

A. MAC
B. DAC
C. Role BAC
D. ABAC

**Correct Answer:** A

**Explanation:** Biba uses a lattice to control access and is a form of the mandatory access control (MAC) model. It does not use rules, roles, or attributes, nor does it allow user discretion. Users can create content at their level or lower but cannot decide who gets access, levels are not roles, and attributes are not used to make decisions on access control.

---

## Q26
**Question:** Which of the following is a client/server protocol designed to allow network access servers to authenticate remote users by sending access request messages to a central server?

A. Kerberos
B. EAP
C. RADIUS
D. OAuth

**Correct Answer:** C

**Explanation:** RADIUS is an AAA protocol used to provide authentication and authorization; it’s often used for modems, wireless networks, and network devices. It uses network access servers to send access requests to central RADIUS servers. Kerberos is a ticket-based authentication protocol; OAuth is an open standard for authentication allowing the use of credentials from one site on third-party sites; and EAP is the Extensible Authentication Protocol, an authentication framework often used for wireless networks.

---

## Q27
**Question:** What type of access control is being used in the following permission listing:

A. Resource-based access controls
B. Role-based access controls
C. Mandatory access controls
D. Rule-based access controls

**Correct Answer:** A

**Explanation:** Resource-based access controls match permissions to resources like a storage volume. Resource-based access controls are becoming increasingly common in cloud-based infrastructure as a service environments. The lack of roles, rules, or a classification system indicate that role-based, rule-based, and mandatory access controls are not in use here.

---

## Q28
**Question:** Angela uses a sniffer to monitor traffic from a RADIUS server configured with default settings. What protocol should she monitor, and what traffic will she be able to read?

A. UDP, none. All RADIUS traffic is encrypted.
B. TCP, all traffic but the passwords, which are encrypted.
C. UDP, all traffic but the passwords, which are encrypted.
D. TCP, none. All RADIUS traffic is encrypted.

**Correct Answer:** C

**Explanation:** By default, RADIUS uses UDP and only encrypts passwords. RADIUS supports TCP and TLS, but this is not a default setting.

---

## Q29
**Question:** Which of the following is not part of a Kerberos authentication system?

A. KDC
B. TGT
C. AS
D. TS

**Correct Answer:** D

**Explanation:** A key distribution center (KDC) provides authentication services, and ticket-granting tickets (TGTs) provide proof that a subject has authenticated and can request tickets to access objects. Authentication services (ASs) are part of the KDC. There is no TS in a Kerberos infrastructure.

---

## Q30
**Question:** When an application or system allows a logged-in user to perform specific actions, it is an example of what?

A. Roles
B. Group management
C. Logins
D. Authorization

**Correct Answer:** D

**Explanation:** Authorization provides a user with capabilities or rights. Roles and group management are both methods that could be used to match users with rights. Logins are used to validate a user.

---

## Q31
**Question:** Alex has been employed by his company for more than a decade and has held a number of positions in the company. During an audit, it is discovered that he has access to shared folders and applications because of his former roles. What issue has Alex's company encountered?

A. Excessive provisioning
B. Unauthorized access
C. Privilege creep
D. Account review

**Correct Answer:** C

**Explanation:** Privilege creep occurs when users retain from roles they held previously rights they do not need to accomplish their current job. Unauthorized access occurs when an unauthorized user accesses files. Excessive provisioning is not a term used to describe permissions issues, and account review would help find issues like this.

---

## Q32
**Question:** Which of the following is not a common threat to access control mechanisms?

A. Fake login pages
B. Phishing
C. Dictionary attacks
D. Man-in-the-middle attacks

**Correct Answer:** B

**Explanation:** Phishing is not an attack against an access control mechanism. While phishing can result in stolen credentials, the attack itself is not against the control system and is instead against the person being phished. Dictionary attacks and man-in-the-middle attacks both target access control systems.

---

## Q33
**Question:** What term properly describes what occurs when two or more processes require access to the same resource and must complete their tasks in the proper order for normal function?

A. Collisions
B. Race conditions
C. Determinism
D. Out-of-order execution

**Correct Answer:** B

**Explanation:** Race conditions occur when two or more processes need to access the same resource in the right order. If an attacker can disrupt this order, they may be able to affect the normal operations of the system and gain unauthorized access or improper rights. Collisions occur when two different files produce the same result from a hashing operation, out-of-order execution is a CPU architecture feature that allows the use of otherwise unused cycles, and determinism is a philosophical term rather than something you should see on the CISSP exam!

---

## Q34
**Question:** What type of access control scheme is shown in the following table?

A. RBAC
B. DAC
C. MAC
D. TBAC

**Correct Answer:** C

**Explanation:** Mandatory access controls use a lattice to describe how classification labels relate to each other. In this image, classification levels are set for each of the labels shown. A discretionary access control (DAC) system would show how the owner of the objects allows access. RBAC could be either rule- or role-based access control and would use either system-wide rules or roles. Task-based access control (TBAC) would list tasks for users.

---

## Q35
**Question:** Which of the following is not a valid LDAP DN (distinguished name)?

A. cn=ben+ou=sales
B. ou=example
C. cn=ben,ou=example;
D. ou=example,dc=example,dc=com+dc=org

**Correct Answer:** C

**Explanation:** LDAP distinguished names are made up of zero or more comma-separated components known as relative distinguished names. cn=ben,ou=example; ends with a semicolon and is not a valid DN. It is possible to have additional values in the same RDN by using a plus sign between then.

---

## Q36
**Question:** When a subject claims an identity, what process is occurring?

A. Login
B. Identification
C. Authorization
D. Token presentation

**Correct Answer:** B

**Explanation:** The process of a subject claiming or professing an identity is known as identification. Authorization verifies the identity of a subject by checking a factor like a password. Logins typically include both identification and authorization, and token presentation is a type of authentication.

---

## Q37
**Question:** Dogs, guards, and fences are all common examples of what type of control?

A. Detective
B. Recovery
C. Administrative
D. Physical

**Correct Answer:** D

**Explanation:** Dogs, guards, and fences are all examples of physical controls. While dogs and guards might detect a problem, fences cannot, so they are not all examples of detective controls. None of these controls would help repair or restore functionality after an issue, and thus they are not recovery controls, nor are they administrative controls that involve policy or procedures, although the guards might refer to them when performing their duties.

---

## Q38
**Question:** Susan's organization is updating its password policy and wants to use the strongest possible passwords. What password requirement will have the highest impact in preventing brute-force attacks?

A. Change maximum age from 1 year to 180 days.
B. Increase the minimum password length from 8 characters to 16 characters.
C. Increase the password complexity so that at least three character classes (such as uppercase, lowercase, numbers, and symbols) are required.
D. Retain a password history of at least four passwords to prevent reuse.

**Correct Answer:** B

**Explanation:** Password complexity is driven by length, and a longer password will be more effective against brute-force attacks than a shorter password. Each character of additional length increases the difficulty by the size of the potential character set (for example, a single lowercase character makes the passwords 26 times more difficult to crack). While each of the other settings is useful for a strong password policy, they won’t have the same impact on brute-force attacks.

---

## Q39
**Question:** What is the stored sample of a biometric factor called?

A. A reference template
B. A token store
C. A biometric password
D. An enrollment artifact

**Correct Answer:** A

**Explanation:** The stored sample of a biometric factor is called a reference profile or a reference template. None of the other answers is a common term used for biometric systems.

---

## Q40
**Question:** When might an organization using biometrics choose to allow a higher FRR instead of a higher FAR?

A. When security is more important than usability
B. When false rejection is not a concern due to data quality
C. When the CER of the system is not known
D. When the CER of the system is very high

**Correct Answer:** A

**Explanation:** Organizations that have very strict security requirements that don’t have a tolerance for false acceptance want to lower the false acceptance rate, or FAR, to be as near to zero as possible. That often means that the false rejection rate, or FRR, increases. Different biometric technologies or a better registration method can help improve biometric performance, but false rejections due to data quality are not typically a concern with modern biometric systems. In this case, knowing the crossover error rate, or CER, or having a very high CER doesn’t help the decision.

---

## Q41
**Question:** Susan is working to improve the strength of her organization's passwords by changing the password policy. The password system that she is using allows uppercase and lowercase letters as well as numbers but no other characters. How much additional complexity does adding a single character to the minimum length of passwords for her organization create?

A. 26 times more complex
B. 62 times more complex
C. 36 times more complex
D. 2^62 times more complex

**Correct Answer:** B

**Explanation:** The complexity of brute-forcing a password increases based on both the number of potential characters and the number of letters added. In this case, there are 26 lowercase letters, 26 uppercase letters, and 10 possible digits. That creates 62 possibilities. Since we added only a single letter of length, we get 62^1, or 62 possibilities, and thus, the new passwords would be 62 times harder to brute-force on average.

---

## Q42
**Question:** Which pair of the following factors is key for user acceptance of biometric identification systems?

A. The FAR
B. The throughput rate and the time required to enroll
C. The CER and the ERR
D. How often users must reenroll and the reference profile requirements

**Correct Answer:** B

**Explanation:** Biometric systems can face major usability challenges if the time to enroll is long (over a couple of minutes) and if the speed at which the biometric system is able to scan and accept or reject the user is too slow. FAR and FRR may be important in the design decisions made by administrators or designers, but they aren’t typically visible to users. CER and ERR are the same and are the point where FAR and FRR meet. Reference profile requirements are a system requirement, not a user requirement.

---

**Scenario for Q43-45:** Alex is in charge of SAML integration with a major third-party partner that provides a variety of business productivity services for his organization. The accompanying diagram shows the SAML flow between three parties — the Home Organization Identity Provider, the User's web browser, and the SAML Integrated Third-Party Service — in seven numbered steps: (1) the user attempts to access the application; (2) the third-party service redirects the browser to the SSO URL; (3) the browser accesses the SSO URL at the home organization; (4) the home organization authenticates the user and sends a SAML response; (5) the SAML response is sent to the browser; (6) the browser sends the SAML response to the third party; and (7) the SAML response is verified and the user is logged into the third-party application.

---

## Q43
**Question:** (Alex's SAML integration scenario) Alex is concerned about eavesdropping on the SAML traffic and also wants to ensure that forged assertions will not be successful. What should he do to prevent these potential attacks?

A. Use SAML's secure mode to provide secure authentication.
B. Implement TLS using a strong cipher suite, which will protect against both types of attacks.
C. Implement TLS using a strong cipher suite and use digital signatures.
D. Implement TLS using a strong cipher suite and message hashing.

**Correct Answer:** C

**Explanation:** TLS provides message confidentiality and integrity, which can prevent eavesdropping. When paired with digital signatures, which provide integrity and authentication, forged assertions can also be defeated. SAML does not have a security mode and relies on TLS and digital signatures to ensure security if needed. Message hashing without a signature would help prevent modification of the message but won’t necessarily provide authentication.

---

## Q44
**Question:** (Alex's SAML integration scenario) If Alex's organization is one that is primarily made up of offsite, traveling users, what availability risk does integration of critical business applications to onsite authentication create, and how could he solve it?

A. Third-party integration may not be trustworthy; use SSL and digital signatures.
B. If the home organization is offline, traveling users won't be able to access third-party applications; implement a hybrid cloud/local authentication system.
C. Local users may not be properly redirected to the third-party services; implement a local gateway.
D. Browsers may not properly redirect; use host files to ensure that issues with redirects are resolved.

**Correct Answer:** B

**Explanation:** Integration with cloud-based third parties that rely on local authentication can fail if the local organization’s Internet connectivity or servers are offline. Adopting a hybrid cloud and local authentication system can ensure that Internet or server outages are handled, allowing authentication to work regardless of where the user is or if their home organization is online. Using encrypted and signed communication does not address availability, redirects are a configuration issue with the third party, and a local gateway won’t handle remote users. Also, host files don’t help with availability issues with services other than DNS.

---

## Q45
**Question:** (Alex's SAML integration scenario) What solution can best help address concerns about third parties that control SSO redirects as shown in step 2 in the diagram, where the third-party service redirects the browser to the SSO URL?

A. An awareness campaign about trusted third parties
B. TLS
C. Handling redirects at the local site
D. Implementing an IPS to capture SSO redirect attacks

**Correct Answer:** A

**Explanation:** While many solutions are technical, if a trusted third party redirects to an unexpected authentication site, awareness is often the best defense. Using TLS would keep the transaction confidential but would not prevent the redirect. Handling redirects locally only works for locally hosted sites, and using a third-party service requires offsite redirects. An IPS might detect an attacker’s redirect, but tracking the multitude of load-balanced servers most large providers use can be challenging, if not impossible. In addition, an IPS relies on visibility into the traffic, and SAML integrations should be encrypted for security, which would require a man-in-the-middle type of IPS to be configured.

---

## Q46
**Question:** Susan has been asked to recommend whether her organization should use a MAC scheme or a DAC scheme. If flexibility and scalability are important requirements for implementing access controls, which scheme should she recommend and why?

A. MAC, because it provides greater scalability and flexibility because you can simply add more labels as needed
B. DAC, because allowing individual administrators to make choices about the objects they control provides scalability and flexibility
C. MAC, because compartmentalization is well suited to flexibility and adding compartments will allow it to scale well
D. DAC, because a central decision process allows quick responses and will provide scalability by reducing the number of decisions required and flexibility by moving those decisions to a central authority

**Correct Answer:** B

**Explanation:** Discretionary access control (DAC) can provide greater scalability by leveraging many administrators, and those administrators can add flexibility by making decisions about access to their objects without fitting into an inflexible mandatory access control system (MAC). MAC is more secure due to the strong set of controls it provides, but it does not scale as well as DAC and is relatively inflexible in comparison.

---

## Q47
**Question:** Which of the following tools is not typically used to verify that a provisioning process was followed in a way that ensures that the organization's security policy is being followed?

A. Log review
B. Manual review of permissions
C. Signature-based detection
D. Review the audit trail

**Correct Answer:** C

**Explanation:** While signature-based detection is used to detect attacks, review of provisioning processes typically involves checking logs, reviewing the audit trail, or performing a manual review of permissions granted during the provisioning process.

---

## Q48
**Question:** Lauren needs to send information about services she is provisioning to a third-party organization. What standards-based markup language should she choose to build the interface?

A. SAML
B. SOAP
C. SPML
D. XACML

**Correct Answer:** C

**Explanation:** Service Provisioning Markup Language, or SPML, is an XML-based language designed to allow platforms to generate and respond to provisioning requests. SAML is used to make authorization and authentication data, while XACML is used to describe access controls. SOAP, or Simple Object Access Protocol, is a messaging protocol and could be used for any XML messaging but is not a markup language itself.

---

## Q49
**Question:** During a penetration test, Chris recovers a file containing hashed passwords for the system he is attempting to access. What type of attack is most likely to succeed against the hashed passwords?

A. A brute-force attack
B. A pass-the-hash attack
C. A rainbow table attack
D. A salt recovery attack

**Correct Answer:** C

**Explanation:** Rainbow tables are databases of prehashed passwords paired with high-speed lookup functions. Since they can quickly compare known hashes against those in a file, using rainbow tables is the fastest way to quickly determine passwords from hashes. A brute-force attack may eventually succeed but will be very slow against most hashes. Pass-the-hash attacks rely on sniffed or otherwise acquired NTLM or LanMan hashes being sent to a system to avoid the need to know a user’s password. Salts are data added to a hash to avoid the use of tools like rainbow tables. A salt added to a password means the hash won’t match a rainbow table generated without the same salt.

---

## Q50
**Question:** Google's identity integration with a variety of organizations and applications across domains is an example of which of the following?

A. PKI
B. Federation
C. Single sign-on
D. Provisioning

**Correct Answer:** B

**Explanation:** Google’s federation with other applications and organizations allows single sign-on as well as management of their electronic identity and its related attributes. While this is an example of SSO, it goes beyond simple single sign-on. Provisioning provides accounts and rights, and a public key infrastructure is used for certificate management.

---

## Q51
**Question:** Lauren starts at her new job and finds that she has access to a variety of systems that she does not need to accomplish her job. What problem has she encountered?

A. Privilege creep
B. Rights collision
C. Least privilege
D. Excessive privileges

**Correct Answer:** D

**Explanation:** When users have more rights than they need to accomplish their job, they have excessive privileges. This is a violation of the concept of least privilege. Unlike creeping privileges, this is a provisioning or rights management issue rather than a problem of retention of rights the user needed but no longer requires. Rights collision is a made-up term and thus is not an issue here.

---

## Q52
**Question:** When Chris verifies an individual's identity and adds a unique identifier like a user ID to an identity system, what process has occurred?

A. Identity proofing
B. Registration
C. Directory management
D. Session management

**Correct Answer:** B

**Explanation:** Registration is the process of adding a user to an identity management system. This includes creating their unique identifier and adding any attribute information that is associated with their identity. Proofing occurs when the user provides information to prove who they are. Directories are managed to maintain lists of users, services, and other items. Session management tracks application and user sessions.

---

## Q53
**Question:** Jim configures his LDAP client to connect to an LDAP directory server. According to the configuration guide, his client should connect to the server on port 636. What does this indicate to Jim about the configuration of the LDAP server?

A. It requires connections over SSL/TLS.
B. It supports only unencrypted connections.
C. It provides global catalog services.
D. It does not provide global catalog services.

**Correct Answer:** A

**Explanation:** Port 636 is the default port for LDAP-S, which provides LDAP over SSL or TLS, thus indicating that the server supports encrypted connections. Since neither port 3268 nor 3269 is mentioned, we do not know if the server provides support for a global catalog.

---

## Q54
**Question:** The X.500 standards cover what type of important identity systems?

A. Kerberos
B. Provisioning services
C. Biometric authentication systems
D. Directory services

**Correct Answer:** D

**Explanation:** The X.500 series of standards covers directory services. Kerberos is described in RFCs; biometric systems are covered by a variety of standards, including ISO standards; and provisioning standards include SCIM, SPML, and others.

---

## Q55
**Question:** Microsoft's Active Directory Domain Services is based on which of the following technologies?

A. RADIUS
B. LDAP
C. SSO
D. PKI

**Correct Answer:** B

**Explanation:** Active Directory Domain Services is based on LDAP, the Lightweight Directory Access Protocol. Active Directory also uses Kerberos for authentication.

---

## Q56
**Question:** Lauren is responsible for building a banking website. She needs proof of the identity of the users who register for the site. How should she validate user identities?

A. Require users to create unique questions that only they will know.
B. Require new users to bring their driver's license or passport in person to the bank.
C. Use information that both the bank and the user have such as questions pulled from their credit report.
D. Call the user on their registered phone number to verify that they are who they claim to be.

**Correct Answer:** C

**Explanation:** Identity proofing can be done by comparing user information that the organization already has, like account numbers or personal information. Requiring users to create unique questions can help with future support by providing a way for them to do password resets. Using a phone call only verifies that the individual who created the account has the phone that they registered and won’t prove their identity. In-person verification would not fit the business needs of most websites.

---

## Q57
**Question:** By default, in what format does OpenLDAP store the value of the userPassword attribute?

A. In the clear
B. Salted and hashed
C. MD5 hashed
D. Encrypted using AES256 encryption

**Correct Answer:** A

**Explanation:** By default, OpenLDAP stores the userPassword attribute in the clear. This means that ensuring that the password is provided to OpenLDAP in a secure format is the responsibility of the administrator or programmer who builds its provisioning system.

---

## Q58
**Question:** A new customer at a bank that uses fingerprint scanners to authenticate its users is surprised when he scans his fingerprint and is logged in to another customer's account. What type of biometric factor error occurred?

A. A registration error
B. A Type 1 error
C. A Type 2 error
D. A time of use, method of use error

**Correct Answer:** C

**Explanation:** Type 2 errors occur in biometric systems when an invalid subject is incorrectly authenticated as a valid user. In this case, nobody except the actual customer should be validated when fingerprints are scanned. Type 1 errors occur when a valid subject is not authenticated; if the existing customer was rejected, it would be a Type 1 error. Registration is the process of adding users, but registration errors and time of use, method of use errors are not specific biometric authentication terms.

---

## Q59
**Question:** What type of access control is typically used by firewalls?

A. Discretionary access controls
B. Rule-based access controls
C. Task-based access control
D. Mandatory access controls

**Correct Answer:** B

**Explanation:** Firewalls use rule-based access control, or Rule-BAC, in their access control lists and apply rules created by administrators to all traffic that pass through them. DAC, or discretionary access control, allows owners to determine who can access objects they control, while task-based access control lists tasks for users. MAC, or mandatory access control, uses classifications to determine access.

---

## Q60
**Question:** When you input a user ID and password, you are performing what important identity and access management activity?

A. Authorization
B. Validation
C. Authentication
D. Login

**Correct Answer:** C

**Explanation:** When you input a username and password, you are authenticating yourself by providing a unique identifier and a verification that you are the person who should have that identifier (the password). Authorization is the process of determining what a user is allowed to do. Validation and login both describe elements of what is happening in the process; however, they aren’t the most important identity and access management activity.

---

## Q61
**Question:** Kathleen works for a data center hosting facility that provides physical data center space for individuals and organizations. Until recently, each client was given a magnetic-strip-based keycard to access the section of the facility where their servers are located, and they were also given a key to access the cage or rack where their servers reside. In the past month, a number of servers have been stolen, but the logs for the passcards show only valid IDs. What is Kathleen's best option to make sure that the users of the passcards are who they are supposed to be?

A. Add a reader that requires a PIN for passcard users.
B. Add a camera system to the facility to observe who is accessing servers.
C. Add a biometric factor.
D. Replace the magnetic stripe keycards with smartcards.

**Correct Answer:** C

**Explanation:** Kathleen should implement a biometric factor. The cards and keys are an example of a Type 2 factor, or “something you have.” Using a smart card replaces this with another Type 2 factor, but the cards could still be loaned out or stolen. Adding a PIN suffers from the same problem: a PIN can be stolen. Adding cameras doesn’t prevent access to the facility and thus doesn’t solve the immediate problem (but it is a good idea!).

---

## Q62
**Question:** Which of the following is a ticket-based authentication protocol designed to provide secure communication?

A. RADIUS
B. OAuth
C. SAML
D. Kerberos

**Correct Answer:** D

**Explanation:** Kerberos is an authentication protocol that uses tickets and provides secure communications between the client, key distribution center (KDC), ticket-granting service (TGS), authentication server (AS), and endpoint services. RADIUS does not provide the same level of security by default, SAML is a markup language, and OAuth is designed to allow third-party websites to rely on credentials from other sites like Google or Microsoft.

---

## Q63
**Question:** What type of access control is composed of policies and procedures that support regulations, requirements, and the organization's own policies?

A. Corrective
B. Logical
C. Compensating
D. Administrative

**Correct Answer:** D

**Explanation:** Administrative access controls are procedures and the policies from which they derive. They are based on regulations, requirements, and the organization’s own policies. Corrective access controls return an environment to its original status after an issue, while logical controls are technical access controls that rely on hardware or software to protect systems and data. Compensating controls are used in addition to or as an alternative to other controls.

---

## Q64
**Question:** In a Kerberos environment, when a user needs to access a network resource, what is sent to the TGS?

A. A TGT
B. An AS
C. The SS
D. A session key

**Correct Answer:** A

**Explanation:** When clients perform a client service authorization, they send a TGT and the ID of the requested service to the TGS, and the TGS responds with a client-to-server ticket and session key back to the client if the request is validated. An AS is an authentication server, and the SS is a service server, neither of which can be sent.

---

## Q65
**Question:** Which objects and subjects have a label in a MAC model?

A. Objects and subjects that are classified as Confidential, Secret, or Top Secret have a label.
B. All objects have a label, and all subjects have a compartment.
C. All objects and subjects have a label.
D. All subjects have a label and all objects have a compartment.

**Correct Answer:** C

**Explanation:** In a mandatory access control system, all subjects and objects have a label. Compartments may or may not be used, but there is not a specific requirement for either subjects or objects to be compartmentalized. The specific labels of Confidential, Secret, and Top Secret are not required by MAC.

---

**Scenario for Q66-68:** Chris is the identity architect for a growing e-commerce website that wants to leverage social identity. To do this, he and his team intend to allow users to use their existing Google accounts as their primary accounts when using the e-commerce site. This means that when a new user initially connects to the e-commerce platform, they are given the choice between using their Google account using OAuth 2.0 or creating a new account on the platform using their own email address and a password of their choice. The accompanying diagram shows an example authentication flow between the Client, the E-commerce Application Servers, and the Google Servers in six numbered steps: (1) an anti-forgery token is created; (2) user login and consent to data release; (3) the token is confirmed and an authorization code is sent back; (4) the code is exchanged for an access and ID token; (5) the token response is returned; and (6) the Google API is called using the token.

---

## Q66
**Question:** (Chris's social identity scenario) When the e-commerce application creates an account for a Google user, where should that user's password be stored?

A. The password is stored in the e-commerce application's database.
B. The password is stored in memory on the e-commerce application's server.
C. The password is stored in Google's account management system.
D. The password is never stored; instead, a salted hash is stored in Google's account management system.

**Correct Answer:** D

**Explanation:** Passwords are never stored for web applications in a well-designed environment. Instead, salted hashes are stored and compared to passwords after they are salted and hashed. If the hashes match, the user is authenticated.

---

## Q67
**Question:** (Chris's social identity scenario) Which system or systems is/are responsible for user authentication for Google users?

A. The e-commerce application.
B. Both the e-commerce application and Google servers.
C. Google servers.
D. The diagram does not provide enough information to determine this.

**Correct Answer:** C

**Explanation:** When a third-party site integrates via OAuth 2.0, authentication is handled by the service provider’s servers. In this case, Google is acting as the service provider for user authentication. Authentication for local users who create their own accounts would occur in the e-commerce application (or a related server), but that is not the question that is asked here.

---

## Q68
**Question:** (Chris's social identity scenario) What type of attack is the creation and exchange of state tokens intended to prevent?

A. XSS
B. CSRF
C. SQL injection
D. XACML

**Correct Answer:** B

**Explanation:** The anti-forgery state token exchanged during OAuth sessions is intended to prevent cross-site request forgery. This makes sure that the unique session token with the authentication response from Google’s OAuth service is available to verify that the user, not an attacker, is making a request. XSS attacks focus on scripting and would have script tags involved, SQL injection would have SQL code included, and XACML is the eXtensible Access Control Markup Language, not a type of attack.

---

## Q69
**Question:** Questions like "What is your pet's name?" are examples of what type of identity proofing?

A. Knowledge-based authentication
B. Dynamic knowledge-based authentication
C. Out-of-band identity proofing
D. A Type 3 authentication factor

**Correct Answer:** A

**Explanation:** Knowledge-based authentication relies on preset questions such as “What is your pet’s name?” and the answers. It can be susceptible to attacks because of the availability of the answers on social media or other sites. Dynamic knowledge-based authentication relies on facts or data that the user already knows that can be used to create questions they can answer on an as-needed basis (for example, a previous address, or a school they attended). Out-of-band identity proofing relies on an alternate channel like a phone call or text message. Finally, Type 3 authentication factors are biometric, or “something you are,” rather than knowledge based.

---

## Q70
**Question:** Lauren builds a table that includes assigned privileges, objects, and subjects to manage access control for the systems she is responsible for. Each time a subject attempts to access an object, the systems check the table to ensure that the subject has the appropriate rights to the objects. What type of access control system is Lauren using?

A. A capability table
B. An access control list
C. An access control matrix
D. A subject/object rights management system

**Correct Answer:** C

**Explanation:** An access control matrix is a table that lists objects, subjects, and their privileges. Access control lists focus on objects and which subjects can access them. Capability tables list subjects and what objects they can access. Subject/object rights management systems are not based on an access control model.

---

## Q71
**Question:** During a review of support incidents, Ben's organization discovered that password changes accounted for more than a quarter of its help desk's cases. Which of the following options would be most likely to decrease that number significantly?

A. Two-factor authentication
B. Biometric authentication
C. Self-service password reset
D. Passphrases

**Correct Answer:** C

**Explanation:** Self-service password reset tools typically have a significant impact on the number of password reset contacts that a help desk has. Two-factor and biometric authentication both add additional complexity and may actually increase the number of contacts. Passphrases can be easier to remember than traditional complex passwords and may decrease calls, but they don’t have the same impact that a self-service system does.

---

## Q72
**Question:** Brian's large organization has used RADIUS for AAA services for its network devices for years and has recently become aware of security issues with the unencrypted information transferred during authentication. How should Brian implement encryption for RADIUS?

A. Use the built-in encryption in RADIUS.
B. Implement RADIUS over its native UDP using TLS for protection.
C. Implement RADIUS over TCP using TLS for protection.
D. Use an AES256 pre-shared cipher between devices.

**Correct Answer:** C

**Explanation:** RADIUS supports TLS over TCP. RADIUS does not have a supported TLS mode over UDP. AES pre-shared symmetric ciphers are not a supported solution and would be very difficult to both implement and maintain in a large environment, and the built-in encryption in RADIUS only protects passwords.

---

## Q73
**Question:** Jim wants to allow cloud-based applications to act on his behalf to access information from other sites. Which of the following tools can allow that?

A. Kerberos
B. OAuth
C. OpenID
D. LDAP

**Correct Answer:** B

**Explanation:** OAuth provides the ability to access resources from another service and would meet Jim’s needs. OpenID would allow him to use an account from another service with his application, and Kerberos and LDAP are used more frequently for in-house services.

---

## Q74
**Question:** Ben's organization has had an issue with unauthorized access to applications and workstations during the lunch hour when employees aren't at their desk. What are the best types of session management solutions for Ben to recommend to help prevent this type of access?

A. Use session IDs for all access and verify system IP addresses of all workstations.
B. Set session time-outs for applications and use password-protected screensavers with inactivity time-outs on workstations.
C. Use session IDs for all applications, and use password protected screensavers with inactivity time-outs on workstations.
D. Set session time-outs for applications and verify system IP addresses of all workstations.

**Correct Answer:** B

**Explanation:** Since physical access to the workstations is part of the problem, setting application time-outs and password-protected screensavers with relatively short inactivity time-outs can help prevent unauthorized access. Using session IDs for all applications and verifying system IP addresses would be helpful for online attacks against applications.

---

## Q75
**Question:** Match each of the numbered security controls listed with exactly one of the lettered categories shown. Choose the category that best describes each control. You may use each control category once, more than once, or not at all.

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

**Correct Answer:** 1=B, 2=A, 3=C, 4=B, 5=B

**Explanation:** The security controls match with the categories as follows: 1.   Password: B. Technical. 2.   Account reviews: A. Administrative. 3.   Badge readers: C. Physical. 4.   MFA: B. Technical. 5.   IDP: B. Technical. Passwords, multifactor authentication (MFA) techniques, and intrusion prevention systems (IPS) are all examples of technical controls. Account reviews are an administrative control, while using badges to control access is a physical control.

---

## Q76
**Question:** The financial services company that Susan works for provides a web portal for its users. When users need to verify their identity, the company uses information from third-party sources to ask questions based on their past credit reports, such as "Which of the following streets did you live on in 2007?" What process is Susan's organization using?

A. Identity proofing
B. Password verification
C. Authenticating with Type 2 authentication factor
D. Out-of-band identity proofing

**Correct Answer:** A

**Explanation:** Verifying information that an individual should know about themselves using third-party factual information (a Type 1 authentication factor) is sometimes known as dynamic knowledge-based authentication and is a type of identity proofing. Out-of-band identity proofing would use another means of contacting the user, like a text message or phone call, and password verification requires a password.

---

## Q77
**Question:** The United States (U.S.) government CAC is an example of what form of Type 2 authentication factor?

A. A token
B. A biometric identifier
C. A smart card
D. A PIV

**Correct Answer:** C

**Explanation:** The US government’s Common Access Card is a smart card. The US government also issues PIV cards, or personal identity verification cards.

---

## Q78
**Question:** What authentication technology can be paired with OAuth to perform identity verification and obtain user profile information using a RESTful API?

A. SAML
B. Shibboleth
C. OpenID Connect
D. Higgins

**Correct Answer:** C

**Explanation:** OpenID Connect is a RESTful, JSON-based authentication protocol that, when paired with OAuth, can provide identity verification and basic profile information. SAML is the Security Assertion Markup Language, Shibboleth is a federated identity solution designed to allow web-based SSO, and Higgins is an open-source project designed to provide users with control over the release of their identity information.

---

## Q79
**Question:** Jim has Secret clearance and is accessing files that use a mandatory access control scheme to apply the Top Secret, Secret, Confidential, and Unclassified label scheme. What classification levels of data can he access, provided that he has a valid need-to-know?

A. Top Secret and Secret
B. Secret, Confidential, and Unclassified
C. Secret data only
D. Secret and Unclassified

**Correct Answer:** C

**Explanation:** In a mandatory access control system, classifications do not have to include rights to lower levels. This means that the only label we can be sure Jim has rights to is Secret. Despite that it is unclassified, Unclassified data remains a different label, and Jim may not be authorized to access it.

---

## Q80
**Question:** The security administrators at the company that Susan works for have configured the workstation she uses to allow her to log in only during her work hours. What type of access control best describes this limitation?

A. Constrained interface
B. Context-dependent control
C. Content-dependent control
D. Least privilege

**Correct Answer:** B

**Explanation:** Time-based controls are an example of context-dependent controls. A constrained interface would limit what Susan was able to do in an application or system interface, while content-dependent control would limit her access to content based on her role or rights. Least privilege is used to ensure that subjects only receive the rights they need to perform their role.

---

## Q81
**Question:** Match each of the numbered authentication techniques with the appropriate lettered category. Each technique should be matched with exactly one category. Each category may be used once, more than once, or not at all.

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

**Correct Answer:** 1=B, 2=A, 3=C, 4=A, 5=C

**Explanation:** The security controls match with the categories as follows: 1.   Password: B. Something you know. 2.   ID card: A. Something you have. 3.   Retinal scan: C. Something you are. 4.   Smartphone token: A. Something you have. 5.   Fingerprint analysis: C. Something you are.

---

## Q82
**Question:** Which of the following is not an access control layer?

A. Physical
B. Policy
C. Administrative
D. Technical

**Correct Answer:** B

**Explanation:** Policy is a subset of the administrative layer of access controls. Administrative, technical, and physical access controls all play an important role in security.

---

## Q83
**Question:** Ben uses a software-based token that changes its code every minute. What type of token is he using?

A. Asynchronous
B. Smart card
C. Synchronous
D. Static

**Correct Answer:** C

**Explanation:** Synchronous soft tokens, such as Google Authenticator, use a time-based algorithm that generates a constantly changing series of codes. Asynchronous tokens typically require a challenge to be entered on the token to allow it to calculate a response, which the server compares to the response it expects. Smartcards typically present a certificate but may have other token capabilities built in. Static tokens are physical devices that can contain credentials and include smart cards and memory cards.

---

## Q84
**Question:** What type of token-based authentication system uses a challenge/response process in which the challenge has to be entered on the token?

A. Asynchronous
B. Smart card
C. Synchronous
D. RFID

**Correct Answer:** A

**Explanation:** Asynchronous tokens use a challenge/response process in which the system sends a challenge and the user responds with a PIN and a calculated response to the challenge. The server performs the same calculations, and if both match, it authenticates the user. Synchronous tokens use a time-based calculation to generate codes. Smart cards are paired with readers and don’t need to have challenges entered, and RFID devices are not used for challenge/response tokens.

---

**Scenario for Q85-87:** Ben's organization is adopting biometric authentication for its high-security building's access control system. The accompanying chart plots Percent on the vertical axis against Sensitivity on the horizontal axis. The FAR curve begins high at low sensitivity and falls as sensitivity increases; the FRR curve begins low and rises as sensitivity increases. The two curves intersect near the middle of the chart. Point A is marked at that intersection of the FAR and FRR curves. Point B is marked to the left of the intersection, at a lower sensitivity setting where the FAR curve is still high and the FRR curve is still low.

---

## Q85
**Question:** (Ben's biometric authentication scenario) Ben's company is considering configuring its systems to work at the level shown by point A on the diagram — the point where the FAR and FRR curves intersect. To what level is it setting the sensitivity?

A. The FRR crossover
B. The FAR point
C. The CER
D. The CFR

**Correct Answer:** C

**Explanation:** The crossover error rate is the point where false acceptance rate and false rejection rate cross over and is a standard assessment used to compare the accuracy of biometric devices.

---

## Q86
**Question:** (Ben's biometric authentication scenario) At point B — the lower sensitivity setting left of the crossover, where the FAR curve remains high — what problem is likely to occur?

A. False acceptance will be very high.
B. False rejection will be very high.
C. False rejection will be very low.
D. False acceptance will be very low.

**Correct Answer:** A

**Explanation:** At point B, the false acceptance rate, or FAR, is quite high, while the false rejection rate, or FRR, is relatively low. This may be acceptable in some circumstances, but in organizations where a false acceptance can cause a major problem, it is likely that they should instead choose a point to the right of point A.

---

## Q87
**Question:** (Ben's biometric authentication scenario) What should Ben do if the FAR and FRR shown in this diagram does not provide an acceptable performance level for his organization's needs?

A. Adjust the sensitivity of the biometric devices.
B. Assess other biometric systems to compare them.
C. Move the CER.
D. Adjust the FRR settings in software.

**Correct Answer:** B

**Explanation:** CER is a standard used to assess biometric devices. If the CER for this device does not fit the needs of the organization, Ben should assess other biometric systems to find one with a lower CER. Sensitivity is already accounted for in CER charts, and moving the CER isn’t something Ben can do. FRR is not a setting in software, so Ben can’t use that as an option either.

---

## Q88
**Question:** What LDAP authentication mode can provide secure authentication?

A. Anonymous
B. SASL
C. Simple
D. S-LDAP

**Correct Answer:** B

**Explanation:** The Simple Authentication and Security Layer (SASL) for LDAP provides support for a range of authentication types, including secure methods. Anonymous authentication does not require or provide security, and simple authentication can be tunneled over SSL or TLS but does not provide security by itself. S-LDAP is not an LDAP protocol.

---

## Q89
**Question:** Which of the following Type 3 authenticators is appropriate to use by itself rather than in combination with other biometric factors?

A. Voice pattern recognition
B. Hand geometry
C. Palm scans
D. Heart/pulse patterns

**Correct Answer:** C

**Explanation:** Palm scans compare the vein patterns in the palm to a database to authenticate a user. Vein patterns are unique, and this method is a better single-factor authentication method than voice pattern recognition, hand geometry, and pulse patterns, each of which can be more difficult to uniquely identify between individuals or can be fooled more easily.

---

## Q90
**Question:** What danger is created by allowing the OpenID relying party to control the connection to the OpenID provider?

A. It may cause incorrect selection of the proper OpenID provider.
B. It creates the possibility of a phishing attack by sending data to a fake OpenID provider.
C. The relying party may be able to steal the client's username and password.
D. The relying party may not send a signed assertion.

**Correct Answer:** B

**Explanation:** Allowing the relying party to provide the redirect to the OpenID provider could allow a phishing attack by directing clients to a fake OpenID provider that can capture valid credentials. Since the OpenID provider URL is provided by the client, the relying party cannot select the wrong provider. The relying party never receives the user’s password, which means that they can’t steal it. Finally, the relying party receives the signed assertion but does not send one.

---

## Q91
**Question:** Jim is implementing a cloud identity solution for his organization. What type of technology is he putting in place?

A. Identity as a service
B. Employee ID as a service
C. Cloud-based RADIUS
D. OAuth

**Correct Answer:** A

**Explanation:** IDaaS, or identity as a service, provides an identity platform as a third-party service. This can provide benefits including integration with cloud services and removing overhead for maintenance of traditional on-premises identity systems, but it can also create risk due to third-party control of identity services and reliance on an offsite identity infrastructure.

---

## Q92
**Question:** RAID-5 is an example of what type of control?

A. Administrative
B. Recovery
C. Compensation
D. Logical

**Correct Answer:** B

**Explanation:** Drives in a RAID-5 array are intended to handle failure of a drive. This is an example of a recovery control, which is used to return operations to normal function after a failure. Administrative controls are policies and procedures. Compensation controls help cover for issues with primary controls or improve them. Logical controls are software and hardware mechanisms used to protect resources and systems.

---

## Q93
**Question:** When Alex, as one of many users on a Linux server, runs "chmod 731 alex.txt" and the resulting listing shows the file alex.txt owned by user alex with permissions -rwx-wx--x, what type of access control model is he leveraging?

A. Role Based Access Control
B. Rule-based Access control
C. Mandatory Access Control (MAC)
D. Discretionary Access Control (DAC)

**Correct Answer:** D

**Explanation:** The Linux filesystem allows the owners of objects to determine the access rights that subjects have to them. This means that it is a discretionary access control. If the system enforced a role-based access control, Alex wouldn’t set the controls; they would be set based on the roles assigned to each subject. A rule-based access control system would apply rules throughout the system, and a mandatory access control system uses classification labels.

---

## Q94
**Question:** What open protocol was designed to replace RADIUS—including support for additional commands and protocols, replacing UDP traffic with TCP, and providing for extensible commands—but does not preserve backward compatibility with RADIUS?

A. TACACS
B. RADIUS-NG
C. Kerberos
D. Diameter

**Correct Answer:** D

**Explanation:** Diameter was designed to provide enhanced, modern features to replace RADIUS. Diameter provides better reliability and a broad range of improved functionality. RADIUS-NG does not exist, Kerberos is not a direct competitor for RADIUS, and TACACS is not an open protocol.

---

## Q95
**Question:** LDAP distinguished names (DNs) are made up of comma-separated components called relative distinguished names (RDNs) that have an attribute name and a value. DNs become less specific as they progress from left to right. Which of the following LDAP DNs best fits this rule?

A. uid=ben,ou=sales,dc=example,dc=com
B. uid=ben,dc=com,dc=example
C. dc=com,dc=example,ou=sales,uid=ben
D. ou=sales,dc=com,dc=example

**Correct Answer:** A

**Explanation:** In this example, uid=ben,ou=sales,dc=example,dc=com, the items proceed from most specific to least specific (broadest) from left to right, as required by a DN.

---

## Q96
**Question:** Susan is troubleshooting Kerberos authentication problems with symptoms including TGTs that are not accepted as valid and an inability to receive new tickets. If the system she is troubleshooting is properly configured for Kerberos authentication, her username and password are correct, and her network connection is functioning, what is the most likely issue?

A. The Kerberos server is offline.
B. There is a protocol mismatch.
C. The client's TGTs have been marked as compromised and de-authorized.
D. The Kerberos server and the local client's time clocks are not synchronized.

**Correct Answer:** D

**Explanation:** Kerberos relies on properly synchronized time on each end of a connection to function. If the local system time is more than five minutes out of sync, valid TGTs will be invalid and the system won’t receive any new tickets.

---

## Q97
**Question:** Kerberos, KryptoKnight, and SESAME are all examples of what type of system?

A. SSO
B. PKI
C. CMS
D. Directory

**Correct Answer:** A

**Explanation:** Kerberos, KryptoKnight, and SESAME are all single sign-on, or SSO, systems. PKI systems are public key infrastructure systems, CMS systems are content management systems, and LDAP and other directory servers provide information about services, resources, and individuals.

---

## Q98
**Question:** Which of the following access control categories would not include a door lock?

A. Physical
B. Directive
C. Preventative
D. Deterrent

**Correct Answer:** B

**Explanation:** Locks can be preventative access controls by stopping unwanted access, can deter potential intruders by making access difficult, and are physical access controls. They are not directive controls because they don’t control the actions of subjects.

---

## Q99
**Question:** What authentication protocol does Windows use by default for Active Directory systems?

A. RADIUS
B. Kerberos
C. OAuth
D. TACACS+

**Correct Answer:** B

**Explanation:** Windows uses Kerberos for authentication. RADIUS is typically used for wireless networks, modems, and network devices, while OAuth is primarily used for web applications. TACACS+ is used for network devices.

---

## Q100
**Question:** Alex configures his LDAP server to provide services on 636 and 3269. What type of LDAP services has he configured based on LDAP's default ports?

A. Unsecure LDAP and unsecure global directory
B. Unsecure LDAP and secure global directory
C. Secure LDAP and secure global directory
D. Secure LDAP and unsecure global directory

**Correct Answer:** C

**Explanation:** The default ports for SSL/TLS LDAP directory information and global catalog services are 636 and 3269, respectively. Unsecure LDAP uses 389, and unsecure global directory services use 3268.

---
