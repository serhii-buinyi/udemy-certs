# Chapter 7: Practice Exam 1 — Questions, Answers, Explanations

Source: "CCSP Official (ISC)2 Practice Tests" (2018) — questions only. For personal study.
The book's answer key was not available: answers and explanations here are independently written.
Where you see "⚠️ Less certain", read the reason before relying on it.

---

## Q1
**Question:** You work for a government research facility. Your organization often shares data with other government research organizations. You would like to create a single sign-on experience across the organizations, where users at each organization can sign in with the user ID/authentication issued by that organization, then access research data in all the other organizations. Instead of replicating the data stores of each organization at every other organization (which is one way of accomplishing this goal), you instead want every user to have access to each organization’s specific storage resources. What is the term for this kind of arrangement?

A. Public-key infrastructure (PKI)
B. Portability
C. Federation
D. Repudiation

**Correct Answer:** C

**Explanation:** Federation is friends trusting each other's badges, so your own badge opens their doors too. Collaboration across organizations requires both an agreed trust relationship and rules for resource access. The identity provider authenticates the person, and the receiving service makes its authorization decision.

---

## Q2
**Question:** You work for a government research facility. Your organization often shares data with other government research organizations. You would like to create a single sign-on experience across the organizations, where users at each organization can sign in with the user ID/authentication issued by that organization, then access research data in all the other organizations. Instead of replicating the data stores of each organization at every other organization (which is one way of accomplishing this goal), you instead want every user to have access to each organization’s specific storage resources. You want to connect your organization to 13 other organizations. You consider using the cross-certification model but then decide against it. What is the most likely reason for declining that option?

A. It is impossible to trust more than two organizations.
B. If you work for the government, the maximum parties allowed to share data is five.
C. Trying to maintain currency in reviewing and approving the security governance and configurations of that many entities would create an overwhelming task.
D. Data shared among that many entities loses its inherent value.

**Correct Answer:** C

**Explanation:** Checking 13 friends all the time is too much work for everybody. Collaboration across organizations requires both an agreed trust relationship and rules for resource access. The identity provider authenticates the person, and the receiving service makes its authorization decision.

---

## Q3
**Question:** You work for a government research facility. Your organization often shares data with other government research organizations. You would like to create a single sign-on experience across the organizations, where users at each organization can sign in with the user ID/authentication issued by that organization, then access research data in all the other organizations. Instead of replicating the data stores of each organization at every other organization (which is one way of accomplishing this goal), you instead want every user to have access to each organization’s specific storage resources. In order to pass the user IDs and authenticating credentials of each user among the organizations, what protocol/language/motif will you most likely utilize?

A. Representational State Transfer (REST)
B. Security Assertion Markup Language (SAML)
C. Simple Object Access Protocol (SOAP)
D. Hypertext Markup Language (HTML)

**Correct Answer:** B

**Explanation:** SAML is the language used to carry "this person is okay" messages. Collaboration across organizations requires both an agreed trust relationship and rules for resource access. The identity provider authenticates the person, and the receiving service makes its authorization decision.

---

## Q4
**Question:** You work for a government research facility. Your organization often shares data with other government research organizations. You would like to create a single sign-on experience across the organizations, where users at each organization can sign in with the user ID/authentication issued by that organization, then access research data in all the other organizations. Instead of replicating the data stores of each organization at every other organization (which is one way of accomplishing this goal), you instead want every user to have access to each organization’s specific storage resources. If you don’t use cross-certification, what other model can you implement for this purpose?

A. Third-party identity broker
B. Cloud reseller
C. Intractable nuanced variance
D. Mandatory access control (MAC)

**Correct Answer:** A

**Explanation:** Let one trusted helper check everyone. That's a third-party identity broker. Collaboration across organizations requires both an agreed trust relationship and rules for resource access. The identity provider authenticates the person, and the receiving service makes its authorization decision.

---

## Q5
**Question:** You work for a government research facility. Your organization often shares data with other government research organizations. You would like to create a single sign-on experience across the organizations, where users at each organization can sign in with the user ID/authentication issued by that organization, then access research data in all the other organizations. Instead of replicating the data stores of each organization at every other organization (which is one way of accomplishing this goal), you instead want every user to have access to each organization’s specific storage resources. If you are in the United States, one of the standards you should adhere to is ________.

A. NIST 800-53
B. Payment Card Industry (PCI)
C. ISO 27014
D. European Union Agency for Network and Information Security (ENISA)

**Correct Answer:** A

**Explanation:** US government groups follow NIST 800-53's list of safety controls. NIST SP 800-53 provides a catalog of security and privacy controls. Organizations select and tailor applicable controls to their systems and risk context.

---

## Q6
**Question:** You work for a government research facility. Your organization often shares data with other government research organizations. You would like to create a single sign-on experience across the organizations, where users at each organization can sign in with the user ID/authentication issued by that organization, then access research data in all the other organizations. Instead of replicating the data stores of each organization at every other organization (which is one way of accomplishing this goal), you instead want every user to have access to each organization’s specific storage resources. If you are in Canada, one of the standards you will have to adhere to is ________.

A. FIPS 140-2
B. PIPEDA
C. HIPAA
D. EFTA

**Correct Answer:** B

**Explanation:** PIPEDA is Canadian federal private-sector privacy legislation. In this scenario the relevant activity is handling personal information in a commercial setting. The organization's location, activity, and applicable provincial legislation can affect the analysis.

---

## Q7
**Question:** You are the security policy lead for your organization, which is considering migrating from your on-premises, legacy environment into the cloud. You are reviewing the Cloud Security Alliance Cloud Controls Matrix (CSA CCM) as a tool for your organization. Which of the following benefits will the CSA CCM offer your organization?

A. Simplifying regulatory compliance
B. Collecting multiple data streams from your log files
C. Ensuring that the baseline configuration is applied to all systems
D. Enforcing contract terms between your organization and the cloud provider

**Correct Answer:** A

**Explanation:** The CCM shows how one lock satisfies many rules, so following rules gets easier. A framework can map control objectives to several obligations. For an actual assessment, verify the applicable jurisdiction, version, scope, and evidence required.

---

## Q8
**Question:** You are the security policy lead for your organization, which is considering migrating from your on-premises, legacy environment into the cloud. You are reviewing the Cloud Security Alliance Cloud Controls Matrix (CSA CCM) as a tool for your organization. Which of the following regulatory frameworks is not covered by the CCM?

A. ISACA’s Control Objectives for Information and Related Technologies (COBIT)
B. Canada’s PIPEDA privacy law
C. The ALL-TRUST framework from the environmental industry
D. The US Federal Risk and Authorization Management Program (FedRAMP)

**Correct Answer:** C

**Explanation:** ALL-TRUST is made up. The others are in the CCM. A framework can map control objectives to several obligations. For an actual assessment, verify the applicable jurisdiction, version, scope, and evidence required.

---

## Q9
**Question:** You are the security policy lead for your organization, which is considering migrating from your on-premises, legacy environment into the cloud. You are reviewing the Cloud Security Alliance Cloud Controls Matrix (CSA CCM) as a tool for your organization. Which tool, also available from the CSA, can be used in conjunction with the CCM to aid you in selecting/applying the proper controls to meet your organization’s regulatory needs?

A. The Consensus Assessments Initiative Questionnaire (CAIQ)
B. The Open Web Application Security Project (OWASP) Top Ten
C. The Critical Security Controls (CSC) list
D. NIST FIPS 140-2

**Correct Answer:** A

**Explanation:** The CAIQ is a question list that goes along with the CCM. A framework can map control objectives to several obligations. For an actual assessment, verify the applicable jurisdiction, version, scope, and evidence required.

---

