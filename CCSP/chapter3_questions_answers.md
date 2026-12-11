# Chapter 3: Cloud Platform and Infrastructure Security (Domain 3) — Questions, Answers, Explanations

Source: "CCSP Official (ISC)2 Practice Tests" (2018) — questions only. For personal study.
The book's answer key was not available: answers and explanations here are independently written.
Where you see "⚠️ Less certain", read the reason before relying on it.

---

## Q1
**Question:** You are in charge of creating the business continuity and disaster recovery (BCDR) plan and procedures for your organization. Your organization has its production environment hosted in a cloud environment. You are considering using cloud backup services for your BCDR purposes as well. What would probably be the best strategy for this approach, in terms of redundancy and resiliency?

A. Have your cloud provider also provide BCDR backup
B. Keep a BCDR backup on the premises of your corporate headquarters
C. Use another cloud provider for the BCDR backup
D. Move your production environment back into your corporate premises, and use your cloud provider to host your BCDR backup

**Correct Answer:** C

**Explanation:** Don't put all your eggs in one basket. If one provider has a bad day, the copy at another provider is still safe. Test recovery against a realistic failure boundary. Backups in another location still depend on working credentials, encryption keys, network access, and a usable restore procedure.

---

## Q2
**Question:** You are in charge of creating the BCDR plan and procedures for your organization. You decide to have a tabletop test of the BCDR activity. Which of the following will offer the value during the test?

A. Have all participants conduct their individual activities via remote meeting technology
B. Task a moderator well-versed in BCDR actions to supervise and present scenarios to the participants, including randomized special events
C. Provide copies of the BCDR policy to all participants
D. Allow all users in your organization to participate

**Correct Answer:** B

**Explanation:** A good game leader who knows the rules and adds surprises makes pretend practice feel real, so people learn more. Test recovery against a realistic failure boundary. Backups in another location still depend on working credentials, encryption keys, network access, and a usable restore procedure.

---

## Q3
**Question:** You are in charge of creating the BCDR plan and procedures for your organization. Your organization has its production environment hosted by a cloud provider, and you have appropriate protections in place. Which of the following is a significant consideration for your BCDR backup?

A. Enough personnel at the BCDR recovery site to ensure proper operations
B. Good cryptographic key management
C. Access to the servers where the BCDR backup is stored
D. Forensic analysis capabilities

**Correct Answer:** B

**Explanation:** Your backup is in a locked box. If you lose the key during the emergency, the backup is useless. Test recovery against a realistic failure boundary. Backups in another location still depend on working credentials, encryption keys, network access, and a usable restore procedure.

---

## Q4
**Question:** You are in charge of creating the BCDR plan and procedures for your organization. You are going to conduct a full test of the BCDR plan. Which of the following strategies is an optimum technique to avoid major issues?

A. Have another full backup of the production environment stored prior to the test
B. Assign all personnel roles to perform during the test
C. Have the cloud provider implement a simulated disaster at a random moment in order to maximize realistic testing
D. Have your regulators present at the test so they can monitor performance

**Correct Answer:** A

**Explanation:** A full test can really break things. Make a safe extra copy first, like saving your video game before the boss fight. Test recovery against a realistic failure boundary. Backups in another location still depend on working credentials, encryption keys, network access, and a usable restore procedure.

---

## Q5
**Question:** A SAML identity assertion token uses the ________ protocol.

A. XML
B. HTTP
C. HTML
D. ASCII

**Correct Answer:** A

**Explanation:** SAML messages are written in XML, a language of labeled tags, like notes with name stickers on every part. XML represents structured data using named elements and attributes. A SOAP envelope and a SAML assertion can both use XML while serving different purposes.

---

## Q6
**Question:** The minimum essential characteristics of a cloud data center are often referred to as “ping, power, pipe.” What does this term mean?

A. Remote access for customer to racked devices in the data center; electrical utilities; connectivity to an Internet service provider (ISP)/the Internet
B. Application suitability; availability; connectivity
C. IaaS; SaaS; PaaS
D. Anti-malware tools; controls against DDoS attacks; physical/environmental security controls, including fire suppression

**Correct Answer:** A

**Explanation:** Ping is reaching your computers from far away, power is electricity, and pipe is the Internet line. A data center needs all three. A provider may operate the facility while a carrier supplies connectivity. Redundant servers cannot keep a remote service reachable if all network paths share one failure point.

---

## Q7
**Question:** In order to support all aspects of the CIA triad (confidentiality/integrity/availability), all of the following aspects of a cloud data center need to be engineered with redundancies except ________.

A. Power supply
B. HVAC
C. Administrative offices
D. Internet service provider (ISP)/connectivity lines

**Correct Answer:** C

**Explanation:** Computers need spare power, cooling and Internet. The office where people do paperwork doesn't need a twin. A provider may operate the facility while a carrier supplies connectivity. Redundant servers cannot keep a remote service reachable if all network paths share one failure point.

---

## Q8
**Question:** Who is the cloud carrier?

A. The cloud customer
B. The cloud provider
C. The regulator overseeing the cloud customer’s industry
D. The ISP between the cloud customer and provider

**Correct Answer:** D

**Explanation:** The carrier is the road between you and the cloud: the Internet company that carries the traffic. A provider may operate the facility while a carrier supplies connectivity. Redundant servers cannot keep a remote service reachable if all network paths share one failure point.

---

## Q9
**Question:** Which of the following terms describes a means to centralize logical control of all networked nodes in the environment, abstracted from the physical connections to each?

A. Virtual private network (VPN)
B. Software-defined network (SDN)
C. Access control lists (ACLs)
D. Role-based access control (RBAC)

**Correct Answer:** B

**Explanation:** SDN uses one smart brain to direct all the network roads by software, without touching the cables. In software-defined networking, applications express desired behavior to a controller. The controller translates that intent into forwarding rules enforced by network devices.

---

## Q10
**Question:** In software-defined networking (SDN), the northbound interface (NBI) usually handles traffic between the ________ and ________.

A. Cloud customer; ISP
B. SDN controllers; SDN applications
C. Cloud provider; ISP
D. Router; host

**Correct Answer:** B

**Explanation:** Northbound means going "up" from the controller (the brain) to the apps that tell it what's needed. In software-defined networking, applications express desired behavior to a controller. The controller translates that intent into forwarding rules enforced by network devices.

---

## Q11
**Question:** Software-defined networking (SDN) allows network administrators/architects to perform all the following functions except ________.

A. Reroute traffic based on current customer demand
B. Create logical subnets without having to change any actual physical connections
C. Filter access to resources based on specific rules or settings
D. Deliver streaming media content in an efficient manner by placing it closer to the end user

**Correct Answer:** D

**Explanation:** Placing videos closer to viewers is the job of a CDN. SDN steers, divides and filters traffic. In software-defined networking, applications express desired behavior to a controller. The controller translates that intent into forwarding rules enforced by network devices.

---

## Q12
**Question:** Which of the following is a device specially purposed to handle the issuance, distribution, and storage of cryptographic keys?

A. Key management box (KMB)
B. Hardware security module (HSM)
C. Ticket-granting ticket (TGT)
D. Trusted computing base (TCB)

**Correct Answer:** B

**Explanation:** An HSM is a strong little safe that makes, gives out and stores secret keys. Protecting keys includes controlling which callers may use them. A hardware security module can perform cryptographic operations without exporting the private key.

---

## Q13
**Question:** When discussing the cloud, we often segregate the data center into the terms compute, storage, and networking. Compute is made up of ________ and ________.

A. Routers; hosts
B. Application programming interface (APIs); Northbound interface (NBIs)
C. Central processing unit (CPU); Random-access memory (RAM)
D. Virtualized; actual hardware devices

**Correct Answer:** C

**Explanation:** Compute is thinking power: the CPU is the brain and RAM is the desk space it works on. A reservation establishes a minimum allocation, a limit caps consumption, and shares influence relative priority during contention.

---

## Q14
**Question:** All of the following can be used to properly apportion cloud resources except ________.