## Q10
**Question:** You are the security policy lead for your organization, which is considering migrating from your on-premises, legacy environment into the cloud. You are reviewing the Cloud Security Alliance Cloud Controls Matrix (CSA CCM) as a tool for your organization. What is probably the best benefit offered by the CCM?

A. The low cost of the tool
B. Allowing your organization to leverage existing controls across multiple frameworks so as not to duplicate effort
C. Simplicity of control selection from the list of approved choices
D. Ease of implementation by choosing controls from the list of qualified vendors

**Correct Answer:** B

**Explanation:** One control can answer several rulebooks, so you don't do it twice. A framework can map control objectives to several obligations. For an actual assessment, verify the applicable jurisdiction, version, scope, and evidence required.

---

## Q11
**Question:** You are the IT security subject matter expert for a hobbyist collective that researches and archives old music. Your collective is set up in such a way that the members own various pieces of the network themselves, pool resources and data, and communicate and share files via the Internet. This is an example of what cloud model?

A. Hydrogenous
B. Private
C. Public
D. Community

**Correct Answer:** D

**Explanation:** People with the same interest share and own it together. That's a community cloud. A community cloud is reserved for organizations with shared concerns, such as mission or compliance needs. Membership and governance distinguish it from a broadly available public service.

---

## Q12
**Question:** You are the IT security subject matter expert for a hobbyist collective that researches and archives old music. Your collective wants to create a single sign-on experience for all members of the collective, where assurance and trust in the various members are created by having each member review all the others’ policies, governance, procedures, and controls before allowing them to participate. This is an example of what kind of arrangement?

A. SAML
B. Cross-certification federation
C. Third-party certification federation
D. JSON

**Correct Answer:** B

**Explanation:** Each member checks every other member: cross-certification. Collaboration across organizations requires both an agreed trust relationship and rules for resource access. The identity provider authenticates the person, and the receiving service makes its authorization decision.

---

## Q13
**Question:** You are the IT security subject matter expert for a hobbyist collective that researches and archives old music. Your collective exchanges music files in two forms: images of written sheet music, and electronic copies of recordings. Both of these are protected by what intellectual property legal construct?

A. Trademark
B. Copyright
C. Patent
D. Trade secret

**Correct Answer:** B

**Explanation:** Copyright protects music, written or recorded. Copyright can protect original expression, such as software code, text, or artwork. Ownership and licensing determine who may exercise the applicable rights.

---

## Q14
**Question:** You are the IT security subject matter expert for a hobbyist collective that researches and archives old music. If you create a federated identity management structure for all the participants in the collective using a third-party certification model, who would be the federated service provider(s) in that structure?

A. The third party
B. A cloud access security broker (CASB)
C. The various members of the collective
D. The cloud provider

**Correct Answer:** C

**Explanation:** The members offer the services, so they're the service providers. The third party only checks identity. Collaboration across organizations requires both an agreed trust relationship and rules for resource access. The identity provider authenticates the person, and the receiving service makes its authorization decision.

---

## Q15
**Question:** You are the IT security subject matter expert for a hobbyist collective that researches and archives old music. You receive a Digital Millennium Copyright Act (DMCA) takedown notice from someone who claims that your collective is hosting music that does not belong to you. You are fairly certain the complaint is not applicable, and that the material in question does not belong to anyone else. What should you do in order to comply with the law?

A. Take the material down, do an investigation, and then repost the material if the claim turns out to be unfounded.
B. Leave the material up, do an investigation, and post the results of the investigation alongside the material itself once the investigation is complete.
C. Ignore the complaint.
D. Leave the material up until such time as the complainant delivers an enforceable governmental request, such as a warrant or subpoena.

**Correct Answer:** A

**Explanation:** First take it down, then check, then put it back if it's yours. Collaboration across organizations requires both an agreed trust relationship and rules for resource access. The identity provider authenticates the person, and the receiving service makes its authorization decision.

---

## Q16
**Question:** You are the IT security subject matter expert for a hobbyist collective that researches and archives old music. You receive a Digital Millennium Copyright Act (DMCA) takedown notice from someone who claims that your collective is hosting music that does not belong to you. Upon investigation, you determine that the material in question is the sheet music for a concerto written in 1872. What should you do in order to comply with the law?

A. Contact the current owners of the copyright in order to get proper permissions to host and exchange the data.
B. Nothing. The material is so old it is in the public domain, and you have as much right as anyone else to use it in any way you see fit.
C. Apply for a new copyright based on the new usage of the material.
D. Offer to pay the complainant for the usage of the material.

**Correct Answer:** B

**Explanation:** Music from 1872 is so old that it belongs to everyone. But an old tune in a new recording could be protected. Copyright in a composition and copyright in a particular recording are separate interests. The age of the composition alone does not settle rights in a modern performance or recording.

---

## Q17
**Question:** Bob is designing a data center to support his organization, a financial services firm. What Uptime Institute Tier rating should Bob try to attain in order to meet his company’s needs without adding extraneous costs?

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** C

**Explanation:** Tier 3 is strong and not too expensive for money work.

**⚠️ Less certain:** Tier 4 is usually for life-critical uses; opinions vary for banks.

---

## Q18
**Question:** Bob is designing a data center to support his organization, a financial services firm. Bob’s data center will definitely have to be approved by regulators using a framework under which law?

A. Health Industry Portability and Accountability Act
B. Payment Card Industry
C. Gramm-Leach-Bliley
D. Sarbanes-Oxley Act

**Correct Answer:** C

**Explanation:** Gramm-Leach-Bliley is the law for banks and money companies. A framework can map control objectives to several obligations. For an actual assessment, verify the applicable jurisdiction, version, scope, and evidence required.

---

## Q19
**Question:** Bob is designing a data center to support his organization, a financial services firm. Which of the following actions would best enhance Bob’s efforts to create redundancy and resiliency in the data center?

A. Ensure that all entrances are secured with biometric-based locks.
B. Purchase UPSs from different vendors.
C. Include financial background checks in all personnel reviews for administrators.
D. Make sure all raised floors have at least 24 inches of clearance.

**Correct Answer:** B

**Explanation:** If all batteries come from one maker, one flaw breaks them all. Buy from different ones. Plan continuity around the interval between a utility failure and a reliable backup supply. Equipment, fuel, cooling, and trained operators must all be available during that interval.

---

## Q20
**Question:** Bob is designing a data center to support his organization, a financial services firm. How long should the UPS provide power to the systems in the data center?

A. Twelve hours
B. An hour
C. Ten minutes
D. Long enough to perform graceful shutdown of the data center systems

**Correct Answer:** D

**Explanation:** The battery only needs to last until you can turn everything off nicely (or the generator starts). Plan continuity around the interval between a utility failure and a reliable backup supply. Equipment, fuel, cooling, and trained operators must all be available during that interval.

---

## Q21
**Question:** You are the IT security manager for a video game software development company. For your company, minimizing security flaws in the delivered product is probably a ________.

A. Functional requirement
B. Nonfunctional requirement
C. Regulatory issue
D. Third-party function

**Correct Answer:** B

**Explanation:** The game's job is fun. Being safe is a quality, not what it does, so it's nonfunctional. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q22
**Question:** You are the IT security manager for a video game software development company. In order to test your products for security defects and performance issues, your firm decides to utilize a small team of game testers recruited from a public pool of interested gamers who apply for a chance to take part. This is an example of ________.

A. Static testing
B. Dynamic testing
C. Code review
D. Open-source review

**Correct Answer:** B

**Explanation:** The game is running while they play. That's dynamic testing. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q23
**Question:** You are the IT security manager for a video game software development company. In order to test your products for security defects and performance issues, your firm decides to utilize a small team of game testers recruited from a public pool of interested gamers who apply for a chance to take part. In order to optimize this situation, the test will need to involve ________.

A. Management oversight
B. A database administrator
C. A trained moderator
D. Members of the security team

**Correct Answer:** C

**Explanation:** A trained leader keeps the test on track, like a referee. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q24
**Question:** You are the IT security manager for a video game software development company. In order to test your products for security defects and performance issues, your firm decides to utilize a small team of game testers recruited from a public pool of interested gamers who apply for a chance to take part. Of the parties listed, who should most be excluded from the test?

A. Management
B. Security personnel
C. Billing department representatives
D. The game developers

**Correct Answer:** D

**Explanation:** The makers would help or defend their own game, so keep them out. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q25
**Question:** You are the IT security manager for a video game software development company. In order to test your products for security defects and performance issues, your firm decides to utilize a small team of game testers recruited from a public pool of interested gamers who apply for a chance to take part. It is absolutely crucial to include ________ as part of this process.

A. Managerial oversight
B. Signed nondisclosure agreements
C. Health benefits
D. The programming team

**Correct Answer:** B

**Explanation:** The testers must promise not to tell secrets about the new game. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q26
**Question:** You are the IT security manager for a video game software development company. Which of the following is most likely to be your primary concern on a daily basis?

A. Health and human safety
B. Security flaws in your products
C. Security flaws in your organization
D. Regulatory compliance

**Correct Answer:** A

**Explanation:** Participants' physical safety takes priority during live testing. Define how a test is stopped and who can intervene before collecting performance or security findings.

---

## Q27
**Question:** You are the IT security manager for a video game software development company. Which type of intellectual property protection will your company likely rely upon for legally enforcing your rights?

A. Trademark
B. Patent
C. Copyright
D. Trade secret

**Correct Answer:** C

**Explanation:** Games are protected like books and movies, by copyright. Copyright can protect original expression, such as software code, text, or artwork. Ownership and licensing determine who may exercise the applicable rights.

---

## Q28
**Question:** You are the IT security manager for a video game software development company. In order to test your products for security defects and performance issues, your firm decides to utilize a small team of game testers recruited from a public pool of interested gamers who apply for a chance to take part. Gamers are notorious for attempting to perform actions that were never anticipated or intended by the programmers. Results gathered from this activity are ________.

A. Useless
B. Harmful
C. Desirable
D. Illegal

**Correct Answer:** C

**Explanation:** Surprising actions find hidden mistakes, so they're good. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q29
**Question:** You are the IT security manager for a video game software development company. In order to test your products for security defects and performance issues, your firm decides to utilize a small team of game testers recruited from a public pool of interested gamers who apply for a chance to take part. Gamers are notorious for attempting to perform actions that were never anticipated or intended by the programmers. Trying to replicate this phenomenon in a testbed environment with internal testing mechanisms is called ________.

A. Source code review
B. Deep testing
C. Fuzz testing
D. White-box testing

**Correct Answer:** C

**Explanation:** Fuzz testing throws in silly, random things to see what breaks. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q30
**Question:** You are the IT security manager for a video game software development company. Your development team hired an external game development lab to work on part of the game engine. A few weeks before the initial release of your game, the company that owns the lab publishes a strikingly similar game, with many of the features and elements that appear in your work. Which of the following methods could be used to determine if your ownership rights were violated?

A. Physical surveillance of their property and personnel
B. Communications tapping of their offices
C. Code signing
D. Subverting insiders

**Correct Answer:** C

**Explanation:** Code signing is like writing your name in the code. Then you can prove it's yours. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q31
**Question:** You are the IT security manager for a video game software development company. Your development team hired an external game development lab to work on part of the game engine. A few weeks before the initial release of your game, the company that owns the lab publishes a strikingly similar game, with many of the features and elements that appear in your work. Which of the following legal methods are you likely able to exercise to defend your rights?

A. Criminal prosecution
B. Public hearings
C. Civil court
D. Arrest and detention

**Correct Answer:** C

**Explanation:** Companies fighting about ownership go to civil court. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q32
**Question:** You are the IT security manager for a video game software development company. In order to test the functionality of online multiplayer game content, your testing team wants to use a cloud service independent from the internal production environment. You suggest that a(n) ________ service model will best meet this requirement.

A. IaaS
B. PaaS
C. SaaS
D. TaaS

**Correct Answer:** B

**Explanation:** PaaS gives a ready place to build and test. A PaaS provider supplies the managed application runtime. The customer can deploy code and configure its application without patching the underlying host OS.

---

## Q33
**Question:** You are the IT security manager for a video game software development company. In order to test the functionality of online multiplayer game content, your testing team wants to use a cloud service independent from the internal production environment. You remind them that it is absolutely crucial that they perform ________ before including any sample player or billing data.

A. Vulnerability scans
B. Intrusion detection
C. Masking
D. Malware scans

**Correct Answer:** C

**Explanation:** Cover up real data before using it for play. Masking obscures sensitive values while preserving enough structure for a specific use. For testing, confirm that the replacement values still exercise realistic validation rules.

---

## Q34
**Question:** Which of the following is not an essential element defining cloud computing?

A. Broad network access
B. Metered service
C. Offsite storage
D. On-demand self-service

**Correct Answer:** C

**Explanation:** Keeping things somewhere else isn't what makes it a cloud. The others do. Distinguish the service layer from the deployment model. A team can choose provider-managed software, a managed runtime, or infrastructure independently of whether the environment is shared or dedicated.

---

## Q35
**Question:** Which of the following is not an essential element defining cloud computing?

A. Rapid elasticity
B. Pooled resources
C. On-demand self-service
D. Immediate customer support

**Correct Answer:** D

**Explanation:** Quick help is nice, but it isn't part of what a cloud is. Distinguish the service layer from the deployment model. A team can choose provider-managed software, a managed runtime, or infrastructure independently of whether the environment is shared or dedicated.

---

## Q36
**Question:** In what cloud computing service model is the customer responsible for installing and maintaining the operating system?

A. IaaS
B. PaaS
C. SaaS
D. QaaS

**Correct Answer:** A

**Explanation:** In IaaS you take care of the operating system. An IaaS provider operates the physical infrastructure and virtualization layer. The customer typically installs and patches the guest OS and manages applications and data.

---

## Q37
**Question:** Your company is considering migrating its production environment to the cloud. In reviewing the proposed contract, you notice that it includes a clause that requires an additional fee, equal to six monthly payments (equal to half the term of the contract) for ending the contract at any point prior to the scheduled date. This is best described as an example of ________.

A. Favorable contract terms
B. Strong negotiation
C. IaaS
D. Vendor lock-in

**Correct Answer:** D

**Explanation:** A big fee for leaving is like a locked gate. That's lock-in. Proprietary interfaces or costly dependencies can make switching suppliers impractical. Test the exit path with real formats, dependencies, and transfer times.

---

## Q38
**Question:** There are two general types of smoke detectors. Which type uses a small portion of radioactive material?

A. Photoelectric
B. Ionization
C. Electron pulse
D. Integral field

**Correct Answer:** B

**Explanation:** Ionization detectors use a tiny bit of radioactive material. An ionization detector senses a change in current through ionized air when smoke enters its chamber. A photoelectric detector senses the effect of particles on a light beam.

---

## Q39
**Question:** You are the privacy data officer for a large hospital and trauma center. You are called on to give your opinion of the hospital’s plans to migrate all IT functions to a cloud service. Which of the following Uptime Institute Tier level ratings would you insist be included for any data center offered by potential providers?

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** D

**Explanation:** A hospital must never stop, so it needs the best: Tier 4. Plan continuity around the interval between a utility failure and a reliable backup supply. Equipment, fuel, cooling, and trained operators must all be available during that interval.

---