A. Reservations
B. Shares
C. Cancellations
D. Limits

**Correct Answer:** C

**Explanation:** You share cake using reservations (a promised slice), limits (a biggest slice) and shares (who goes first). Cancellations isn't a way. A reservation establishes a minimum allocation, a limit caps consumption, and shares influence relative priority during contention.

---

## Q15
**Question:** Which of the following is a method for apportioning resources that involves setting guaranteed minimums for all tenants/customers within the environment?

A. Reservations
B. Shares
C. Cancellations
D. Limits

**Correct Answer:** A

**Explanation:** A reservation is a promise: "you'll always get at least this much," like a saved seat. In resource scheduling, a reservation protects a minimum, a limit sets a maximum, and shares influence allocation when workloads compete. Determine which constraint the scenario describes.

---

## Q16
**Question:** Which of the following is a method for apportioning resources that involves setting maximum usage amounts for all tenants/customers within the environment?

A. Reservations
B. Shares
C. Cancellations
D. Limits

**Correct Answer:** D

**Explanation:** A limit is the most you may take, like "no more than three cookies." In resource scheduling, a reservation protects a minimum, a limit sets a maximum, and shares influence allocation when workloads compete. Determine which constraint the scenario describes.

---

## Q17
**Question:** Which of the following is a method for apportioning resources that involves prioritizing resource requests to resolve contention situations?

A. Reservations
B. Shares
C. Cancellations
D. Limits

**Correct Answer:** B

**Explanation:** Shares decide who goes first when everyone wants the same toy at once. In resource scheduling, a reservation protects a minimum, a limit sets a maximum, and shares influence allocation when workloads compete. Determine which constraint the scenario describes.

---

## Q18
**Question:** A bare-metal hypervisor is Type ________.

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** A

**Explanation:** Type 1 sits right on the metal with nothing underneath. That's why it's called bare-metal. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q19
**Question:** A hypervisor that runs inside another operating system (OS) is a Type ________ hypervisor.

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** B

**Explanation:** Type 2 runs on top of another operating system, like a toy house standing on a table. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q20
**Question:** A Type ________ hypervisor is probably more difficult to defend than other hypervisors.

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** B

**Explanation:** Type 2 also has the operating system below it. More parts mean more doors to guard. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q21
**Question:** One of the security challenges of operating in the cloud is that additional controls must be placed on file storage systems because ________.

A. File stores are always kept in plain text in the cloud
B. There is no way to sanitize file storage space in the cloud
C. Virtualization necessarily prevents the use of application-based security controls
D. Virtual machines are stored as snapshotted files when not in use

**Correct Answer:** D

**Explanation:** A sleeping virtual machine is just a file. If someone steals the file, they steal the whole computer, so files need guarding. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q22
**Question:** What is the main reason virtualization is used in the cloud?

A. VMs are easier to administer
B. If a VM is infected with malware, it can be easily replaced
C. With VMs, the cloud provider does not have to deploy an entire hardware device for every new user
D. VMs are easier to operate than actual devices

**Correct Answer:** C

**Explanation:** One big machine can pretend to be many small ones, so the provider needn't buy a machine for each guest. That saves money. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q23
**Question:** Orchestrating resource calls is the job of the ________.

A. Administrator
B. Router
C. VM
D. Hypervisor

**Correct Answer:** D

**Explanation:** The hypervisor is the traffic officer deciding which virtual machine gets the computer's power. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q24
**Question:** Which of the following terms describes a cloud storage area that uses a file system/ hierarchy?

A. Volume storage
B. Object storage
C. Logical unit number (LUN)
D. Block storage

**Correct Answer:** B

**Explanation:** A native directory hierarchy normally indicates file storage. Object stores generally address objects by key, although a client may display common key prefixes as folders. The keyed answer assumes a folder-like object interface; file storage is missing from the choices.

---

## Q25
**Question:** Typically, which form of cloud storage is used in the near term for snapshotted virtual machine (VM) images?

A. Volume storage
B. Object storage
C. Logical unit number (LUN)
D. Block storage

**Correct Answer:** B

**Explanation:** A snapshot is a whole saved file, so it's kept as an object on the file shelf.

**⚠️ Less certain:** Practice varies by platform; object storage is the usual textbook answer.

---

## Q26
**Question:** Who operates the management plane?

A. Regulators
B. End consumers
C. Privileged users
D. Privacy data subjects

**Correct Answer:** C

**Explanation:** The management plane is the control room of the cloud. Only trusted people with special rights may enter. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q27
**Question:** What is probably the optimum way to avoid vendor lock-in?

A. Use non-proprietary data formats
B. Use industry-standard media
C. Use strong cryptography
D. Use favorable contract language

**Correct Answer:** A

**Explanation:** If your toys fit only one brand's box, you're stuck. Using common formats lets you move anywhere. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q28
**Question:** Who will determine whether your organization’s cloud migration is satisfactory from a compliance perspective?

A. The cloud provider
B. The cloud customer
C. The regulator(s)
D. The Internet service provider (ISP)

**Correct Answer:** C

**Explanation:** The regulator is the referee. Others can have opinions, but the referee decides whether you followed the rules. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q29
**Question:** What is probably the best way to avoid problems associated with vendor lockout?

A. Use strong contract language
B. Use nonproprietary data and media formats
C. Use strong cryptography
D. Use another provider for backup purposes

**Correct Answer:** D

**Explanation:** Lock-out means the provider disappears. Having your copy with someone else means you still have your things. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q30
**Question:** In a managed cloud services arrangement, who creates governance that will determine which controls are selected for the environment and how they are deployed?

A. The cloud provider
B. The cloud customer
C. The regulator(s)
D. The end user

**Correct Answer:** B

**Explanation:** The customer sets governance requirements for its own organization. The provider can operate controls under the agreement. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q31
**Question:** What is the term that describes the situation when a malicious user/attacker can exit the restrictions of a virtual machine (VM) and access another VM residing on the same host?

A. Host escape
B. Guest escape
C. Provider exit
D. Escalation of privileges

**Correct Answer:** B

**Explanation:** Guest escape is a hotel guest sneaking from their room into another guest's room. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q32
**Question:** What is the term that describes the situation when a malicious user/attacker can exit the restrictions of a single host and access other nodes on the network?

A. Host escape
B. Guest escape
C. Provider exit
D. Escalation of privileges

**Correct Answer:** A

**Explanation:** Host escape is worse: getting out of the whole hotel building and into other buildings. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q33
**Question:** ________ is/are probably the main cause of virtualization sprawl.

A. Malicious attackers
B. Lack of provider controls
C. Lack of customer controls
D. Ease of use

**Correct Answer:** D

**Explanation:** Making a virtual machine takes just a click, so people make too many, like making endless paper planes. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q34
**Question:** Sprawl is mainly a(n) ________ problem.

A. Technical
B. External
C. Management
D. Logical

**Correct Answer:** C

**Explanation:** The computers work fine; nobody is counting them. Good rules from managers fix it. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q35
**Question:** Which of the following risks exists in the legacy environment but is dramatically increased by moving into the cloud?

A. Physical security breaches
B. Loss of utility power
C. Financial upheaval
D. Man-in-the-middle attacks

**Correct Answer:** D

**Explanation:** In the cloud, your messages travel far, so someone in the middle has many more chances to listen in. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q36
**Question:** A fundamental aspect of security principles, ________ should be implemented in the cloud as well as in legacy environments.

A. Continual uptime
B. Defense in depth
C. Multifactor authentication
D. Separation of duties

**Correct Answer:** B

**Explanation:** Use many layers of protection, like a fence, a door, a lock and a dog. If one fails, the others still help. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q37
**Question:** From a security perspective, automation of configuration aids in ________.

A. Enhancing performance
B. Reducing potential attack vectors
C. Increasing ease of use of the systems
D. Reducing need for administrative personnel

**Correct Answer:** B

**Explanation:** When machines set themselves up the same correct way each time, there are fewer mistakes for thieves to use. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q38
**Question:** ________ is the most prevalent protocol used in identity federation.

A. HTTP
B. SAML
C. FTP
D. WS-Federation

**Correct Answer:** B

**Explanation:** SAML is the most common way for organizations to trust each other's logins. A SAML identity provider issues assertions to a relying service. The service checks the issuer, audience, validity period, and signature before relying on the assertion.

---

## Q39
**Question:** A user signs on to a cloud-based social media platform. In another browser tab, the user finds an article worth posting to the social media platform. The user clicks on the platform’s icon listed on the article’s website, and the article is automatically posted to the user’s account on the social media platform. This is an example of what?

A. Single sign-on
B. Insecure direct identifiers
C. Identity federation
D. Cross-site scripting

**Correct Answer:** C

**Explanation:** Two different websites share trust in your identity, so one can post to the other for you. That's federation.

**⚠️ Less certain:** Single sign-on feels similar, but it crosses organizations.

---

## Q40
**Question:** A group of clinics decides to create an identification federation for their users (medical providers and clinicians). If they opt to review each other, for compliance with security governance and standards they all find acceptable, what is this federation model called?

A. Cross-certification
B. Proxy
C. Single sign-on
D. Regulated

**Correct Answer:** A

**Explanation:** In cross-certification, each member checks every other member, like friends checking each other's homework. Federation lets a service rely on identity assertions from a trusted issuer. The service still decides which resources that identity may access.

---

## Q41
**Question:** A group of clinics decide to create an identification federation for their users (medical providers and clinicians). If they opt to hire a third party to review each organization, for compliance with security governance and standards they all find acceptable, what is this federation model called?

A. Cross-certification
B. Proxy
C. Single sign-on
D. Regulated

**Correct Answer:** B

**Explanation:** In the proxy model, everyone trusts one outside checker, like a teacher grading all the papers. Federation lets a service rely on identity assertions from a trusted issuer. The service still decides which resources that identity may access.

---

## Q42
**Question:** A group of clinics decides to create an identification federation for their users (medical providers and clinicians). If they opt to use the web of trust model for federation, who is/are the identity provider(s)?

A. Each organization
B. A trusted third party
C. The regulator overseeing their industry
D. All of their patients

**Correct Answer:** A

**Explanation:** In a web of trust, each clinic vouches for its own people, so each is an identity provider. Federation lets a service rely on identity assertions from a trusted issuer. The service still decides which resources that identity may access.

---

## Q43
**Question:** A group of clinics decides to create an identification federation for their users (medical providers and clinicians). If they opt to use the web of trust model for federation, who is/are the service providers?

A. Each organization
B. A trusted third party
C. The regulator overseeing their industry
D. All of their patients

**Correct Answer:** A

**Explanation:** Each clinic also offers its own services to the others' people, so each is a service provider too. Federation lets a service rely on identity assertions from a trusted issuer. The service still decides which resources that identity may access.

---

## Q44
**Question:** A group of clinics decides to create an identification federation for their users (medical providers and clinicians). In this federation, all of the participating organizations would need to be in compliance with what US federal regulation?

A. Gramm-Leach-Bliley Act (GLBA)
B. Family and Medical Leave Act (FMLA)
C. Payment Card Industry Data Security Standard (PCI DSS)
D. Health Information Portability and Accountability Act (HIPAA)

**Correct Answer:** D

**Explanation:** Clinics hold health information, and HIPAA is the American health privacy law. Federation lets a service rely on identity assertions from a trusted issuer. The service still decides which resources that identity may access.

---

## Q45
**Question:** What is the process of granting access to resources?

A. Identification
B. Authentication
C. Authorization
D. Federation

**Correct Answer:** C

**Explanation:** Authorization is giving permission to use something, like getting a hall pass. Authorization evaluates an action against permissions and context. A valid login can therefore succeed while a request to read a particular record is denied.

---

## Q46
**Question:** The process of identity management includes all the following elements except ________.

A. Provisioning
B. Maintenance
C. Deprovisioning
D. Redaction

**Correct Answer:** D

**Explanation:** Redaction means blacking out words. Managing identities means creating, caring for and removing accounts. Provision access to an identified owner for an approved purpose. Reviews and revocation keep that decision aligned with current roles and devices.

---

## Q47
**Question:** Which organizational entity usually performs the verification part of the provisioning element of the identification process?

A. IT
B. Security
C. HR
D. Sales

**Correct Answer:** C

**Explanation:** HR checks that you're really who you say you are when you're hired. Provision access to an identified owner for an approved purpose. Reviews and revocation keep that decision aligned with current roles and devices.

---

## Q48
**Question:** Of the following options, which is a reason cloud data center audits are often less trustworthy than legacy audits?

A. Data in the cloud can’t be audited
B. Controls in the cloud can’t be audited
C. Getting physical access can be difficult
D. There are no regulators for cloud operations

**Correct Answer:** C

**Explanation:** An inspector can't easily walk into the cloud provider's building, so it's harder to check in person. An audit conclusion is limited by its scope and the evidence the auditor could examine. Check exclusions and customer responsibilities before relying on a provider report.

---

## Q49
**Question:** Of the following options, which is a reason cloud data center audits are often less trustworthy than legacy audits?

A. Cryptography is present
B. Auditors don’t like the cloud
C. Cloud equipment is resistant to audit
D. They often rely on data the provider chooses to disclose

**Correct Answer:** D

**Explanation:** It's like a student grading themselves and choosing which answers to show. You see only what the provider shares. An audit conclusion is limited by its scope and the evidence the auditor could examine. Check exclusions and customer responsibilities before relying on a provider report.

---

## Q50
**Question:** Of the following options, which is a reason cloud data center audits are often less trustworthy than audits in standard data centers?

A. They frequently rely on third parties
B. The standards are too difficult to follow
C. The paperwork is cumbersome
D. There aren’t enough auditors

**Correct Answer:** A

**Explanation:** You depend on other people's checking instead of your own eyes, which is harder to trust completely. An audit conclusion is limited by its scope and the evidence the auditor could examine. Check exclusions and customer responsibilities before relying on a provider report.

---

## Q51
**Question:** The cloud customer will usually not have physical access to the cloud data center. This enhances security by ________.

A. Reducing the need for qualified personnel
B. Limiting access to sensitive information
C. Reducing jurisdictional exposure
D. Ensuring statutory compliance

**Correct Answer:** B

**Explanation:** If nobody can walk in, nobody can peek. Keeping the building's visitors few protects everyone's secrets. An audit conclusion is limited by its scope and the evidence the auditor could examine. Check exclusions and customer responsibilities before relying on a provider report.

---

## Q52
**Question:** Which of the following controls would be useful to build into a virtual machine baseline image for a cloud environment?

A. GPS tracking/locator
B. Automated vulnerability scan on system startup
C. Access control list of authorized personnel
D. Write protection

**Correct Answer:** B

**Explanation:** Make each new machine check itself for weak spots when it wakes up, like a morning health check. Image validation checks the approved starting state, while runtime checks detect later drift. Recording the image version and instance identifier makes the results traceable.

---

## Q53
**Question:** Which of the following controls would be useful to build into a virtual machine baseline image for a cloud environment?

A. Automatic registration with the configuration management system
B. Enhanced user training and awareness media
C. Mechanisms that prevent the file from being copied
D. Keystroke loggers

**Correct Answer:** A

**Explanation:** Each new machine signs itself into the class list, so none is forgotten. Image validation checks the approved starting state, while runtime checks detect later drift. Recording the image version and instance identifier makes the results traceable.

---

## Q54
**Question:** Virtual machine (VM) configuration management (CM) tools should probably include ________.

A. Biometric recognition
B. Anti-tampering mechanisms
C. Log file generation
D. Hackback capabilities

**Correct Answer:** C

**Explanation:** Tools should keep a diary of what changed and when. Then you can find what went wrong. Image validation checks the approved starting state, while runtime checks detect later drift. Recording the image version and instance identifier makes the results traceable.

---

## Q55
**Question:** Using a virtual machine baseline image could be very useful for which of the following options?