## Q40
**Question:** What is the most important factor when considering the lowest temperature setting within a data center?

A. System performance
B. Health and human safety
C. Risk of fire
D. Regulatory issues

**Correct Answer:** B

**Explanation:** People who work there shouldn't freeze. Computers don't mind the cold as much. Plan continuity around the interval between a utility failure and a reliable backup supply. Equipment, fuel, cooling, and trained operators must all be available during that interval.

---

## Q41
**Question:** Storage controllers will typically be involved with each of the following storage protocols except ________.

A. iSCSI
B. RAID
C. Fibre Channel
D. Fibre Channel over Ethernet

**Correct Answer:** B

**Explanation:** RAID is a way of arranging disks, not a language for talking to storage. Identify what the protocol protects and at which layer. For example, authenticating a DNS response and encrypting an application session address different risks.

---

## Q42
**Question:** When using a storage protocol that involves a storage controller, it is very important that the controller be configured in accordance with ________.

A. Internal guidance
B. Industry standards
C. Vendor guidance
D. Regulatory dictates

**Correct Answer:** C

**Explanation:** Vendor guidance identifies supported settings and dependencies for the storage controller. Use it as the starting point for a documented configuration, then test changes before applying them to production storage.

---

## Q43
**Question:** What is the importance of adhering to vendor guidance in configuration settings?

A. Conforming with federal law
B. Demonstrating due diligence
C. Staying one step ahead of aggressors
D. Maintaining customer satisfaction

**Correct Answer:** B

**Explanation:** Following the maker's advice shows you were careful. Identify what the protocol protects and at which layer. For example, authenticating a DNS response and encrypting an application session address different risks.

---

## Q44
**Question:** Which of the following is a true statement about the virtualization management toolset?

A. It can be regarded as something public facing.
B. It must be on a distinct, isolated management network (VLAN).
C. It connects physically to the specific storage area allocated to a given customer.
D. The responsibility for securely installing and updating it falls on the customer.

**Correct Answer:** B

**Explanation:** Keep the control tools on their own private road. Identify what the protocol protects and at which layer. For example, authenticating a DNS response and encrypting an application session address different risks.

---

## Q45
**Question:** In order to ensure proper ________ in a secure cloud network environment, it is important to consider the use of DNSSEC, IPSec, and TLS.

A. Isolation
B. Motif
C. Multitenancy
D. Signal modulation

**Correct Answer:** A

**Explanation:** These tools keep your messages apart from others' messages. Identify what the protocol protects and at which layer. For example, authenticating a DNS response and encrypting an application session address different risks.

---

## Q46
**Question:** DNSSEC provides all of the following except ________.

A. Payload encryption
B. Origin authority
C. Data integrity
D. Authenticated denial of existence

**Correct Answer:** A

**Explanation:** DNSSEC proves the address is true but doesn't hide anything. Identify what the protocol protects and at which layer. For example, authenticating a DNS response and encrypting an application session address different risks.

---

## Q47
**Question:** All of the following are activities that should be performed when capturing and maintaining an accurate, secure system baseline except ________.

A. Update the OS baseline image according to a schedule interval, to include any necessary security patches and configuration modifications
B. Start with a clean installation (hardware or virtual) of the desired OS
C. Include only the default account credentials, nothing customized
D. Halt or remove all unnecessary services

**Correct Answer:** C

**Explanation:** Never leave the factory passwords in place. Keep a trusted configuration for rebuilding the workload. During host maintenance, also verify that capacity, networking, and storage remain available on the destination host.

---

## Q48
**Question:** All of the following are activities that should be performed when capturing and maintaining an accurate, secure system baseline except ________.

A. Remove all nonessential programs from the baseline image
B. Exclude the target system you intend to baseline from any scheduled updates/patching used in production systems
C. Include the baseline image in the asset inventory/configuration management database
D. Configure the host OS according to the baseline requirements

**Correct Answer:** B

**Explanation:** The example machine should have all its fixes too, so don't leave it out.

**⚠️ Less certain:** Some guides do freeze a system while capturing it; the other three are clearly recommended.

---

## Q49
**Question:** All of the following are activities that should be performed when capturing and maintaining an accurate, secure system baseline, except ________.

A. Audit the baseline to ensure that all configuration items have been included and applied correctly
B. Impose the baseline throughout the environment
C. Capture an image of the baseline system for future reference/versioning/rollback purposes
D. Document all baseline configuration elements and versioning data

**Correct Answer:** B

**Explanation:** Using the example on every machine is a later step, not part of making it. Keep a trusted configuration for rebuilding the workload. During host maintenance, also verify that capacity, networking, and storage remain available on the destination host.

---

## Q50
**Question:** You are the IT director for a small contracting firm. Your company is considering migrating to a cloud production environment. Which service model would best fit your needs if you wanted an option that reduced the chance of vendor lock-in but also did not require the highest degree of administration by your own personnel?

A. IaaS
B. PaaS
C. SaaS
D. TanstaafL

**Correct Answer:** B

**Explanation:** PaaS is in the middle: less work than IaaS and less stuck than SaaS. A PaaS provider supplies the managed application runtime. The customer can deploy code and configure its application without patching the underlying host OS.

---

## Q51
**Question:** You are the data manager for a retail company; you anticipate a much higher volume of sales activity in the final quarter of each calendar year than the other quarters. In order to handle these increased transactions, and to accommodate the temporary sales personnel you will hire for only that time period, you consider augmenting your internal, on-premises production environment with a cloud capability for a specific duration, and will return to operating fully on-premises after the period of increased activity. This is an example of ________.

A. Cloud framing
B. Cloud enhancement
C. Cloud fragility
D. Cloud bursting

**Correct Answer:** D

**Explanation:** Cloud bursting means borrowing extra room when yours is full. Distinguish the service layer from the deployment model. A team can choose provider-managed software, a managed runtime, or infrastructure independently of whether the environment is shared or dedicated.

---

## Q52
**Question:** You are the data manager for a retail company; you anticipate a much higher volume of sales activity in the final quarter of each calendar year than the other quarters. In order to handle these increased transactions, and to accommodate the temporary sales personnel you will hire for only that time period, you consider augmenting your internal, on-premises production environment with a cloud capability for a specific duration, and will return to operating fully on-premises after the period of increased activity. Which facet of cloud computing is most important for making this possible?

A. Broad network access
B. Rapid elasticity
C. Metered service
D. Resource pooling

**Correct Answer:** B

**Explanation:** It grows and shrinks quickly. That's rapid elasticity. Capacity expands and contracts as demand changes. Releasing capacity after a peak is as important to elasticity as adding it during the peak.

---

## Q53
**Question:** You are the data manager for a retail company; you anticipate a much higher volume of sales activity in the final quarter of each calendar year than the other quarters. In order to handle these increased transactions, and to accommodate the temporary sales personnel you will hire for only that time period, you consider augmenting your internal, on-premises production environment with a cloud capability for a specific duration, and will return to operating fully on-premises after the period of increased activity. Which deployment model best describes this type of arrangement?

A. Private cloud
B. Community cloud
C. Public cloud
D. Hybrid cloud

**Correct Answer:** D

**Explanation:** Some at home and some in the cloud: hybrid. A hybrid cloud connects distinct cloud environments in a way that enables data or application portability. Moving excess demand between them is one example.

---

## Q54
**Question:** You are the security manager for a research and development firm. Your company does contract work for a number of highly sensitive industries, including aerospace and pharmaceuticals. Your company’s senior management is considering cloud migration and wants an option that is highly secure but still offers some of the flexibility and reduced overhead of the cloud. Which of the following deployment models do you recommend?

A. Private cloud
B. Community cloud
C. Public cloud
D. Hybrid cloud

**Correct Answer:** A