A. Physical security
B. Auditing
C. Training
D. Customization

**Correct Answer:** B

**Explanation:** The baseline is the perfect example picture. Auditors compare real machines with it to spot differences. Image validation checks the approved starting state, while runtime checks detect later drift. Recording the image version and instance identifier makes the results traceable.

---

## Q56
**Question:** What can be revealed by an audit of a baseline virtual image, used in a cloud environment?

A. Possible intrusions after they have happened
B. Potential criminal activity before it occurs
C. Whether necessary security controls are in place and functioning properly
D. Lack of user training and awareness

**Correct Answer:** C

**Explanation:** Checking the master copy shows if the right protections are built in and working. Image validation checks the approved starting state, while runtime checks detect later drift. Recording the image version and instance identifier makes the results traceable.

---

## Q57
**Question:** Using one cloud provider for your operational environment and another for your BCDR backup will also give you the additional benefit of ________.

A. Allowing any custom VM builds you use to be instantly ported to another environment
B. Avoiding vendor lock-in/lockout
C. Increased performance
D. Lower cost

**Correct Answer:** B

**Explanation:** With two providers you're not stuck with one, and not lost if one shuts. A fast restore still depends on connectivity, credentials, and people able to operate the recovery environment. Losing any one of those dependencies can delay an otherwise healthy backup service.

---

## Q58
**Question:** Having your BCDR backup stored with the same cloud provider as your production environment can help you ________.

A. Maintain regulatory compliance
B. Spend less of your budget on traveling
C. Train your users about security awareness
D. Recover quickly from minor incidents

**Correct Answer:** D

**Explanation:** If your backup is next door, small problems are fixed fast. A fast restore still depends on connectivity, credentials, and people able to operate the recovery environment. Losing any one of those dependencies can delay an otherwise healthy backup service.

---

## Q59
**Question:** If you use the cloud for BCDR purposes, even if you don’t operate your production environment in the cloud, you can cut costs by eliminating your ________.

A. Security personnel
B. BCDR policy
C. Old access credentials
D. Need for a physical hot site/warm site

**Correct Answer:** D

**Explanation:** You don't need to rent an empty spare office with computers. The cloud is your spare place. A fast restore still depends on connectivity, credentials, and people able to operate the recovery environment. Losing any one of those dependencies can delay an otherwise healthy backup service.

---

## Q60
**Question:** If the cloud is used for BCDR purposes, the loss of ________ could gravely affect your organization’s RTO.

A. The cloud server
B. A specific VM
C. Your policy and contract documentation
D. ISP connectivity

**Correct Answer:** D

**Explanation:** Without your Internet line you can't reach the cloud, so recovery takes much longer. A fast restore still depends on connectivity, credentials, and people able to operate the recovery environment. Losing any one of those dependencies can delay an otherwise healthy backup service.

---

## Q61
**Question:** What is the most important asset to protect in cloud BCDR activities?

A. Intellectual property
B. Hardware at the cloud data center
C. Personnel
D. Data on portable media

**Correct Answer:** C

**Explanation:** People matter most, always. Computers can be replaced, but people can't. A fast restore still depends on connectivity, credentials, and people able to operate the recovery environment. Losing any one of those dependencies can delay an otherwise healthy backup service.

---

## Q62
**Question:** When considering cloud data replication strategies (i.e., whether you are making backups at the block, file, or database level), which element of your organization’s BCDR plan will be most affected by your choice?

A. Recovery time objective
B. Recovery point objective
C. Maximum allowable downtime
D. Mean time to failure

**Correct Answer:** B

**Explanation:** RPO is how much recent work you can lose. How you copy data decides how fresh your copy is. A recovery point objective limits tolerable data loss in time. A recovery time objective limits tolerable restoration time. Test both with an actual restore.

---

## Q63
**Question:** In addition to BCDR, what other benefit can your data archive/backup provide?

A. Physical security enforcement
B. Access control methodology
C. Security control against data breach
D. Identity management testing

**Correct Answer:** C

**Explanation:** If bad people damage or lock your data, a good copy lets you get it back.

**⚠️ Less certain:** The wording is loose; the other choices clearly don't fit.

---

## Q64
**Question:** Which of the following risks is probably most significant when choosing to use one cloud provider for your operational environment and another for BCDR backup/archive?

A. Physical intrusion
B. Proprietary formats/lack of interoperability
C. Vendor lock-in/lockout
D. Natural disasters

**Correct Answer:** B

**Explanation:** Different providers may speak different languages. Your backup may not open at the second one. A recovery contract should identify who can declare failover, which services must work, and when responsibility transfers. An exercise can reveal assumptions missing from the agreement.

---

## Q65
**Question:** Return to normal operations is a phase in BCDR activity when the contingency event is over and regular production can resume. Which of the following can sometimes be the result when the organization uses two different cloud providers for the production and BCDR environments?

A. Both providers are affected by the contingency, extending the time before return to normal can occur
B. The BCDR provider becomes the new normal production environment
C. Regulators will find the organization in violation of compliance guidance
D. All data is lost irretrievably

**Correct Answer:** B

**Explanation:** Sometimes the backup works so well that you stay there. The spare home becomes the real home. A recovery contract should identify who can declare failover, which services must work, and when responsibility transfers. An exercise can reveal assumptions missing from the agreement.

---

## Q66
**Question:** Which of these determines the critical assets, recovery time objective (RTO), and recover point objective (RPO) for BCDR purposes?

A. Business drivers
B. User input
C. Regulator mandate
D. Industry standards

**Correct Answer:** A

**Explanation:** What the business needs decides what's most important and how fast it must be back. A recovery contract should identify who can declare failover, which services must work, and when responsibility transfers. An exercise can reveal assumptions missing from the agreement.

---

## Q67
**Question:** What artifact—which should already exist within the organization—can be used to determine the critical assets necessary to protect in the BCDR activity?

A. Quantitative risk analysis
B. Qualitative risk analysis
C. Business impact analysis
D. Risk appetite

**Correct Answer:** C

**Explanation:** A business impact analysis already lists what matters most, like knowing which toys to save first. A recovery contract should identify who can declare failover, which services must work, and when responsibility transfers. An exercise can reveal assumptions missing from the agreement.

---

## Q68
**Question:** Which of the following is probably the most important element to address if your organization is using two different cloud providers for the production and BCDR environments?

A. Do they cost the same?
B. Do they have similar facility protections in place?
C. What level of end-user support do they each offer?
D. Can the backup provider meet the same SLA requirements of the primary?

**Correct Answer:** D

**Explanation:** The spare must do the job as well as the first. A tiny spare tire that can't hold the car isn't enough. A recovery contract should identify who can declare failover, which services must work, and when responsibility transfers. An exercise can reveal assumptions missing from the agreement.

---

## Q69
**Question:** In a managed cloud services arrangement, who invokes a BCDR action?

A. The cloud provider
B. The cloud customer
C. Depends on the contract
D. Any user

**Correct Answer:** C

**Explanation:** The contract says who shouts "emergency!" It may be you or the provider. A recovery contract should identify who can declare failover, which services must work, and when responsibility transfers. An exercise can reveal assumptions missing from the agreement.

---

## Q70
**Question:** What do you need to do in order to fully ensure that a BCDR action will function during a contingency?

A. Audit all performance functions
B. Audit all security functions
C. Perform a full-scale test
D. Mandate this capability in the contract

**Correct Answer:** C

**Explanation:** The only way to be sure is really to try it, like a real fire drill. A recovery contract should identify who can declare failover, which services must work, and when responsibility transfers. An exercise can reveal assumptions missing from the agreement.

---

## Q71
**Question:** Which of the following is probably the most important activity, of those listed?

A. Regularly update the BCDR plan/process.
B. Have contact information for all personnel in the organization.
C. Have contact information for essential BCDR personnel.
D. Have contact information for local law enforcement.

**Correct Answer:** A

**Explanation:** Keeping the recovery plan current covers changes to personnel, contacts, dependencies, and recovery procedures. A usable recovery procedure names decision makers, prerequisites, and verification steps. Exercise it with someone other than the author to find instructions that depend on unwritten knowledge.

---

## Q72
**Question:** The BCDR plan/policy should include all of the following except ________.

A. Tasking for the office responsible for maintaining/enforcing the plan
B. Contact information for essential entities, including BCDR personnel and emergency services agencies
C. Copies of the laws/regulations/standards governing specific elements of the plan
D. Checklists for BCDR personnel to follow

**Correct Answer:** C

**Explanation:** You can simply name the laws; copying whole law books would make the plan too heavy to use. A usable recovery procedure names decision makers, prerequisites, and verification steps. Exercise it with someone other than the author to find instructions that depend on unwritten knowledge.

---

## Q73
**Question:** The BCDR plan/process should be written and documented in such a way that it can be used by ________.

A. Users
B. Essential BCDR team members
C. Regulators
D. Someone with the requisite skills

**Correct Answer:** D

**Explanation:** In an emergency the usual people may be missing. Anyone with the right skills should be able to follow it. A usable recovery procedure names decision makers, prerequisites, and verification steps. Exercise it with someone other than the author to find instructions that depend on unwritten knowledge.

---

## Q74
**Question:** Which of the following probably poses the most significant risk to the organization?

A. Not having essential BCDR personnel available during a contingency
B. Not including all BCDR elements in the cloud contract
C. Returning to normal operations too soon
D. Telecommunications outages

**Correct Answer:** C

**Explanation:** Going home before the fire is really out can hurt you again.

**⚠️ Less certain:** A judgment call; the index links this page to return-to-normal risks.

---

## Q75
**Question:** Which of the following probably poses the most significant risk to the organization?

A. Lack of data confidentiality during a contingency
B. Lack of regulatory compliance during a contingency
C. Returning to normal operations too late
D. Lack of encrypted communications during a contingency

**Correct Answer:** C

**Explanation:** Staying too long in the emergency place costs much money and may harm the business.

**⚠️ Less certain:** A judgment call, paired with the previous question.

---

## Q76
**Question:** Why does the physical location of your data backup and/or BCDR failover environment matter?

A. It may affect regulatory compliance
B. Lack of physical security
C. Environmental factors such as humidity
D. It doesn’t matter. Data can be saved anywhere without consequence

**Correct Answer:** A

**Explanation:** Different places have different laws. Storing data in the wrong country may break rules. A recovery point objective limits tolerable data loss in time. A recovery time objective limits tolerable restoration time. Test both with an actual restore.

---

## Q77
**Question:** According to the European Union Agency for Network and Information Security (ENISA), a cloud risk assessment should provide a means for customers to accomplish all these assurance tasks except ________.

A. Assess risks associated with cloud migration
B. Compare offerings from different cloud providers
C. Reduce the risk of regulatory noncompliance
D. Reduce the assurance burden on cloud providers

**Correct Answer:** C

**Explanation:** ENISA's list is about checking risk, comparing providers, getting assurance and easing the providers' burden. Compliance risk isn't in it. An audit conclusion is limited by its scope and the evidence the auditor could examine. Check exclusions and customer responsibilities before relying on a provider report.

---

## Q78
**Question:** The European Union Agency for Network and Information Security’s (ENISA’s) definition of cloud computing differs slightly from the definition offered by (ISC)2 (and, for instance, NIST). What is one of the characteristics listed by ENISA but not included in the (ISC)2 definition?

A. Metered service
B. Shared resources
C. Scalability
D. Programmatic management

**Correct Answer:** D

**Explanation:** ENISA adds that you can control the cloud by programs, called programmatic management. The customer's risk assessment needs to consider provider dependencies, contract terms, and retained obligations. Record what the customer can verify and who must supply the remaining evidence.

---

## Q79
**Question:** Risk should always be considered from a business perspective. Risk is often balanced by corresponding ________.

A. Profit
B. Performance
C. Cost
D. Opportunity

**Correct Answer:** D

**Explanation:** Climbing a tree is risky, but the apples are up there. Risk is balanced by opportunity. The customer's risk assessment needs to consider provider dependencies, contract terms, and retained obligations. Record what the customer can verify and who must supply the remaining evidence.

---

## Q80
**Question:** When considering the option to migrate from an on-premises environment to a hosted cloud service, an organization should weigh the risks of allowing external entities to access the cloud data for collaborative purposes against ________.

A. Not securing the data in the legacy environment
B. Disclosing the data publicly
C. Inviting external personnel into the legacy workspace in order to enhance collaboration
D. Sending the data outside the legacy environment for collaborative purposes

**Correct Answer:** D

**Explanation:** People already send data outside to work together. Compare the cloud's risk with that risk. The customer's risk assessment needs to consider provider dependencies, contract terms, and retained obligations. Record what the customer can verify and who must supply the remaining evidence.

---

## Q81
**Question:** There are many ways to handle risk. However, the usual methods for addressing risk are not all possible in the cloud because ________.

A. Cloud data risks cannot be mitigated
B. Migrating into a cloud environment necessarily means you are accepting all risks
C. Some risks cannot be transferred to a cloud provider
D. Cloud providers cannot avoid risk

**Correct Answer:** C

**Explanation:** Some responsibilities, like legal blame, can't be handed to somebody else. The customer's risk assessment needs to consider provider dependencies, contract terms, and retained obligations. Record what the customer can verify and who must supply the remaining evidence.

---

## Q82
**Question:** In which cloud service model does the customer lose the most control over governance?

A. Infrastructure as a service (IaaS)
B. Platform as a service (PaaS)
C. Software as a service (SaaS)
D. Private cloud

**Correct Answer:** C

**Explanation:** In SaaS the provider does almost everything, so you decide the least, like eating at a restaurant. With SaaS the provider operates the application. The customer still manages responsibilities such as user access, tenant settings, and appropriate use of its data.

---

## Q83
**Question:** Which of the following poses a new risk in the cloud, not affecting the legacy, on-premises environment?

A. Internal threats
B. Multitenancy
C. Natural disasters
D. Distributed denial of service (DDoS) attacks

**Correct Answer:** B

**Explanation:** Sharing a machine with strangers is something you didn't have at home. Multiple tenants use shared infrastructure, so isolation must prevent one tenant's actions or data from crossing into another's resources.

---

## Q84
**Question:** In addition to the security offered by the cloud provider, a cloud customer must consider the security offered by ________.

A. The respective regulator
B. The end user(s)
C. Any vendor the cloud customer previously used in the on-premises environment
D. Any third parties the provider depends on

**Correct Answer:** D

**Explanation:** Your provider has helpers too. If a helper is careless, you can be hurt. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q85
**Question:** Which of the following poses a new risk in the cloud, not affecting the legacy, on-premises environment?

A. User carelessness
B. Inadvertent breach
C. Device failure
D. Resource exhaustion

**Correct Answer:** D

**Explanation:** Many customers share one pot of soup. If the others eat too much, there may be none left. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q86
**Question:** Where is isolation failure probably least likely to pose a significant risk?

A. Public cloud
B. Private cloud
C. PaaS environment
D. SaaS environment

**Correct Answer:** B

**Explanation:** In a private cloud there are no strangers, so a broken wall between rooms matters less. A private cloud is provisioned for exclusive use by one organization. Ownership and physical location are separate questions; a third party can host it.

---

## Q87
**Question:** Which of the following poses a new risk in the cloud, not affecting the legacy, on-premises environment?

A. Fire
B. Legal seizure of another firm’s assets
C. Mandatory privacy data breach notifications
D. Flooding

**Correct Answer:** B

**Explanation:** Police may take a shared machine because of a neighbor's crime, and your things go with it. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q88
**Question:** Which of these does the cloud customer need to ensure protection of intellectual property created in the cloud?

A. Digital rights management (DRM) solutions
B. Identity and access management (IAM) solutions
C. Strong contractual clauses
D. Crypto-shredding

**Correct Answer:** C