**Explanation:** Very secret work needs its own private cloud. A private cloud is provisioned for exclusive use by one organization. Ownership and physical location are separate questions; a third party can host it.

---

## Q55
**Question:** You are the IT director for a small engineering services company. During the last year, one of your managing partners left the firm, and you lost several large customers, creating a cash flow problem. The remaining partners are looking to use a cloud environment as a means of drastically and quickly cutting costs, migrating away from the expense of operating an internal network. Which cloud deployment model would you suggest to best meet their needs?

A. Private cloud
B. Community cloud
C. Public cloud
D. Hybrid cloud

**Correct Answer:** C

**Explanation:** A public cloud uses infrastructure available to multiple customers, which reduces the need to build dedicated capacity before deployment. Provisioning can be rapid, but the total cost still depends on utilization, data transfer, and service choices.

---

## Q56
**Question:** You run an online club for antique piano enthusiasts. In order to better share photo files and other data online, you want to establish a cloud-based environment where all your members can connect their own devices and files to each other, at their discretion. You do not want to centralize payment for such services as ISP connectivity, and you want to leave that up to the members. Which cloud deployment model would best suit your needs?

A. Private cloud
B. Community cloud
C. Public cloud
D. Hybrid cloud

**Correct Answer:** B

**Explanation:** Friends with one hobby each bring their own: community. A community cloud is reserved for organizations with shared concerns, such as mission or compliance needs. Membership and governance distinguish it from a broadly available public service.

---

## Q57
**Question:** Full isolation of user activity, processes, and virtual network segments in a cloud environment is incredibly important because of risks due to ________.

A. DDoS
B. Unencrypted packets
C. Multitenancy
D. Insider threat

**Correct Answer:** C

**Explanation:** Strangers share machines, so walls between them matter much. Multiple tenants use shared infrastructure, so isolation must prevent one tenant's actions or data from crossing into another's resources.

---

## Q58
**Question:** You are the security manager for a small European appliance rental company. The senior management of your company is considering cloud migration for the production environment, which handles marketing, billing, and logistics. Which cloud deployment model should you be most likely to recommend?

A. Private cloud
B. Community cloud
C. Public cloud
D. Hybrid cloud

**Correct Answer:** C

**Explanation:** Simple business work doesn't need anything fancy, so the cheap public cloud fits.

**⚠️ Less certain:** European privacy duties could argue for private.

---

## Q59
**Question:** You are the security manager for a data analysis company. Your senior management is considering a cloud migration in order to use the greater capabilities of a cloud provider to perform calculations and computations. Your company wants to ensure that neither the contractual nor the technical setup of the cloud service will affect your data sets in any way so that you are not locked-in to a single provider. Which of the following criteria will probably be most crucial for your choice of cloud providers?

A. Portability
B. Interoperability
C. Resiliency
D. Governance

**Correct Answer:** A

**Explanation:** Portability means you can move your things out easily. Portability is demonstrated when a workload or dataset can move and function elsewhere. A successful export is only the first step; test the import and the resulting behavior.

---

## Q60
**Question:** Migrating to a cloud environment will reduce an organization’s dependence on ________.

A. Capital expenditures for IT
B. Operational expenditures for IT
C. Data-driven workflows
D. Customer satisfaction

**Correct Answer:** A

**Explanation:** You don't need to buy big machines anymore. Distinguish the service layer from the deployment model. A team can choose provider-managed software, a managed runtime, or infrastructure independently of whether the environment is shared or dedicated.

---

## Q61
**Question:** Firewalls, DLP and DRM solutions, and security information and event management (SIEM) products are all examples of ________ controls.

A. Technical
B. Administrative
C. Physical
D. Competing

**Correct Answer:** A

**Explanation:** They are machines and programs, so technical controls. Classify a control by the effect it produces. A monitoring control supplies evidence of activity; a preventive control must be able to interrupt or disallow the action.

---

## Q62
**Question:** Fiber-optic lines are considered part of layer ________ of the OSI model.

A. 1
B. 3
C. 5
D. 7

**Correct Answer:** A

**Explanation:** Fiber carries signals as light through a physical medium. That places the fiber itself at OSI layer 1. Frames, addresses, and routes belong to higher layers.

---

## Q63
**Question:** It is probably fair to assume that SaaS functions take place at layer ________ of the OSI model.

A. 1
B. 3
C. 5
D. 7

**Correct Answer:** D

**Explanation:** SaaS delivers application functions to users. Layer 7 is the closest OSI analogy for those functions, even though the service also depends on lower layers for transport and connectivity.

---

## Q64
**Question:** Because of the nature of the cloud, all access is remote access. One of the preferred technologies employed for secure remote access is ________.

A. VPN
B. HTML
C. DEED
D. DNS

**Correct Answer:** A

**Explanation:** A VPN establishes a protected connection across an untrusted network. Remote access also requires authentication and limits on which internal resources the connected user can reach.

---

## Q65
**Question:** You are the security manager for a small retailer engaged in e-commerce. A large part of your sales is transacted through the use of credit/debit cards. You have determined that the costs of maintaining an encrypted storage capability in order to meet compliance requirements is cost-prohibitive. What other technology can you use instead, to meet the needs?

A. Obfuscation
B. Masking
C. Tokenization
D. Hashing

**Correct Answer:** C

**Explanation:** Use tokens in place of card numbers, as with arcade coins. Identify what the protocol protects and at which layer. For example, authenticating a DNS response and encrypting an application session address different risks.

---

## Q66
**Question:** Which of the following mechanisms cannot be used by a data loss prevention (DLP) solution to sort data?

A. Labels
B. Metadata
C. Content strings
D. Inverse signifiers

**Correct Answer:** D

**Explanation:** DLP products can recognize patterns, known document fingerprints, or classification labels when deciding how to handle data. “Inverse signifiers” is the distractor because it names none of these recognition mechanisms.

---

## Q67
**Question:** You are the security manager for an online marketing company. Your company has recently migrated to a cloud production environment and has deployed a number of new cloud-based protection mechanisms offered by both third parties and the cloud provider, including DLP and SIEM solutions. After one week of operation, your security team reports an inordinate amount of time responding to potential incidents that have turned out to only be false-positive reports. Management is concerned that the cloud migration was a bad idea and that it is too costly in terms of misspent security efforts. What do you recommend?

A. Change the control set so that you use only security products not offered by the cloud provider.
B. Change the control set so that you use only security products only offered by the cloud provider.
C. Wait three weeks before making a final decision.
D. Move back to an on-premises environment as soon as possible to avoid additional wasted funds/effort.

**Correct Answer:** C

**Explanation:** New alarms ring too often at first. Give them time to learn. Classify a control by the effect it produces. A monitoring control supplies evidence of activity; a preventive control must be able to interrupt or disallow the action.

---

## Q68
**Question:** In a cloud context, who determines the risk appetite of your organization?

A. The cloud provider
B. Your ISP
C. Federal regulators
D. Senior management

**Correct Answer:** D

**Explanation:** The bosses decide how much danger is okay. Classify a control by the effect it produces. A monitoring control supplies evidence of activity; a preventive control must be able to interrupt or disallow the action.

---

## Q69
**Question:** You are the security manager for a small application development company. Your company is considering the use of the cloud for software testing purposes. Which of the following traits of cloud functionality is probably the most crucial, in terms of deciding which cloud provider you will choose?

A. Portability
B. Interoperability
C. Resiliency
D. Governance

**Correct Answer:** A

**Explanation:** You want to move what you tested to anywhere.

**⚠️ Less certain:** Interoperability (B) is arguable; the book's index links portability to this page.

---

## Q70
**Question:** You are the security manager for a small application development company. Your company is considering the use of the cloud for software testing purposes. Which cloud service model is most likely to suit your needs?