**Explanation:** Write clearly in the contract that what you make belongs to you. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q89
**Question:** What could be the result of failure of the cloud provider to secure the hypervisor in such a way that one user on a virtual machine can see the resource calls of another user’s virtual machine?

A. Unauthorized data disclosure
B. Inference attacks
C. Social engineering
D. Physical intrusion

**Correct Answer:** A

**Explanation:** If one guest can see what another is doing, secrets leak out. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q90
**Question:** Key generation in a cloud environment might have less entropy than the legacy environment for all the following reasons except ________.

A. Lack of direct input devices
B. No social factors
C. Uniform build
D. Virtualization

**Correct Answer:** B

**Explanation:** Computers make random keys from jitters, like mouse moves. "Social factors" have nothing to do with it. The customer's risk assessment needs to consider provider dependencies, contract terms, and retained obligations. Record what the customer can verify and who must supply the remaining evidence.

---

## Q91
**Question:** Lack of industry-wide standards for cloud computing creates a potential for ________.

A. Privacy data breach
B. Privacy data disclosure
C. vendor lock-in
D. vendor lockout

**Correct Answer:** C

**Explanation:** Without common standards, each provider does it their own way, and you get stuck with one. Proprietary interfaces or costly dependencies can make switching suppliers impractical. Test the exit path with real formats, dependencies, and transfer times.

---

## Q92
**Question:** What can hamper the ability of a cloud customer to protect their own assets in a managed services arrangement?

A. Prohibitions on port scanning and penetration testing
B. Geographical dispersion
C. Rules against training users
D. Laws that prevent them from doing so

**Correct Answer:** A

**Explanation:** If you're not allowed to test the locks, you can't find the weak ones. Separate what the provider technically supports from what the contract permits. A customer may retain responsibility for an outcome while depending on the provider for evidence or authorization.

---

## Q93
**Question:** Cloud administration almost necessarily violates the principles of the ________ security model.

A. Brewer-Nash (Chinese Wall)
B. Graham-Denning
C. Bell-LaPadula
D. Biba

**Correct Answer:** A

**Explanation:** Brewer-Nash says don't work for rivals at the same time. Cloud admins look after many rivals together. Separate what the provider technically supports from what the contract permits. A customer may retain responsibility for an outcome while depending on the provider for evidence or authorization.

---

## Q94
**Question:** The physical layout of a cloud data center campus should include redundancies of all the following except ________.

A. Physical perimeter security controls (fences, lights, walls, etc.)
B. The administration/support staff building
C. Electrical utility lines
D. Communications connectivity lines

**Correct Answer:** B

**Explanation:** The staff office isn't needed to keep computers running. Power, lines and walls are. A second power or carrier connection improves resilience only if its route avoids the first connection's failure points. Each additional personnel entrance, in contrast, adds an access point to secure.

---

## Q95
**Question:** Best practice for planning the physical resiliency for a cloud data center facility includes ________.

A. Having one point of egress for personnel
B. Ensuring that any cabling/connectivity enters the facility from different sides of the building/property
C. Ensuring that all parking areas are near generators so that personnel in high-traffic areas are always illuminated by emergency lighting, even when utility power is not available
D. Ensuring that the foundation of the facility is rated to withstand earthquake tremors

**Correct Answer:** B

**Explanation:** If cables come in from different sides, one digging machine can't cut them all. A second power or carrier connection improves resilience only if its route avoids the first connection's failure points. Each additional personnel entrance, in contrast, adds an access point to secure.

---

## Q96
**Question:** The physical layout of a cloud data center campus should include redundancies of all the following except ________.

A. Generators
B. HVAC units
C. Generator fuel storage
D. Points of personnel ingress

**Correct Answer:** D

**Explanation:** More doors for people to enter means more guarding. Spare power and cooling are good; spare entrances aren't. A second power or carrier connection improves resilience only if its route avoids the first connection's failure points. Each additional personnel entrance, in contrast, adds an access point to secure.

---

## Q97
**Question:** There are two reasons to conduct a test of the organization’s recovery from backup in an environment other than the primary production environment. Which of the following is one of them?

A. It costs more to conduct a test at the same location as the primary workplace
B. You don’t want to waste travel budget on what is only a test
C. The risk of negative impact to both production and backup is too high
D. There won’t be enough room for everyone to sit in the primary facility

**Correct Answer:** C

**Explanation:** Testing on the real thing might break both the real thing and the copy. A recovery point objective limits tolerable data loss in time. A recovery time objective limits tolerable restoration time. Test both with an actual restore.

---

## Q98
**Question:** There are two reasons to conduct a test of the organization’s recovery from backup in an environment other than the primary production environment. Which of the following is one of them?

A. It is good to invest in more than one community.
B. You want to approximate contingency conditions, which includes not operating in the primary location.
C. It is good for your personnel to see other places occasionally.
D. Your regulators won’t follow you offsite, so you’ll be unobserved during your test.

**Correct Answer:** B

**Explanation:** In a real emergency you won't be in your usual place, so practice somewhere else. A recovery point objective limits tolerable data loss in time. A recovery time objective limits tolerable restoration time. Test both with an actual restore.

---

## Q99
**Question:** In an IaaS arrangement, who accepts responsibility for securing cloud-based applications?

A. The cloud provider
B. The cloud customer
C. The regulator
D. The end user/client

**Correct Answer:** B

**Explanation:** With IaaS you bring your own apps, so you guard them. Provision access to an identified owner for an approved purpose. Reviews and revocation keep that decision aligned with current roles and devices.

---

## Q100
**Question:** Industry best practices dictate that cloud customers do not ________.

A. Create their own identity and access management (IAM) solutions
B. Create contract language that favors them over the provider
C. Retrain personnel for cloud operations
D. Encrypt data before it reaches the cloud

**Correct Answer:** A

**Explanation:** Building your own identity system is hard and risky. Use tested ones. Provision access to an identified owner for an approved purpose. Reviews and revocation keep that decision aligned with current roles and devices.

---

## Q101
**Question:** It is possible for the cloud customer to transfer ________ risk to the provider, but the cloud customer always retains ultimate legal risk.

A. Market
B. Perception
C. Data
D. Financial

**Correct Answer:** D

**Explanation:** Money loss can be passed on with insurance or contracts, but legal blame stays with you. Provision access to an identified owner for an approved purpose. Reviews and revocation keep that decision aligned with current roles and devices.

---

## Q102
**Question:** A process for ________ can aid in protecting against data disclosure due to lost devices.

A. User punishment
B. Credential revocation
C. Law enforcement notification
D. Device tracking

**Correct Answer:** B

**Explanation:** If you lose your badge, the school cancels it so the finder can't use it. Provision access to an identified owner for an approved purpose. Reviews and revocation keep that decision aligned with current roles and devices.

---

## Q103
**Question:** All of the following can be used in the process of anomaly detection except ________.

A. The ratio of failed to successful logins
B. Transactions completed successfully
C. Event time of day
D. Multiple concurrent logins

**Correct Answer:** B

**Explanation:** Successful, ordinary actions aren't strange. Many failed logins, odd hours or two logins at once are. Provision access to an identified owner for an approved purpose. Reviews and revocation keep that decision aligned with current roles and devices.

---

## Q104
**Question:** Critical components should be protected with ________.

A. Strong passwords
B. Chain-link fences
C. Homomorphic encryption
D. Multifactor authentication

**Correct Answer:** D

**Explanation:** Important things need two kinds of proof, like a key and a fingerprint. Effective MFA combines independent factor types, such as possession of a device and knowledge of a PIN. Two passwords are still one type of factor.

---

## Q105
**Question:** It’s important to maintain a current asset inventory list, including surveying your environment on a regular basis, in order to ________.

A. Prevent unknown, unpatched assets from being used as back doors to the environment
B. Ensure that any lost devices are automatically entered into the acquisition system for repurchasing and replacement
C. Maintain user morale by having their devices properly catalogued and annotated
D. Ensure that billing for all devices is handled by the appropriate departments

**Correct Answer:** A

**Explanation:** If you don't know a window exists, you can't lock it. A list helps you find all of them. Provision access to an identified owner for an approved purpose. Reviews and revocation keep that decision aligned with current roles and devices.

---

## Q106
**Question:** Which of the following can enhance data portability?

A. Interoperable export formats
B. Egress monitoring solutions
C. Strong physical protections
D. Agile business intelligence

**Correct Answer:** A

**Explanation:** If your data leaves in a common format, others can read it, like a toy with a standard plug. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q107
**Question:** Which of the following can enhance application portability?

A. Using the same cloud provider for the production environment and archiving
B. Conducting service trials in an alternate cloud provider environment
C. Providing cloud-usage training for all users
D. Tuning web application firewalls (WAFs) to detect anomalous activity in inbound communications

**Correct Answer:** B

**Explanation:** Try your app at another provider first. Then you know that it can move. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q108
**Question:** What should the cloud customer do to ensure that disaster recovery activities don’t exceed the maximum allowable downtime (MAD)?

A. Make sure any alternate provider can support the application needs of the organization.
B. Ensure that contact information for all first responder agencies are correct and up-to-date at all times.
C. Select an appropriate recovery time objective (RTO).
D. Regularly review all regulatory directives for disaster response.

**Correct Answer:** C

**Explanation:** RTO is the goal for being back up. Set it shorter than the longest time you can survive being down. A recovery point objective limits tolerable data loss in time. A recovery time objective limits tolerable restoration time. Test both with an actual restore.

---

## Q109
**Question:** Which of the following would probably best aid an organization in deciding whether to migrate from a legacy environment to a particular cloud provider?

A. Rate sheets comparing a cloud provider to other cloud providers
B. Cloud provider offers to provide engineering assistance during the migration
C. The cost/benefit measure of closing the organization’s relocation site (hot site/warm site) and using the cloud for disaster recovery instead
D. SLA satisfaction surveys from other (current and past) cloud customers

**Correct Answer:** D

**Explanation:** Ask people who already use it. They know whether promises were kept. The customer's risk assessment needs to consider provider dependencies, contract terms, and retained obligations. Record what the customer can verify and who must supply the remaining evidence.

---

## Q110
**Question:** A cloud provider will probably require all of the following except ________ before a customer conducts a penetration test.

A. Notice
B. Description of scope of the test
C. Location of the launch point
D. Knowledge of time frame/duration

**Correct Answer:** C

**Explanation:** They want to know when, what and for how long. Where you sit is less important.

**⚠️ Less certain:** Some providers do ask for source addresses; this is the best fit.

---

## Q111
**Question:** Cloud providers will probably not allow ________ as part of a customer’s penetration test.

A. Network mapping
B. Vulnerability scanning
C. Reconnaissance
D. Social engineering

**Correct Answer:** D

**Explanation:** Tricking the provider's workers could cause real harm, and those people aren't yours to test. The customer's risk assessment needs to consider provider dependencies, contract terms, and retained obligations. Record what the customer can verify and who must supply the remaining evidence.

---

## Q112
**Question:** A cloud customer performing a penetration test without the provider’s permission is risking ________.

A. Malware contamination
B. Excessive fees for SLA violations
C. Loss of market share
D. Prosecution

**Correct Answer:** D

**Explanation:** Testing locks without permission looks just like burglary. You could be taken to court. The customer's risk assessment needs to consider provider dependencies, contract terms, and retained obligations. Record what the customer can verify and who must supply the remaining evidence.

---

## Q113
**Question:** When a customer performs a penetration test in the cloud, why isn’t the test an optimum simulation of attack conditions?

A. Attackers don’t use remote access for cloud activity
B. Advanced notice removes the element of surprise
C. When cloud customers use malware, it’s not the same as when attackers use malware
D. Regulator involvement changes the attack surface

**Correct Answer:** B

**Explanation:** If you tell everyone about the surprise party, it isn't a surprise. Real attackers don't warn. The customer's risk assessment needs to consider provider dependencies, contract terms, and retained obligations. Record what the customer can verify and who must supply the remaining evidence.

---

## Q114
**Question:** Managed cloud services exist because the service is less expensive for each customer than creating the same services for themselves in a legacy environment. What is the technology that creates most of the cost saving in the cloud environment?

A. Emulation
B. Secure remote access
C. Crypto-shredding
D. Virtualization

**Correct Answer:** D

**Explanation:** Virtualization lets many share one machine, so each pays less. A hypervisor lets several isolated guests share a physical host. This raises utilization but makes host capacity and management privileges important shared dependencies.

---

## Q115
**Question:** Managed cloud services exist because the service is less expensive for each customer than creating the same services for themselves in a legacy environment. From the customer perspective, most of the cost differential created between the legacy environment and the cloud through virtualization is achieved by removing ________.

A. External risks
B. Internal risks
C. Regulatory compliance
D. Sunk capital investment

**Correct Answer:** D

**Explanation:** You needn't spend a lot buying machines at the beginning. That spent money is called sunk capital. Pooling changes how costs are allocated across users. Compare recurring service and licensing costs with the hardware and staffing costs that the organization actually avoids.

---

## Q116
**Question:** Managed cloud services exist because the service is less expensive for each customer than creating the same services for themselves in a legacy environment. Using a managed service allows the customer to realize significant cost savings through the reduction of ________.

A. Risk
B. Security controls
C. Personnel
D. Data

**Correct Answer:** C

**Explanation:** The provider's workers do the chores, so you need fewer people. Pooling changes how costs are allocated across users. Compare recurring service and licensing costs with the hardware and staffing costs that the organization actually avoids.

---

## Q117
**Question:** Which of the following is a risk posed by the use of virtualization?

A. Internal threats interrupting service through physical accidents (spilling drinks, tripping over cables, etc.)
B. The ease of transporting stolen virtual machine images
C. Increased susceptibility of virtual systems to malware
D. Electromagnetic pulse

**Correct Answer:** B

**Explanation:** A whole computer is now a file, and files are easily copied onto a little stick. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q118
**Question:** The tasks performed by the hypervisor in the virtual environment can most be likened to the tasks of the ________ in the legacy environment.

A. Central processing unit (CPU)
B. Security team
C. OS
D. PGP

**Correct Answer:** C

**Explanation:** The operating system shares out a computer's power among programs. The hypervisor does that for virtual machines. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q119
**Question:** Mass storage in the cloud will most likely currently involve ________.

A. Spinning platters
B. Tape drives
C. Magnetic disks
D. Solid-state drives (SSDs)

**Correct Answer:** D

**Explanation:** Modern clouds mostly use SSDs because they're quick and have no moving parts. An SSD describes how bits are physically stored. Object storage describes how software addresses data and associates metadata with it. The two can exist in the same system.

---

## Q120
**Question:** What is the type of cloud storage arrangement that involves the use of associating metadata with the saved data?

A. Volume
B. Block
C. Object
D. Redundant

**Correct Answer:** C

**Explanation:** Object storage keeps the item plus a note describing it, called metadata. An object store retrieves a payload and its metadata using an object identifier or key. Directory-like prefixes in an interface do not necessarily provide native file-system semantics.

---

## Q121
**Question:** According to the NIST Cloud Computing Reference Architecture, which of the following is most likely a cloud carrier?

A. Microsoft Azure
B. Spotify
C. AT&T
D. OpenVAS

**Correct Answer:** C

**Explanation:** A carrier is the phone or Internet company. The telecom company fits; the others are a cloud, a music service and a scanner. Compare the service interface with the physical medium. An object store describes how data is addressed, while an SSD describes hardware that may underlie several storage services.

---

## Q122
**Question:** Resolving resource contentions in the cloud will most likely be the job of the ________.

A. Router
B. Emulator
C. Regulator
D. Hypervisor

**Correct Answer:** D

**Explanation:** When two virtual machines want the same thing, the hypervisor decides. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q123
**Question:** Security controls installed on a guest virtual machine operating system (VM OS) will not function when ________.

A. The user is accessing the VM remotely
B. The OS is not scanned for vulnerabilities
C. The OS is not subject to version control
D. The VM is not active while in storage