A. IaaS
B. PaaS
C. SaaS
D. LaaS

**Correct Answer:** B

**Explanation:** PaaS gives the test team a managed application runtime. The team can deploy its own code and exercise it without first installing and maintaining the guest operating system.

---

## Q71
**Question:** ISO 31000 is most similar to which of the following regulations/standards/guidelines/ frameworks?

A. NIST 800-37
B. COBIT
C. ITIL
D. GDPR

**Correct Answer:** A

**Explanation:** Both are about handling risk. NIST SP 800-37 describes a risk management process that connects system categorization, controls, assessment, authorization, and ongoing monitoring.

---

## Q72
**Question:** Which of the following entities publishes a cloud-centric set of risk-benefit recommendations that includes a “Top 8” list of security risks an organization might face during a cloud migration, based on likelihood and impact?

A. NIST
B. ISO
C. ENISA
D. PCI

**Correct Answer:** C

**Explanation:** ENISA, from Europe, wrote that list. A framework can map control objectives to several obligations. For an actual assessment, verify the applicable jurisdiction, version, scope, and evidence required.

---

## Q73
**Question:** Which standards body depends heavily on contributions and input from its open membership base?

A. NIST
B. ISO
C. ICANN
D. CSA

**Correct Answer:** D

**Explanation:** The CSA is built on its many volunteers' help. A framework can map control objectives to several obligations. For an actual assessment, verify the applicable jurisdiction, version, scope, and evidence required.

---

## Q74
**Question:** In regard to most privacy guidance, the data subject is ________.

A. The individual described by the privacy data
B. The entity that collects or creates the privacy data
C. The entity that utilizes privacy data on behalf of the controller
D. The entity that regulates privacy data

**Correct Answer:** A

**Explanation:** The subject is the person the information is about. The controller determines the purposes and means of processing. A processor acts on behalf of a controller, while the data subject is the individual the information concerns.

---

## Q75
**Question:** In regard to most privacy guidance, the data controller is ________.

A. The individual described by the privacy data
B. The entity that collects or creates the privacy data
C. The entity that utilizes privacy data on behalf of the controller
D. The entity that regulates privacy data

**Correct Answer:** B

**Explanation:** The controller collects the information and decides what to do with it. The controller determines the purposes and means of processing. A processor acts on behalf of a controller, while the data subject is the individual the information concerns.

---

## Q76
**Question:** In regard to most privacy guidance, the data processor is ________.

A. The individual described by the privacy data
B. The entity that collects or creates the privacy data
C. The entity that utilizes privacy data on behalf of the controller
D. The entity that regulates privacy data

**Correct Answer:** C

**Explanation:** The processor handles it for the controller. The controller determines the purposes and means of processing. A processor acts on behalf of a controller, while the data subject is the individual the information concerns.

---

## Q77
**Question:** In most privacy-regulation situations, which entity is most responsible for deciding how a particular privacy-related data set will be used or processed?

A. The data subject
B. The data controller
C. The data steward
D. The data custodian

**Correct Answer:** B

**Explanation:** The controller determines why personal data will be processed and the essential means of processing. Outsourcing database operations to a processor does not by itself transfer that decision-making role.

---

## Q78
**Question:** In most privacy-regulation situations, which entity is most responsible for the day-to-day maintenance and security of a privacy-related data set?

A. The data subject
B. The data controller
C. The data steward
D. The data custodian

**Correct Answer:** D

**Explanation:** The custodian takes care of it every day, like a zookeeper. The controller determines the purposes and means of processing. A processor acts on behalf of a controller, while the data subject is the individual the information concerns.

---

## Q79
**Question:** You are the compliance officer for a medical device manufacturing firm. Your company maintains a cloud-based list of patients currently fitted with your devices, for long-term care and quality assurance purposes. The list is maintained in a database that cross-references details about the hardware and some billing data. In this situation, who is likely to be considered the data custodian, under many privacy regulations/laws?

A. You (the compliance officer)
B. The cloud provider’s network security team
C. Your company
D. The database administrator

**Correct Answer:** D

**Explanation:** The database administrator looks after the database each day. The controller determines the purposes and means of processing. A processor acts on behalf of a controller, while the data subject is the individual the information concerns.

---

## Q80
**Question:** Which of the following is probably least suited for inclusion in the service-level agreement (SLA) between a cloud customer and cloud provider?

A. Bandwidth
B. Jurisdiction
C. Storage space
D. Availability

**Correct Answer:** B

**Explanation:** Which court is used isn't a number you can count each month. Put it elsewhere in the contract. A measurable service commitment needs a metric, a measurement period, and evidence both parties can inspect. Remedies and exit arrangements should be explicit in the agreement.

---

## Q81
**Question:** Which of the following items, included in the contract between a cloud customer and cloud provider, can best aid in reducing vendor lock-in?

A. Data format type and structure
B. Availability
C. Storage space
D. List of available OSs

**Correct Answer:** A

**Explanation:** If you know the format, you can take your data elsewhere. A measurable service commitment needs a metric, a measurement period, and evidence both parties can inspect. Remedies and exit arrangements should be explicit in the agreement.

---

## Q82
**Question:** Which of the following contract terms most incentivizes the cloud provider to meet the requirements listed in the SLA?

A. Regulatory oversight
B. Financial penalties
C. Performance details
D. Desire to maintain customer satisfaction

**Correct Answer:** B

**Explanation:** A financial remedy gives a service-level commitment an economic consequence. The agreement should identify the performance threshold, how it will be measured, and how a failure triggers that remedy.

---

## Q83
**Question:** Which of the following contract terms most incentivizes the cloud customer to meet the requirements listed in the contract?

A. Financial penalties
B. Regulatory oversight
C. Suspension of service
D. Media attention

**Correct Answer:** C

**Explanation:** If you don't pay, they turn it off. That makes customers behave. A measurable service commitment needs a metric, a measurement period, and evidence both parties can inspect. Remedies and exit arrangements should be explicit in the agreement.

---

## Q84
**Question:** Which of the following is not a reason for conducting audits?

A. Regulatory compliance
B. User satisfaction
C. Determination of service quality
D. Security assurance

**Correct Answer:** B

**Explanation:** An audit compares evidence against defined criteria, such as a control requirement. Customer satisfaction is generally measured through feedback or surveys unless it is specifically included in the audit criteria.

---

## Q85
**Question:** Which of the following is a tool that can be used to perform security control audits?

A. FIPS 140-2
B. The GDPR
C. ISO 27001
D. The CSA CCM

**Correct Answer:** D

**Explanation:** The CCM is a list of controls you can check against. A measurable service commitment needs a metric, a measurement period, and evidence both parties can inspect. Remedies and exit arrangements should be explicit in the agreement.

---

## Q86
**Question:** Which of the following dictates the requirements for US federal agencies operating in a cloud environment?

A. ISO 27002
B. NIST SP 800-37
C. ENISA
D. FedRAMP

**Correct Answer:** D

**Explanation:** FedRAMP tells US agencies how to use clouds. A framework can map control objectives to several obligations. For an actual assessment, verify the applicable jurisdiction, version, scope, and evidence required.

---

## Q87
**Question:** Which of the following common aspects of cloud computing can aid in audit efforts?

A. Scalability
B. Virtualization
C. Multitenancy
D. Metered self-service

**Correct Answer:** D

**Explanation:** Usage metering provides records that can support an audit. NIST calls the underlying cloud characteristic measured service. A measurable service commitment needs a metric, a measurement period, and evidence both parties can inspect. Remedies and exit arrangements should be explicit in the agreement.

---

## Q88
**Question:** Which of the following does not typically represent a means for enhanced authentication?

A. Challenge questions
B. Variable keystrokes
C. Out-of-band identity confirmation
D. Dynamic end-user knowledge