**Correct Answer:** D

**Explanation:** A sleeping guard can't guard. When the machine is turned off, its protections are asleep too. A hypervisor mediates access to host resources. Guest-level controls protect an individual VM, while the host and its management interfaces affect multiple guests.

---

## Q124
**Question:** Typically, SSDs are ________.

A. More expensive than spinning platters
B. Larger than tape backup
C. Heavier than tape libraries
D. More subject to malware than legacy drives

**Correct Answer:** A

**Explanation:** SSDs usually cost more than spinning disks for the same space. Flash storage uses electronic cells rather than magnetized platters. That difference affects access latency and means degaussing is unsuitable for sanitizing an SSD.

---

## Q125
**Question:** Typically, SSDs are ________.

A. Harder to install than magnetic memory
B. Faster than magnetic drives
C. Harder to administer than tape libraries
D. More likely to fail than spinning platters

**Correct Answer:** B

**Explanation:** SSDs have nothing to spin, so they find data faster. Flash storage uses electronic cells rather than magnetized platters. That difference affects access latency and means degaussing is unsuitable for sanitizing an SSD.

---

## Q126
**Question:** Typically, SSDs are ________.

A. Impossible to destroy physically
B. Not vulnerable to degaussing
C. Subject to a longer warranty
D. Protected by international trade laws

**Correct Answer:** B

**Explanation:** Degaussing uses magnets, but SSDs don't store data with magnetism, so it doesn't work. Flash storage uses electronic cells rather than magnetized platters. That difference affects access latency and means degaussing is unsuitable for sanitizing an SSD.

---

## Q127
**Question:** Of the following control techniques/solutions, which can be combined to enhance the protections offered by each?

A. Fences/firewalls
B. Asset inventories/personnel training
C. Data dispersion/encryption
D. Intrusion prevention solutions/intrusion detection solutions

**Correct Answer:** C

**Explanation:** First scramble the letter, then tear it into pieces and hide them. The two together are much stronger. Complementary controls cover different failure modes. For example, encryption protects readable content, while distributing fragments changes what can be recovered from one storage location.

---

## Q128
**Question:** Of the following control techniques/solutions, which can be combined to enhance the protections offered by each?

A. Razor tape/background checks
B. Least privilege/generators
C. DLP/DRM
D. Personnel badging/secure baselines

**Correct Answer:** C

**Explanation:** DRM locks the file and DLP guards the exit, so they help each other. Complementary controls cover different failure modes. For example, encryption protects readable content, while distributing fragments changes what can be recovered from one storage location.

---

## Q129
**Question:** Risk assessment is the responsibility of ________.

A. Companies offering managed cloud services
B. Regulatory bodies
C. Every organization
D. Legislative entities

**Correct Answer:** C

**Explanation:** Every group has to look after its own dangers. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q130
**Question:** Which entity can best aid the organization in avoiding vendor lock-in?

A. Senior management
B. The IT security office
C. General counsel
D. The cloud security representative

**Correct Answer:** C

**Explanation:** The company's lawyer reads and writes the contract so you can leave when you wish. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q131
**Question:** Perhaps the best method for avoiding vendor lock-out is also a means for enhancing BCDR capabilities. This is ________.

A. Having a warm site within 250 miles of the primary production environment
B. Using one cloud provider for primary production and another for backup purposes
C. Building a data center above the flood plain
D. Cross-training all personnel

**Correct Answer:** B

**Explanation:** Having a second provider means you have a backup and can't be shut out. Test whether data, credentials, and workloads remain usable outside the original service. Contract language can assign responsibilities, but a restore or migration exercise demonstrates capability.

---

## Q132
**Question:** ________ can often be the result of inadvertent activity.

A. DDoS
B. Phishing
C. Sprawl
D. Disasters

**Correct Answer:** C

**Explanation:** People don't mean to make a mess. They just keep making machines and forget them. A baseline states the approved configuration. Inventory and change records show which running instances match it and identify untracked or outdated images.

---

## Q133
**Question:** Of the following, which is probably the most significant risk in a managed cloud environment?

A. DDoS
B. Management plane breach
C. Guest escape
D. Physical attack on the utility service lines

**Correct Answer:** B

**Explanation:** The management plane is the control room. Whoever takes it controls everything. A baseline states the approved configuration. Inventory and change records show which running instances match it and identify untracked or outdated images.

---

## Q134
**Question:** What is the optimal number of entrances to the cloud data center campus?

A. One
B. Two
C. Three
D. Four

**Correct Answer:** A

**Explanation:** One entrance is easiest to watch, like a school with one front gate.

**⚠️ Less certain:** Some designs use two; the book favors limiting ways in.

---

## Q135
**Question:** The cloud data center campus physical access point should include all of the following except ________.

A. Reception area
B. Video surveillance
C. Badging procedure
D. Mantrap structures

**Correct Answer:** D

**Explanation:** Mantraps guard the inner, most secret rooms, not the outer gate.

**⚠️ Less certain:** My best judgment; the index ties mantraps to this page.

---

## Q136
**Question:** Where should multiple egress points be included?

A. At the power distribution substation
B. Within the data center
C. In every building on the campus
D. In the security operations center

**Correct Answer:** C

**Explanation:** Every building needs several ways out so people can escape in a fire. Redundant utilities should avoid common failure points. Personnel entrances also need access control, while emergency exits must support safe evacuation.

---

## Q137
**Question:** Which of the following is a risk in the cloud environment that is not existing or as prevalent in the legacy environment?

A. DDoS
B. Isolation failure
C. External attack
D. Internal attack

**Correct Answer:** B

**Explanation:** Isolation failure means the wall between neighbors breaks. At home you had no neighbors. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q138
**Question:** All security controls necessarily ________.

A. Are expensive
B. Degrade performance
C. Require senior management approval
D. Will work in the cloud environment as well as they worked in the legacy environment

**Correct Answer:** B

**Explanation:** Every lock takes a moment to open. All security slows things at least a bit. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q139
**Question:** Which of the following is a risk in the cloud environment that is not existing or is as prevalent in the legacy environment?

A. Legal liability in multiple jurisdictions
B. Loss of productivity due to DDoS
C. Ability of users to gain access to their physical workplace
D. Fire

**Correct Answer:** A

**Explanation:** Cloud data can be in several countries at once, so several sets of laws can apply. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q140
**Question:** Which of the following is a risk in the cloud environment that is not existing or as prevalent in the legacy environment?

A. Loss of availability due to DDoS
B. Loss of value due to DDoS
C. Loss of confidentiality due to DDoS
D. Loss of liability due to DDoS

**Correct Answer:** A

**Explanation:** In the cloud you depend on the Internet line. If an attack blocks it, you can't reach anything. Identify which boundary a control protects. Isolation limits cross-tenant access, encryption protects data, and capacity or failover measures support availability.

---

## Q141
**Question:** DDoS attacks do not affect ________ for cloud customers.

A. Productivity
B. Availability
C. Connectivity
D. Integrity

**Correct Answer:** D

**Explanation:** A traffic jam doesn't change what's in your bag. DDoS blocks access, but it doesn't alter data. Integrity means data or system state remains accurate and protected against unauthorized changes. A comparison against a trusted hash can help reveal an alteration.

---

## Q142
**Question:** Sprawl in the cloud can lead to significant additional costs to the organization because of ________.

A. Larger necessary physical footprint
B. Much larger utility consumption
C. Software licensing
D. Requisite additional training

**Correct Answer:** C

**Explanation:** Each extra machine may need its own paid software, so forgotten machines cost money. Pooling changes how costs are allocated across users. Compare recurring service and licensing costs with the hardware and staffing costs that the organization actually avoids.

---

## Q143
**Question:** It is best to use variables in ________.

A. Baseline configurations
B. Security control implementations
C. Contract language
D. BCDR tests

**Correct Answer:** D

**Explanation:** Change the practice scenarios so people learn to handle surprises. The other things should be steady.

**⚠️ Less certain:** Contracts and baselines need certainty, so D fits best.

---