**Correct Answer:** B

**Explanation:** Changing how you type isn't a usual proof. The others are. Authentication factors come from independent categories such as knowledge, possession, and inherence. Two checks from the same category do not automatically provide multifactor authentication.

---

## Q89
**Question:** Which of the following is not a common identity federation standard?

A. WS-Federation
B. OpenID
C. OISame
D. SAML

**Correct Answer:** C

**Explanation:** Federation depends on recognized mechanisms for conveying and validating identity information across trust boundaries. “OISame” is the invented option. SAML and OpenID Connect are examples with defined issuer and recipient behavior.

---

## Q90
**Question:** Multifactor authentication typically includes two or more of all the following elements except ________.

A. What you know
B. Who you know
C. What you are
D. What you have

**Correct Answer:** B

**Explanation:** A factor supplies evidence tied to the claimant, such as possession of a registered device. Knowing another person does not demonstrate control of an independent authentication factor.

---

## Q91
**Question:** Which of the following aspects of cloud computing can enhance the customer’s BC/DR efforts?

A. Multitenancy
B. Pooled resources
C. Virtualization
D. Remote access

**Correct Answer:** D

**Explanation:** If the office floods, you can still work from home. Independent locations and flexible capacity can support recovery, provided the recovery site can obtain the data, keys, connectivity, and people needed to run the service.

---

## Q92
**Question:** Which of the following aspects of cloud computing can enhance the customer’s BC/DR efforts?

A. Rapid elasticity
B. Online collaboration
C. Support of common regulatory frameworks
D. Attention to customer service

**Correct Answer:** A

**Explanation:** The cloud grows fast when you suddenly need more. Capacity expands and contracts as demand changes. Releasing capacity after a peak is as important to elasticity as adding it during the peak.

---

## Q93
**Question:** Which of the following aspects of cloud computing can enhance the customer’s BC/DR efforts?

A. On-demand self-service
B. Pooled resources
C. Virtualization
D. The control plane

**Correct Answer:** A

**Explanation:** You can start new machines yourself right away, without waiting. Independent locations and flexible capacity can support recovery, provided the recovery site can obtain the data, keys, connectivity, and people needed to run the service.

---

## Q94
**Question:** What functional process can also aid BC/DR efforts?

A. The system development life cycle (SDLC)
B. Data classification
C. Honeypots
D. Identity management

**Correct Answer:** B

**Explanation:** Knowing which data is most important tells you what to save first. Assess dependencies that could fail together. A backup site improves resilience only when people can reach it, recover the data, and operate the required service within its recovery objectives.

---

## Q95
**Question:** Which common security tool can aid in the overall BC/DR process?

A. Honeypots
B. DLP
C. SIEM
D. Firewalls

**Correct Answer:** C

**Explanation:** A SIEM can correlate events that signal an outage or escalating incident. Early warning helps responders decide when to invoke continuity procedures; the SIEM itself does not restore the service.

---

## Q96
**Question:** Which of the following aspects of cloud computing can enhance the customer’s BC/DR efforts?

A. Geographical separation of data centers
B. Hypervisor security
C. Pooled resources
D. Multitenancy

**Correct Answer:** A

**Explanation:** Geographic separation can keep a local hazard from disabling both sites. Verify that the sites also have independent power, network paths, and accessible recovery credentials.

---

## Q97
**Question:** Which of the following is not typically utilized as an information source for BC/DR event anticipation?

A. Open-source news
B. Business threat intelligence
C. SIEM solutions
D. Weather monitoring agencies

**Correct Answer:** C

**Explanation:** SIEM looks inside your computers. News and weather tell you what's coming from outside. Assess dependencies that could fail together. A backup site improves resilience only when people can reach it, recover the data, and operate the required service within its recovery objectives.

---

## Q98
**Question:** Which of the following aspects of the BC/DR process poses a risk to the organization?

A. Premature return to normal operations
B. Event anticipation information
C. Assigning roles for BC/DR activities
D. Preparing the continuity-of-operations plan

**Correct Answer:** A

**Explanation:** Returning to the primary site before the fault is resolved can repeat the outage. Check service health and data consistency before directing users back to that site.

---

## Q99
**Question:** Which of the following aspects of the BC/DR process poses a risk to the organization?

A. Threat intelligence gathering
B. Preplacement of response assets
C. Budgeting for disaster
D. Full testing of the plan

**Correct Answer:** D

**Explanation:** A full recovery test exercises real dependencies and may disrupt production if a switch or restoration fails. Define rollback criteria and assign someone authority to stop the exercise.

---

## Q100
**Question:** In container virtualization, unlike standard virtualization, what is not included?

A. Hardware emulation
B. OS replication
C. A single kernel
D. The possibility for multiple containers

**Correct Answer:** B

**Explanation:** Containers share one operating system, so it isn't copied for each.

**⚠️ Less certain:** Hardware emulation (A) is also absent; the book stresses the shared OS.

---

## Q101
**Question:** Which of the following is not typically a phase in the SDLC?

A. Define
B. Test
C. Develop
D. Sanitization

**Correct Answer:** D

**Explanation:** Sanitization is not a usual step in making software. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q102
**Question:** An API gateway can typically offer all of the following capabilities except ________.

A. Rate limiting
B. Access control
C. Hardware confirmation
D. Logging

**Correct Answer:** C

**Explanation:** An API gateway is software; it doesn't check hardware. An application gateway handles supported request formats and policies at a defined boundary. The underlying service still needs its own access controls and input handling.

---

## Q103
**Question:** Cloud customers in a managed service environment can place all the following types of firewalls except ________.

A. Provider operated
B. Host based
C. Third party
D. Hardware

**Correct Answer:** D

**Explanation:** You can't carry your own box into the provider's building. An application gateway handles supported request formats and policies at a defined boundary. The underlying service still needs its own access controls and input handling.

---

## Q104
**Question:** The Transport Layer Security (TLS) protocol creates a secure communications channel over public media (such as the Internet). In a typical TLS session, who initiates the protocol?

A. The server
B. The client
C. The certifying authority
D. The ISP

**Correct Answer:** B

**Explanation:** The TLS client initiates negotiation with a ClientHello. The peers then negotiate connection parameters and establish traffic keys before relying on the protected session.

---

## Q105
**Question:** The Transport Layer Security (TLS) protocol creates a secure communications channel over public media (such as the Internet). In a typical TLS session, what is the usual means for establishing trust between the parties?

A. Out-of-band authentication
B. Multifactor authentication
C. PKI certificates
D. Preexisting knowledge of each other

**Correct Answer:** C

**Explanation:** In a typical HTTPS session the client validates the server certificate and checks the requested hostname. The handshake also establishes that the peer controls the corresponding private key.

---

## Q106
**Question:** The Transport Layer Security (TLS) protocol creates a secure communications channel over public media (such as the Internet). In a typical TLS session, what form of cryptography is used for the session key?

A. Symmetric key
B. Asymmetric key pairs
C. Hashing
D. One asymmetric key pair

**Correct Answer:** A

**Explanation:** The session uses one shared key because it's quick. Identify what the protocol protects and at which layer. For example, authenticating a DNS response and encrypting an application session address different risks.

---

## Q107
**Question:** DevOps is a form of software development that typically joins the software development team with ________.

A. The production team
B. The testing team
C. The security office
D. Management

**Correct Answer:** A

**Explanation:** DevOps means builders and runners work as one team. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q108
**Question:** The Agile Manifesto for software development focuses largely on ________.

A. Secure build
B. Thorough documentation
C. Working prototypes
D. Proper planning

**Correct Answer:** C

**Explanation:** Agile likes working things more than papers. Define what the test is meant to show and what data participants may access. A representative test environment can expose defects without putting production information at unnecessary risk.

---

## Q109
**Question:** When a program’s source code is open to review by the public, what is that software called?

A. Freeware
B. Malware
C. Open source
D. Shareware

**Correct Answer:** C

**Explanation:** Open-source software distributes source code under a license that permits specified use, modification, and redistribution. Access to read the code alone does not establish that a license is open source.

---

## Q110
**Question:** Why is SOAP used for accessing web services instead of DCOM and CORBA?

A. SOAP provides a much more lightweight solution.
B. SOAP replaces binary messaging with XML.
C. SOAP is much more secure.
D. SOAP is newer.

**Correct Answer:** B

**Explanation:** SOAP uses readable XML rather than secret machine code (binary). An application gateway handles supported request formats and policies at a defined boundary. The underlying service still needs its own access controls and input handling.

---

## Q111
**Question:** How does REST make web service requests?

A. XML
B. SAML
C. URIs
D. TLS

**Correct Answer:** C

**Explanation:** A REST-style HTTP interface identifies a resource with a URI and acts on it using a method such as GET. The URI identifies the resource, while the method expresses the requested operation.

---

## Q112
**Question:** REST outputs often take the form of ________.

A. JSON
B. Certificates
C. Database entries
D. WS-Policy

**Correct Answer:** A

**Explanation:** JSON is a common representation for a resource returned by an HTTP API. REST does not require JSON; the representation can also be XML or another supported media type.

---

## Q113
**Question:** “Sensitive data exposure” is often included on the list of the OWASP Top Ten web application vulnerabilities. In addition to programming discipline and technological controls, what other approach is important for attenuating this risk?

A. Physical access control to the facility
B. User training
C. Crafting sophisticated policies
D. Redundant backup power

**Correct Answer:** B

**Explanation:** Teach people not to leak secrets. An application gateway handles supported request formats and policies at a defined boundary. The underlying service still needs its own access controls and input handling.

---

## Q114
**Question:** During maintenance mode for a given node in a virtualized environment, which of the following conditions is not accurate?

A. Generation of new instances is prevented.
B. Admin access is prevented.
C. Alerting mechanisms are suspended.
D. Events are logged.

**Correct Answer:** B

**Explanation:** The fixer must get in to fix things, so admins still have access. Keep a trusted configuration for rebuilding the workload. During host maintenance, also verify that capacity, networking, and storage remain available on the destination host.

---

## Q115
**Question:** How are virtual machines moved from active hosts when the host is being put into maintenance mode?

A. As a snapshotted image file
B. In encrypted form
C. As a live instance
D. Via portable media

**Correct Answer:** C

**Explanation:** They move while still running: live migration. Keep a trusted configuration for rebuilding the workload. During host maintenance, also verify that capacity, networking, and storage remain available on the destination host.

---

## Q116
**Question:** Which of the following is not a typical mechanism used by IDS/IPS solutions to detect threats?

A. Signature-based detection
B. Content-based detection
C. Statistical-based detection
D. Heuristic detection

**Correct Answer:** B

**Explanation:** Detectives use signatures, statistics or clever guessing (heuristics). "Content-based" isn't usual. Detection depends on observable signals. Recording when a decoy resource is accessed can produce a useful alert even when normal production traffic is difficult to classify.

---

## Q117
**Question:** When deploying a honeypot/honeynet, it is best to fill it with ________ data.

A. Masked
B. Raw
C. Encrypted
D. Useless

**Correct Answer:** D

**Explanation:** Fill the trap with junk, so nothing is lost if it's taken. Detection depends on observable signals. Recording when a decoy resource is accessed can produce a useful alert even when normal production traffic is difficult to classify.

---

## Q118
**Question:** The cloud provider should be required to make proof of vulnerability scans available to all of the following except ________.

A. Regulators
B. The public
C. Auditors
D. The cloud customer

**Correct Answer:** B

**Explanation:** A vulnerability report can contain sensitive system details. Restrict the detailed findings to authorized recipients who need them for remediation or assurance, and use a scoped summary for broader audiences.

---

## Q119
**Question:** You are the security director for a chain of automotive repair centers across several states. Your company uses a cloud SaaS provider, for business functions that cross several of the locations of your facilities, such as: 1) ordering parts 2) logistics and inventory 3) billing, and 4) marketing. The manager at one of your newest locations reports that there is a competing car repair company that has a logo that looks almost exactly like the one your company uses. This intellectual property is likely protected as a ________.

A. Copyright
B. Trademark
C. Patent
D. Trade secret

**Correct Answer:** B

**Explanation:** A logo can function as a trademark when customers use it to identify the source of goods or services. That source-identifying function is the clue in the question.

---

## Q120
**Question:** You are the security director for a chain of automotive repair centers across several states. Your company uses a cloud SaaS provider, for business functions that cross several of the locations of your facilities, such as: 1) ordering parts 2) logistics and inventory 3) billing, and 4) marketing. The manager at one of your newest locations reports that there is a competing car repair company that has a logo that looks almost exactly like the one your company uses. This conflict will most likely have to be resolved with what legal method?

A. Breach of contract lawsuit
B. Criminal prosecution
C. Civil suit
D. Military tribunal

**Correct Answer:** C

**Explanation:** It's a fight between companies, so a civil suit. A brand identifier can raise a trademark issue. To assess the dispute, identify the mark, the goods or services, the relevant territory, and how customers encounter it.

---

## Q121
**Question:** You are the security director for a chain of automotive repair centers across several states. Your company uses a cloud SaaS provider, for business functions that cross several of the locations of your facilities, such as: 1) ordering parts 2) logistics and inventory 3) billing, and 4) marketing. The manager at one of your newest locations reports that there is a competing car repair company that has a logo that looks almost exactly like the one your company uses. What will most likely affect the determination of who has ownership of the logo?

A. Whoever first used the logo
B. The jurisdiction where both businesses are using the logo simultaneously
C. Whoever first applied for legal protection of the logo
D. Whichever entity has the most customers that recognize the logo

**Correct Answer:** A

**Explanation:** In the US, the first one who really used the logo usually owns it.

**⚠️ Less certain:** The book may say C (first to register); many other countries follow that.

---

## Q122
**Question:** Which SSAE 16 audit report is simply an attestation of audit results?

A. SOC 1
B. SOC 2, Type 1
C. SOC 2, Type 2
D. SOC 3

**Correct Answer:** D

**Explanation:** A SOC 3 report communicates a general-use assurance conclusion about controls relevant to trust services criteria. Its level of detail differs from a SOC 2 report intended for users who need deeper assurance information.

---

## Q123
**Question:** Which SSAE 16 report is purposefully designed for public release (for instance, to be posted on a company’s website)?

A. SOC 1
B. SOC 2, Type 1
C. SOC 2, Type 2
D. SOC 3

**Correct Answer:** D

**Explanation:** SOC 3 is intended for general use, so a provider can publish it for a broad audience. Readers who need the detailed system description and control testing typically seek a suitably scoped SOC 2 report.

---

## Q124
**Question:** Which of the following countries has a national privacy law that conforms to EU legislation?

A. The United States
B. Australia
C. Jamaica
D. Honduras

**Correct Answer:** B

**Explanation:** In the book Australia counts as having a good law.

**⚠️ Less certain:** Dated: Australia has no formal EU adequacy decision.

---

## Q125
**Question:** Which of the following countries has a national privacy law that conforms to EU legislation?

A. Japan
B. Alaska
C. Belize
D. Madagascar

**Correct Answer:** A

**Explanation:** Japan has a privacy law which the EU accepted (in 2019). A framework can map control objectives to several obligations. For an actual assessment, verify the applicable jurisdiction, version, scope, and evidence required.

---
