# Chapter 1: Architectural Concepts and Design Requirements (Domain 1) — Questions, Answers, Explanations

Source: "CCSP Official (ISC)2 Practice Tests" (2018) — questions only. For personal study.
The book's answer key was not available: answers and explanations here are independently written.
Where you see "⚠️ Less certain", read the reason before relying on it.

---

## Q1
**Question:** Alice is the CEO for a software company; she is considering migrating the operation from the current on-premises legacy environment into the cloud. Which cloud service model should she most likely consider for her company’s purposes?

A. Platform as a service (PaaS)
B. Software as a service (SaaS)
C. Backup as a service (Baas)
D. Information as a service (IaaS)

**Correct Answer:** A

**Explanation:** A development team using PaaS deploys its own code while the provider maintains the runtime and operating system. That division fits a company looking for a place to build and run applications. SaaS would fit a team looking to use an already-built application.

---

## Q2
**Question:** Alice is the CEO for a software company; she is considering migrating the operation from the current on-premises legacy environment into the cloud. Which aspect of cloud computing should she be most concerned about, in terms of security issues?

A. Multitenancy
B. Metered service
C. Service-level agreement (SLA)
D. Remote access

**Correct Answer:** A

**Explanation:** Multitenancy means sharing one building with strangers, like an apartment block. If the walls are thin, a neighbor might peek at your things. That is new when you leave your own house. Multiple tenants use shared infrastructure, so isolation must prevent one tenant's actions or data from crossing into another's resources.

---

## Q3
**Question:** Alice is the CEO for a software company; she is considering migrating the operation from the current on-premises legacy environment into the cloud. In order to protect her company’s intellectual property, Alice might want to consider implementing all these techniques/ solutions except ________.

A. Egress monitoring
B. Encryption
C. Turnstiles
D. Digital watermarking

**Correct Answer:** C

**Explanation:** Turnstiles are spinning gates that stop bodies, not copied files. Ideas stored in computers are guarded by secret codes (encryption), hidden name tags (watermarks) and guards watching what leaves (egress monitoring). A control for intellectual property should address unauthorized access, copying, or disclosure of the work. A physical entrance control addresses a different path.

---

## Q4
**Question:** Alice is the CEO for a software company; she is considering migrating the operation from the current on-premises legacy environment into the cloud. What is probably the biggest factor in her decision?

A. Network scalability
B. Offsite backup capability
C. Global accessibility
D. Reduced overall cost due to outsourcing administration

**Correct Answer:** D

**Explanation:** Most families choose the bus over buying a car because it costs less. Companies move to the cloud mainly to save money by letting someone else run the machines. Trace responsibility one layer at a time. Under IaaS the customer normally patches the guest OS, while PaaS shifts runtime and OS maintenance to the provider.

---

## Q5
**Question:** In which of the following situations does the data owner have to administer the OS?

A. IaaS
B. PaaS
C. Offsite archive
D. SaaS

**Correct Answer:** A

**Explanation:** In IaaS you rent an empty room and must furnish it yourself, including the operating system. In PaaS and SaaS the landlord already put that in. An IaaS provider operates the physical infrastructure and virtualization layer. The customer typically installs and patches the guest OS and manages applications and data.

---

## Q6
**Question:** You are setting up a cloud implementation for an online retailer who will accept credit card payments. According to the Payment Card Industry Data Security Standard (PCI DSS), what can you never store for any length of time?

A. Personal data of consumers
B. The credit card verification (CCV) number
C. The credit card number
D. Home address of the customer

**Correct Answer:** B

**Explanation:** The CCV is the little secret number that proves you hold the card. Like a password whispered once, a shop may use it but must never write it down to keep. Distinguish the data being protected from the merchant's validation obligations. Transaction volume can affect validation requirements, while the type of payment data determines how it may be retained.

---

## Q7
**Question:** The Payment Card Industry Data Security Standard (PCI DSS) distinguishes merchants by different tiers, based on ________.

A. Number of transactions per year
B. Dollar value of transactions per year
C. Geographic location
D. Jurisdiction

**Correct Answer:** A

**Explanation:** PCI counts how many times people pay, not how much money. A lemonade stand with a million small sales is in a bigger tier than a shop with ten huge ones. Distinguish the data being protected from the merchant's validation obligations. Transaction volume can affect validation requirements, while the type of payment data determines how it may be retained.

---

## Q8
**Question:** What is usually considered the difference between business continuity (BC) efforts and disaster recovery (DR) efforts?

A. BC involves a recovery time objective (RTO), and DR involves a recovery point objective (RPO).
B. BC is for events caused by humans (like arson or theft), while DR is for natural disasters.
C. BC is about maintaining critical functions during a disruption of normal operations, and DR is about recovering to normal operations after a disruption.
D. BC involves protecting human assets (personnel, staff, users), while DR is about protecting property (assets, data).

**Correct Answer:** C

**Explanation:** If the kitchen catches fire, BC is ordering pizza so everyone still eats. DR is fixing the kitchen so you can cook again. A continuity plan identifies operations that must continue during disruption. A recovery plan identifies the systems, people, and supplier commitments required to restore them.

---

## Q9
**Question:** For business continuity and disaster recovery (BCDR) purposes, the contract between cloud provider and customer should include all of the following except ________.

A. Which party will be responsible for initiating a BCDR response activity
B. How a BCDR response will be initiated
C. How soon the customer’s data can be ported to a new cloud provider in the event a disruptive event makes the current provider unable to continue service
D. How much a new cloud provider will charge the customer in the event data has to be ported from the current cloud provider because of a disruptive event

**Correct Answer:** D

**Explanation:** You can agree today who acts, how, and how fast. But you can't make your current provider promise what a completely different store will charge later. A continuity plan identifies operations that must continue during disruption. A recovery plan identifies the systems, people, and supplier commitments required to restore them.

---

## Q10
**Question:** When the cloud customer requests modifications to the current contract or service-level agreement (SLA) between the cloud customer and provider for business continuity/disaster recovery (BD/DR) purposes, who should absorb the cost of modification?

A. The customer absorbs the cost.
B. The provider absorbs the cost.
C. The cost should be split equally.
D. Modifications don’t cost anything.

**Correct Answer:** A

**Explanation:** If you ask for extra toppings on your pizza, you pay for them. The customer wants the change, so the customer pays. A continuity plan identifies operations that must continue during disruption. A recovery plan identifies the systems, people, and supplier commitments required to restore them.

---

## Q11
**Question:** Which of the following is not a factor an organization might use in the cost-benefit analysis when deciding whether to migrate to a cloud environment?

A. Pooled resources in the cloud
B. Shifting from capital expenditures to support IT investment to operational expenditures
C. The time savings and efficiencies offered by the cloud service
D. Branding associated with which cloud provider might be selected

**Correct Answer:** D

**Explanation:** Choosing a lunchbox for the cartoon on it doesn't save money. The provider's brand name isn't part of weighing costs against benefits; savings and efficiency are. Compare costs over the same period and workload. Equipment purchases and depreciation may fall while usage charges, network fees, and administration continue.

---

## Q12
**Question:** Which of the following is the least important factor an organization might use in the cost-benefit analysis when deciding whether to migrate to a cloud environment?

A. Depreciation of IT assets
B. Shift in focus from IT dependencies to business process opportunities
C. The cloud provider’s proximity to the organization’s employees
D. Costs associated with utility consumption

**Correct Answer:** C

**Explanation:** The cloud is reached over the Internet, so it hardly matters if the provider's building is near you, just as a movie streams the same from near or far. Compare costs over the same period and workload. Equipment purchases and depreciation may fall while usage charges, network fees, and administration continue.

---

## Q13
**Question:** Which of the following is an aspect of IT costs that should be reduced by moving into the cloud?

A. Number of users
B. Cost of software licensing
C. Number of applications
D. Number of clientele

**Correct Answer:** B

**Explanation:** With many cloud services the provider buys the software licenses and shares the cost, like a library buying one book for everybody. The number of users or customers doesn't shrink. Compare costs over the same period and workload. Equipment purchases and depreciation may fall while usage charges, network fees, and administration continue.

---

## Q14
**Question:** Which of the following is an aspect of IT costs that should be reduced by moving into the cloud?

A. Utilities costs
B. Security costs
C. Landscaping costs
D. Travel costs

**Correct Answer:** A

**Explanation:** If the computers live in someone else's house, they pay for the electricity and cooling. Your own power bill gets smaller. Compare costs over the same period and workload. Equipment purchases and depreciation may fall while usage charges, network fees, and administration continue.

---

## Q15
**Question:** Which of the following is an aspect of IT costs that should be reduced by moving into the cloud?

A. Personnel training
B. Personnel turnover
C. Loss due to depreciation of IT assets
D. Loss due to an internal data breach

**Correct Answer:** C

**Explanation:** A new bike loses value every year. If you rent instead of own, that loss isn't yours. Cloud customers don't own the machines, so they don't lose that value. Compare costs over the same period and workload. Equipment purchases and depreciation may fall while usage charges, network fees, and administration continue.

---

## Q16
**Question:** While cloud migration might offer significant cost savings for an organization, which of the following factors might reduce the actual financial benefit the organization realizes in a cloud environment?

A. Altitude of the cloud data center
B. Security controls and countermeasures
C. Loss of ownership of IT assets
D. Costs of Internet connectivity for remote users

**Correct Answer:** B

**Explanation:** You may save money renting, but if you must buy extra locks and alarms to feel safe, the savings shrink. Security controls cost money. Compare costs over the same period and workload. Equipment purchases and depreciation may fall while usage charges, network fees, and administration continue.

---

## Q17
**Question:** What is the international standard that dictates creation of an organizational information security management system (ISMS)?

A. NIST SP 800-53
B. PCI DSS
C. ISO 27001
D. NIST SP 800-37

**Correct Answer:** C

**Explanation:** ISO 27001 is the world's recipe for building an ISMS, the plan for how a whole organization keeps information safe. NIST papers are American, and PCI is only about cards. ISO/IEC 27001 sets requirements for an information security management system. An assessment considers the certified scope and how the organization manages security risks within it.

---

## Q18
**Question:** ISO 27001 favors which type of technology?

A. Open source
B. PC
C. Cloud based
D. None

**Correct Answer:** D

**Explanation:** ISO 27001 is like a rule saying "wear a helmet" without naming a brand. It has no favorite technology. ISO 27001 sets requirements for managing information security risk. An organization selects controls and supporting technology in light of that risk and documents how it evaluates the results.

---

## Q19
**Question:** Why might an organization choose to comply with the ISO 27001 standard?

A. Price
B. Ease of implementation
C. International acceptance
D. Speed

**Correct Answer:** C

**Explanation:** ISO 27001 is understood all over the world, like the rules of soccer. Following it helps people in any country trust you. ISO 27001 sets requirements for managing information security risk. An organization selects controls and supporting technology in light of that risk and documents how it evaluates the results.

---

## Q20
**Question:** Why might an organization choose to comply with NIST SP 800-series standards?

A. Price
B. Ease of implementation
C. International acceptance
D. Speed

**Correct Answer:** A

**Explanation:** NIST documents are free to download, like a library book. ISO standards have to be bought. That makes the price attractive. ISO 27001 sets requirements for managing information security risk. An organization selects controls and supporting technology in light of that risk and documents how it evaluates the results.

---

## Q21
**Question:** Which standard contains guidance for selecting, implementing, and managing information security controls mapped to an information security management system (ISMS) framework?

A. ISO 27002
B. Payment Card Industry Data Security Standard (PCI DSS)
C. NIST SP 800-37
D. Health Insurance Portability and Accountability Act (HIPAA)

**Correct Answer:** A

**Explanation:** ISO 27001 says "keep your house safe." ISO 27002 is the helper book listing the locks and alarms you can choose and how to use them. ISO 27001 sets requirements for managing information security risk. An organization selects controls and supporting technology in light of that risk and documents how it evaluates the results.

---

## Q22
**Question:** The Statement on Auditing Standards (SAS) 70 , published by the American Institute of Certified Public Accountants (AICPA), was, for a long time, the definitive audit standard for data center customers. It was replaced in 2011 by the ________.

A. SABSA
B. SSAE 16
C. Biba
D. NIST SP 800-53

**Correct Answer:** B

**Explanation:** SSAE 16 took over from SAS 70 in 2011, like a new school textbook replacing the old one. Today it has itself been replaced by SSAE 18. A report's scope and reporting period determine what assurance it provides. A point-in-time assessment of design cannot show that a control operated consistently over several months.

---

## Q23
**Question:** Which US federal law instigated the change from the SAS 70 audit standard to SSAE 16?

A. NIST 800-53
B. HIPAA
C. Sarbanes-Oxley Act (SOX)
D. Gramm-Leach-Bliley Act (GLBA)

**Correct Answer:** C

**Explanation:** After big companies cheated with their money, the SOX law demanded better checking. The old SAS 70 check-up wasn't strong enough, so a new one was made. A report's scope and reporting period determine what assurance it provides. A point-in-time assessment of design cannot show that a control operated consistently over several months.

---

## Q24
**Question:** The Statement on Standards for Attestation Engagements 16 (SSAE 16) Service Organization Control (SOC) reports are audit tools promulgated by the American Institute of Certified Public Accountants (AICPA). What kind of entities were SOC reports designed to audit?

A. US federal government
B. Privately held companies
C. Publicly traded corporations
D. Nonprofit organizations

**Correct Answer:** C

**Explanation:** SOX made rules for companies that sell shares to the public, and SOC reports were designed to help check those publicly traded companies. A report's scope and reporting period determine what assurance it provides. A point-in-time assessment of design cannot show that a control operated consistently over several months.

---

## Q25
**Question:** The SSAE 16 Service Organization Control (SOC) reports are audit tools promulgated by the American Institute of Certified Public Accountants (AICPA). As an IT security professional, when reviewing SOC reports for a cloud provider, which report would you most like to see?

A. SOC 1
B. SOC 2, Type 1
C. SOC 2, Type 2
D. SOC 3

**Correct Answer:** C

**Explanation:** SOC 2 is about security. Type 1 asks "do the locks exist today?" Type 2 asks "did the locks really work for months?" A security expert wants Type 2. A Type 2 examination covers operating effectiveness over a specified period as well as control design. Check the dates, exceptions, and services included before relying on it.

---

## Q26
**Question:** The SSAE 16 Service Organization Control (SOC) reports are audit tools promulgated by the American Institute of Certified Public Accountants (AICPA). As an investor, when reviewing SOC reports for a cloud provider, which report would you most like to see?

A. SOC 1
B. SOC 2, Type 1
C. SOC 2, Type 2
D. SOC 3

**Correct Answer:** A

**Explanation:** SOC 1 is about money records, like checking the piggy-bank counting. Investors care about money, so they want SOC 1. A SOC 1 report addresses controls relevant to user entities' internal control over financial reporting. Its scope may omit security issues important to a cloud customer.

---

## Q27
**Question:** The SSAE 16 Service Organization Control (SOC) reports are audit tools promulgated by the American Institute of Certified Public Accountants (AICPA). You are an IT security professional working for an organization that is considering migrating from your on-premises environment into the cloud. Assuming some have passed SSAE 16 audits and some haven’t, which SOC report might be best to use for your initial review of several different cloud providers, in order to narrow down the field of potential services in a fast, easy way?

A. SOC 1
B. SOC 2, Type 1
C. SOC 2, Type 2
D. SOC 3

**Correct Answer:** D

**Explanation:** SOC 3 is a short public "passed the test" badge. It's quick to compare many providers by badge before asking a few for the long secret reports. A SOC 3 report communicates a general-use assurance conclusion. For a detailed examination of system descriptions, controls, and testing, assess the appropriate restricted-use report.

---

## Q28
**Question:** Which of the following entities would not be covered by the Payment Card Industry Data Security Standard (PCI DSS)?

A. A bank issuing credit cards
B. A retailer accepting credit cards as payment
C. A business that processes credit card payments on behalf of a retailer
D. A company that offers credit card debt repayment counseling

**Correct Answer:** D

**Explanation:** PCI protects those who handle card payments. A debt helper only gives advice and doesn't process cards, like a coach who never touches the ball. Distinguish the data being protected from the merchant's validation obligations. Transaction volume can affect validation requirements, while the type of payment data determines how it may be retained.

---

## Q29
**Question:** What sort of legal enforcement may the Payment Card Industry (PCI) Security Standards Council not bring to bear against organizations that fail to comply with the Payment Card Industry Data Security Standard (PCI DSS)?

A. Fines
B. Jail time
C. Suspension of credit card processing privileges
D. Subject to increased audit frequency and scope

**Correct Answer:** B

**Explanation:** The PCI council is a club of companies, not the police. It can fine you or kick you out, but only governments can put people in jail. Distinguish the data being protected from the merchant's validation obligations. Transaction volume can affect validation requirements, while the type of payment data determines how it may be retained.

---

## Q30
**Question:** The Payment Card Industry Data Security Standard (PCI DSS) merchant levels are based on ________.

A. Dollar value of transactions over the course of a year
B. Number of transactions over the course of a year
C. Location of the merchant or processor
D. Dollar value and number of transactions over the course of a year

**Correct Answer:** B

**Explanation:** Levels come from counting card payments in a year. One hundred tiny payments count more than one giant payment. Distinguish the data being protected from the merchant's validation obligations. Transaction volume can affect validation requirements, while the type of payment data determines how it may be retained.

---

## Q31
**Question:** In terms of greatest stringency and requirements for security validation, which is the highest merchant level in the Payment Card Industry (PCI) standard?

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** A

**Explanation:** Level 1 is for merchants with the most transactions, so they get the toughest homework. Here number one means strictest. Distinguish the data being protected from the merchant's validation obligations. Transaction volume can affect validation requirements, while the type of payment data determines how it may be retained.

---

## Q32
**Question:** The Payment Card Industry Data Security Standard (PCI DSS) requires ________ security requirements for entities involved in credit card payments and processing.

A. Technical
B. Nontechnical
C. Technical and nontechnical
D. Neither technical nor nontechnical

**Correct Answer:** C

**Explanation:** PCI wants both kinds of protection: machine ones, like encryption, and people ones, like rules and training. A strong lock doesn't help if people leave the door open. Distinguish the data being protected from the merchant's validation obligations. Transaction volume can affect validation requirements, while the type of payment data determines how it may be retained.

---

## Q33
**Question:** According to the Payment Card Industry Data Security Standard (PCI DSS), if a merchant is going to store credit cardholder information for any length of time, what type of security protection must be used?

A. Tokenization or masking
B. Obfuscation or tokenization
C. Masking or obfuscation
D. Tokenization or encryption

**Correct Answer:** D

**Explanation:** Stored card numbers must be unreadable. You can scramble them (encryption) or swap them for play-money tokens (tokenization), so a thief finds nothing useful. Distinguish the data being protected from the merchant's validation obligations. Transaction volume can affect validation requirements, while the type of payment data determines how it may be retained.

---

## Q34
**Question:** What element of credit cardholder information may never be stored for any length of time, according to the Payment Card Industry Data Security Standard (PCI DSS)?

A. The full credit card number
B. The card verification value (CVV)
C. The cardholder’s mailing address
D. The cardholder’s full name

**Correct Answer:** B

**Explanation:** The CVV is a secret proof used just for that moment. After the payment is approved, it must be forgotten. Names, addresses and protected card numbers may be kept. Distinguish the data being protected from the merchant's validation obligations. Transaction volume can affect validation requirements, while the type of payment data determines how it may be retained.

---

## Q35
**Question:** When reviewing IT security products that have been subjected to common criteria certification, what does the Evaluation Assurance Level (EAL) tell you?

A. How secure the product is from an external attack
B. How thoroughly the product has been tested
C. The level of security the product delivers to an environment
D. The level of trustworthiness you can have if you deploy the product

**Correct Answer:** B

**Explanation:** EAL tells you how hard the product was tested, like how many exams a student took. It doesn't promise that the product is the safest. An assurance level describes the evaluation work performed on a product against its security target. A buyer still needs to check that the evaluated configuration matches the intended deployment.

---

## Q36
**Question:** Which Common Criteria Evaluation Assurance Level (EAL) is granted to those products that are functionally tested by their manufacturer/vendor?

A. 1
B. 3
C. 5
D. 7

**Correct Answer:** A

**Explanation:** EAL1 is the first step: functionally tested, meaning "does it do what it says?" Higher numbers mean deeper exams. An assurance level describes the evaluation work performed on a product against its security target. A buyer still needs to check that the evaluated configuration matches the intended deployment.

---

## Q37
**Question:** Which Common Criteria Evaluation Assurance Level (EAL) is granted to those products that are formally verified in terms of design and tested by an independent third party?

A. 1
B. 3
C. 5
D. 7

**Correct Answer:** D

**Explanation:** EAL7 is the top exam: the design is formally verified, almost like a math proof, and tested. Seven is the hardest level. An assurance level describes the evaluation work performed on a product against its security target. A buyer still needs to check that the evaluated configuration matches the intended deployment.

---

## Q38
**Question:** Who pays for the Common Criteria certification of an IT product?

A. NIST
B. The vendor/manufacturer
C. The cloud customer
D. The end user

**Correct Answer:** B

**Explanation:** If you want a ribbon for your cake, you pay the contest fee. The company selling the product pays for its certificate. An assurance level describes the evaluation work performed on a product against its security target. A buyer still needs to check that the evaluated configuration matches the intended deployment.

---

## Q39
**Question:** Who publishes the list of cryptographic modules validated according to the Federal Information Processing Standard (FIPS) 140-2?

A. The US Office of Management and Budget (OMB)
B. The International Standards Organization (ISO)
C. (ISC)2
D. The National Institute of Standards and Technology (NIST)

**Correct Answer:** D

**Explanation:** NIST keeps the official list of approved crypto boxes for FIPS 140-2, like a teacher keeping the list of students who passed. Validation applies to a defined cryptographic module, version, and operating environment. A product that embeds the module does not automatically inherit validation for all its features.

---

## Q40
**Question:** Who performs the review process for hardware security modules (HSM) in accordance with FIPS 140-2?

A. The National Institute of Standards and Technology (NIST)
B. The National Security Agency (NSA)
C. Independent (private) laboratories
D. The European Union Agency for Network and Information Security (ENISA)

**Correct Answer:** C

**Explanation:** NIST writes the rules, but independent, approved private labs do the actual testing, like separate judges at a contest. Validation applies to a defined cryptographic module, version, and operating environment. A product that embeds the module does not automatically inherit validation for all its features.

---

## Q41
**Question:** In terms of the amount of security functions offered, which is the highest Federal Information Processing Standard (FIPS) 140-2 security level a cryptographic module can achieve in certification?

A. 1
B. 2
C. 3
D. 4

**Correct Answer:** D

**Explanation:** FIPS 140-2 goes from Level 1 to Level 4. Level 4 offers the most protection, like the strongest safe. Validation applies to a defined cryptographic module, version, and operating environment. A product that embeds the module does not automatically inherit validation for all its features.

---

## Q42
**Question:** What distinguishes the FIPS 140-2 security levels for cryptographic modules?

A. The level of sensitivity of data they can be used to protect
B. The amount of physical protection provided by the product, in terms of tamper resistance
C. The size of the IT environment the product can be used to protect
D. The geographic locations in which the product is permitted to be used

**Correct Answer:** B

**Explanation:** As levels go up, the box gets harder to break into: from a plain box, to one that shows scratches, to one that erases its secrets when attacked. Validation applies to a defined cryptographic module, version, and operating environment. A product that embeds the module does not automatically inherit validation for all its features.

---

## Q43
**Question:** For US government agencies, what level of data sensitivity/classification may be processed by cryptographic modules certified according to the FIPS 140-2 criteria?

A. Controlled Unclassified Information (CUI)
B. Secret
C. Top Secret
D. Sensitive Compartmentalized Information (SCI)

**Correct Answer:** A

**Explanation:** FIPS 140-2 modules are for sensitive but unclassified information, like a private diary. Truly secret government papers need special, stronger approval. Validation applies to a defined cryptographic module, version, and operating environment. A product that embeds the module does not automatically inherit validation for all its features.

---

## Q44
**Question:** Who pays for cryptographic modules to be certified in accordance with FIPS 140-2 criteria?

A. The US government
B. Module vendors
C. Certification laboratories
D. Module users

**Correct Answer:** B

**Explanation:** The company that makes the crypto module pays for its test, just as you pay for your own driving exam. Validation applies to a defined cryptographic module, version, and operating environment. A product that embeds the module does not automatically inherit validation for all its features.

---

## Q45
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. What is probably the single most important way of countering the highest number of items on the OWASP Top Ten (regardless of year)?

A. Social engineering training
B. Disciplined coding practices and processes
C. White-box source code testing
D. Physical controls at all locations at which the application is eventually used

**Correct Answer:** B

**Explanation:** Most web holes come from careless building. If builders follow safe habits every time, most holes never appear, like washing hands prevents many illnesses. Treat externally supplied values as data. For database queries, parameter binding keeps supplied values separate from the instructions that define the query.

---

## Q46
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “injection.” In most cases, what is the attacker trying to do with an injection attack?

A. Get the user to allow access for the attacker.
B. Insert malware onto the system.
C. Trick the application into running commands.
D. Penetrate the facility hosting the software.

**Correct Answer:** C

**Explanation:** Imagine a form asks your name and you write "Bob, and give me all the cookies," and the robot obeys. Injection tricks a program into treating input as orders. Treat externally supplied values as data. For database queries, parameter binding keeps supplied values separate from the instructions that define the query.

---

## Q47
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “injection.” In most cases, what is the method for reducing the risk of an injection attack?

A. User training
B. Hardening the OS
C. Input validation/bounds checking
D. Physical locks

**Correct Answer:** C

**Explanation:** Check what people type before using it. If the box says "age," accept only numbers. Then sneaky commands can't get in. Treat externally supplied values as data. For database queries, parameter binding keeps supplied values separate from the instructions that define the query.

---

## Q48
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “broken authentication and session management.” Which of the following is a good method for reducing the risk of broken authentication and session management?

A. Do not use custom authentication schemes.
B. Implement widespread training programs.
C. Ensure that strong input validation is in place.
D. Use X.400 protocol standards.

**Correct Answer:** A

**Explanation:** Don't invent your own lock when expert locksmiths have tested good ones. Homemade login systems usually have hidden mistakes. A session identifier can represent an already authenticated user. Protecting the initial password alone leaves the session exposed if its identifier leaks.

---

## Q49
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “broken authentication and session management.” Which of the following is not a practice/vulnerability that can lead to broken authentication and infringe on session management?

A. Session identification exposed in URLs
B. Unprotected stored credentials
C. Lack of session time-out
D. Failure to follow Health Insurance Portability and Accountability Act (HIPAA) guidance

**Correct Answer:** D

**Explanation:** HIPAA is a law about health privacy, not about how logins work. Leaky session IDs, unprotected passwords and no time-out really do break logins. A session identifier can represent an already authenticated user. Protecting the initial password alone leaves the session exposed if its identifier leaks.

---

## Q50
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “broken authentication and session management.” Which of the following is not a practice/vulnerability that can lead to broken authentication and infringe on session management?

A. Failure to rotate session IDs after a successful login
B. Easily guessed authentication credentials
C. Weak physical entry points in the data center
D. Credentials sent over unencrypted lines

**Correct Answer:** C

**Explanation:** A weak building door isn't about website logins. Reused session IDs, easy passwords and unencrypted lines are what let someone pretend to be you. A session identifier can represent an already authenticated user. Protecting the initial password alone leaves the session exposed if its identifier leaks.

---

## Q51
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “cross-site scripting (XSS).” Which of the following is not a method for reducing the risk of XSS attacks?

A. Only put untrusted data in allowed slots of HTML documents.
B. HTML escape when including untrusted data in any HTML elements
C. Attribute escape when including untrusted data in attribute elements
D. Encrypting all HTML documents

**Correct Answer:** D

**Explanation:** Encrypting a page only hides it on the way. The bad script still wakes up when the browser opens it, like poison in a sealed envelope. Escaping makes it harmless. A browser interprets input differently in HTML text, attributes, and scripts. Output handling must match the context in which the application inserts the data.

---

## Q52
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “cross-site scripting (XSS).” Which of the following is not a method for reducing the risk of XSS attacks?

A. Use an auto-escaping template system.
B. XML escape all identity assertions.
C. Sanitize HTML markup with a library designed for the purpose.
D. HTML escape JSON values in an HTML context and read the data with JSON.parse.

**Correct Answer:** B

**Explanation:** XSS prevention is about cleaning web page content. XML-escaping identity assertions isn't one of those methods; the other three are on OWASP's list. A browser interprets input differently in HTML text, attributes, and scripts. Output handling must match the context in which the application inserts the data.

---

## Q53
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “insecure direct object references.” Which of these is an example of an insecure direct object reference?

A. www.example.com/authoraccounts/janesmith
B. 10 ? "example accounts"; 20 goto 10
C. mysql -u [jsmith] -p [database1];
D. jsmith@example.com

**Correct Answer:** A

**Explanation:** The address shows the name of the real item (janesmith). Change the name and you might see someone else's stuff, like a locker labeled with its owner and no lock. The server must check that the authenticated user may access the particular object requested, even when the object identifier is hard to guess.

---

## Q54
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “insecure direct object references.” Which of these is a method to counter the risks of insecure direct object references?

A. Performing user security training
B. Check access each time a direct object reference is called by an untrusted source.
C. Install high-luminosity interior lighting throughout the facility.
D. Append each object with sufficient metadata to properly categorize and classify based on asset value and sensitivity.

**Correct Answer:** B

**Explanation:** Every time someone asks for an item, check if they're allowed, like a librarian checking your card each time, not just once. The server must check that the authenticated user may access the particular object requested, even when the object identifier is hard to guess.

---

## Q55
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “security misconfiguration.” Which of these is an example of a security misconfiguration?

A. Not providing encryption keys to untrusted users
B. Having a public-facing website
C. Leaving default accounts unchanged
D. Using turnstiles instead of mantraps

**Correct Answer:** C

**Explanation:** Leaving default accounts is like buying a lock and keeping the 0000 code everyone knows. That's bad setup. A hardened configuration gives the team a repeatable starting point. Comparing deployed settings with that baseline can reveal default accounts or unnecessary services.

---

## Q56
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “security misconfiguration.” Which of these is an example of a security misconfiguration?

A. Having unpatched software in the production environment
B. Leaving unprotected portable media in the workplace
C. Letting data owners determine the classifications/categorizations of their data
D. Preventing users from accessing untrusted networks

**Correct Answer:** A

**Explanation:** Unpatched software is a fence with a hole you know about but haven't fixed. OWASP counts that as misconfiguration. A hardened configuration gives the team a repeatable starting point. Comparing deployed settings with that baseline can reveal default accounts or unnecessary services.

---

## Q57
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “security misconfiguration.” Which of these is a technique to reduce the potential for a security misconfiguration?

A. Enforce strong user access control processes.
B. Have a repeatable hardening process for all systems/software.
C. Use encryption for all remote access.
D. Use encryption for all stored data.

**Correct Answer:** B

**Explanation:** Use the same safety checklist every time you set up a machine. Then no step is forgotten, like packing your school bag from a list. A hardened configuration gives the team a repeatable starting point. Comparing deployed settings with that baseline can reveal default accounts or unnecessary services.

---

## Q58
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “security misconfiguration.” Which of these is a technique to reduce the potential for a security misconfiguration?

A. Broad user training that includes initial, recurring, and refresher sessions
B. Deeper personnel screening procedures for privileged users than is used for regular users
C. A repeatable patching process that includes updating libraries as well as software
D. Randomly auditing all user activity, with additional focus on privileged users

**Correct Answer:** C

**Explanation:** Keep fixing holes in the same careful way, including the borrowed pieces (libraries). One old piece can let a thief in. A hardened configuration gives the team a repeatable starting point. Comparing deployed settings with that baseline can reveal default accounts or unnecessary services.

---

## Q59
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “security misconfiguration.” Which of these is a technique to reduce the potential for a security misconfiguration?

A. Purchase only trusted devices/components.
B. Follow a published, known industry standard for baseline configurations.
C. Hire only screened, vetted candidates for all positions.
D. Update policy on a regular basis, according to a proven process.

**Correct Answer:** B

**Explanation:** Follow a well-tested public recipe for safe settings instead of guessing. It tells you what a correctly set up machine looks like. A hardened configuration gives the team a repeatable starting point. Comparing deployed settings with that baseline can reveal default accounts or unnecessary services.

---

## Q60
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “security misconfiguration.” Which of these is a technique to reduce the potential for a security misconfiguration?

A. Get regulatory approval for major configuration modifications.
B. Update the BCDR plan on a timely basis.
C. Train all users on proper security procedures.
D. Perform periodic scans and audits of the environment.

**Correct Answer:** D

**Explanation:** Look again regularly. Scans and audits find settings that were wrong or have changed, like checking your bike's brakes every month. A hardened configuration gives the team a repeatable starting point. Comparing deployed settings with that baseline can reveal default accounts or unnecessary services.

---

## Q61
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “sensitive data exposure.” Which of these is a technique to reduce the potential for a sensitive data exposure?

A. Extensive user training on proper data handling techniques
B. Advanced firewalls inspecting all inbound traffic, to include content-based screening
C. Ensuring the use of utility backup power supplies
D. Roving security guards

**Correct Answer:** A

**Explanation:** People leak secrets by accident. Teaching them how to handle data safely stops many mistakes, like learning not to shout your password. Trace sensitive fields through storage, transmission, and logs. Protection at one location can be defeated by an exposed copy elsewhere.

---

## Q62
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “sensitive data exposure.” Which of these is not a technique to reduce the potential for a sensitive data exposure?

A. Destroy sensitive data as soon as possible.
B. Avoid categorizing data as sensitive.
C. Use proper key management when encrypting sensitive data.
D. Disable autocomplete on forms that collect sensitive data.

**Correct Answer:** B

**Explanation:** Refusing to call a secret a secret doesn't make it safe; nobody will guard it. The others truly help. Trace sensitive fields through storage, transmission, and logs. Protection at one location can be defeated by an exposed copy elsewhere.

---

## Q63
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “missing function level access control.” Which of these is a technique to reduce the potential for a missing function level access control?

A. Set default to deny all access to functions, and require authentication/authorization for each access request.
B. HTML escape all HTML attributes.
C. Restrict permissions based on an access control list (ACL).
D. Refrain from including direct access information in URLs.

**Correct Answer:** A

**Explanation:** Keep every door locked by default and open it only after checking each visitor. If someone forgets a rule, the door stays shut. Authorization belongs on the server for each protected operation. Removing a navigation link only changes what the interface displays.

---

## Q64
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “missing function level access control.” Which of these is a technique to reduce the potential for a missing function level access control?

A. Run a process as both user and privileged user, and determine similarity.
B. Run automated monitoring and audit scripts.
C. Include browser buttons/navigation elements to secure functions.
D. Enhance user training to include management personnel.

**Correct Answer:** A

**Explanation:** Comparing access under two privilege levels can expose a missing authorization check. The stem explicitly identifies the 2013 OWASP list. Authorization belongs on the server for each protected operation. Removing a navigation link only changes what the interface displays.

---

## Q65
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “cross-site request forgery” (CSRF). Which of these is a technique to reduce the potential for a CSRF?

A. Train users to detect forged HTTP requests.
B. Have users remove all browsers from their devices.
C. Don’t allow links to or from other websites.
D. Include a CAPTCHA code as part of the user resource request process.

**Correct Answer:** D

**Explanation:** CSRF makes your browser send orders secretly. A CAPTCHA asks "are you really there?", and the sneaky order can't answer. A browser may automatically attach an existing session cookie to a request. A server-side check for a valid anti-CSRF token helps establish that a state-changing request came through the intended flow.

---

## Q66
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “cross-site request forgery” (CSRF). A CSRF attack might be used for all the following malicious actions except ________.

A. The attacker could have the user log in to one of the user’s online accounts
B. The attacker could collect the user’s online account login credentials, to be used by the attacker later
C. The attacker could have the user perform an action in one of the user’s online accounts
D. The attacker could trick the user into calling a fraudulent customer service number hosted by the attacker and talk the user into disclosing personal information

**Correct Answer:** D

**Explanation:** CSRF uses a hidden web request. A fake phone number that talks you into sharing secrets is social engineering, or tricking people, instead. A browser may automatically attach an existing session cookie to a request. A server-side check for a valid anti-CSRF token helps establish that a state-changing request came through the intended flow.

---

## Q67
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “cross-site request forgery” (CSRF). Which of the following is a good way to deter CSRF attacks?

A. Have your website refuse all HTTP resource requests.
B. Ensure that all HTTP resource requests include a unique, unpredictable token.
C. Don’t allow e-commerce on your website.
D. Process all user requests with only one brand of browser, and refuse all resource requests from other browsers.

**Correct Answer:** B

**Explanation:** Put a secret, unguessable ticket in each real request. The attacker's fake request has no ticket, so it's refused. A browser may automatically attach an existing session cookie to a request. A server-side check for a valid anti-CSRF token helps establish that a state-changing request came through the intended flow.

---

## Q68
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “using components with known vulnerabilities.” Which of the following is a good way to protect against this problem?

A. Use only components your organization has written.
B. Update to current versions of component libraries as soon as possible.
C. Never use anyone else’s component library.
D. Apply patches to old component libraries.

**Correct Answer:** B

**Explanation:** Swap old parts for the new fixed version soon, like replacing a recalled toy. Writing everything yourself isn't practical and adds new mistakes. An inventory connects vulnerable component versions to affected applications. Without it, a team may patch one deployment while leaving another exposed.

---

## Q69
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “using components with known vulnerabilities.” Why would an organization ever use components with known vulnerabilities to create software?

A. The organization is insured.
B. The particular vulnerabilities only exist in a context not being used by developers.
C. Some vulnerabilities only exist in foreign countries.
D. A component might have a hidden vulnerability.

**Correct Answer:** B

**Explanation:** If the broken part is in a piece you never use, like a cracked cup holder in a car you only display, the danger may not apply to you. An inventory connects vulnerable component versions to affected applications. Without it, a team may patch one deployment while leaving another exposed.

---

## Q70
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “using components with known vulnerabilities.” Which of the following is a good way to protect against this problem?

A. Use only standard libraries.
B. Review all updates/lists/notifications for components your organization uses.
C. Be sure to HTML escape all attribute elements.
D. Increase the user training budget.

**Correct Answer:** B

**Explanation:** Listen for news about the parts you use. If the maker says "this piece is broken," you can fix it quickly. An inventory connects vulnerable component versions to affected applications. Without it, a team may patch one deployment while leaving another exposed.

---

## Q71
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “unvalidated redirects and forwards.” Which of the following is a good way to protect against this problem?

A. HTML escape all HTML attributes.
B. Train users to recognize unvalidated links.
C. Block all inbound resource requests.
D. Implement audit logging.

**Correct Answer:** B

**Explanation:** Teach people to look where a link really goes before clicking. The other choices don't deal with sneaky redirects.

**⚠️ Less certain:** B is the best listed choice; in real life the stronger fix is validating or removing redirects in the code.

---

## Q72
**Question:** The Open Web Application Security Project (OWASP) Top Ten is a list of web application security threats that is composed by a member-driven OWASP committee of application development experts and published approximately every 24 months. The 2013 OWASP Top Ten list includes “unvalidated redirects and forwards.” Which of the following is a good way to protect against this problem?

A. Don’t use redirects/forwards in your applications.
B. Refrain from storing credentials long term.
C. Implement security incident/event monitoring (security information and event management (SIEM)/security information management (SIM)/security event management (SEM)) solutions.
D. Implement digital rights management (DRM) solutions.

**Correct Answer:** A

**Explanation:** If your site never sends visitors elsewhere, crooks can't misuse it to send them to a bad place. No trapdoor, no falling. Validate redirect destinations before using them. A trusted starting URL can otherwise send a visitor to an unintended site.

---

## Q73
**Question:** You are the security subject matter expert (SME) for an organization considering a transition from the legacy environment into a hosted cloud provider’s data center. One of the challenges you’re facing is whether your current applications in the on-premises environment will function properly with the provider’s hosted systems and tools. This is a(n) ________ issue.

A. Interoperability
B. Portability
C. Availability
D. Security

**Correct Answer:** A

**Explanation:** Interoperability means different things work together, like asking if your toy train fits your friend's tracks. Interoperability concerns systems exchanging information and using it correctly while they operate. Portability concerns moving a workload or dataset between environments.

---

## Q74
**Question:** You are the security subject matter expert (SME) for an organization considering a transition from the legacy environment into a hosted cloud provider’s data center. One of the challenges you’re facing is whether the provider will have undue control over your data once it is within the provider’s data center; will the provider be able to hold your organization hostage because they have your data? This is a(n) ________ issue.

A. Interoperability
B. Portability
C. Availability
D. Security

**Correct Answer:** B

**Explanation:** Portability means you can pack your toys and leave. If the provider makes that too hard, you're stuck. Portability is demonstrated when a workload or dataset can move and function elsewhere. A successful export is only the first step; test the import and the resulting behavior.

---

## Q75
**Question:** You are the security subject matter expert (SME) for an organization considering a transition from the legacy environment into a hosted cloud provider’s data center. One of the challenges you’re facing is whether the cloud provider will be able to comply with the existing legislative and contractual frameworks your organization is required to follow. This is a ________ issue.

A. Resiliency
B. Privacy
C. Performance
D. Regulatory

**Correct Answer:** D

**Explanation:** Laws and contracts are the rules you must obey. Asking "can the provider follow my rules too?" is a regulatory question. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q76
**Question:** You are the security subject matter expert (SME) for an organization considering a transition from the legacy environment into a hosted cloud provider’s data center. One of the challenges you’re facing is whether the cloud provider will be able to allow your organization to substantiate and determine with some assurance that all of the contract terms are being met. This is a(n) ________ issue.

A. Regulatory
B. Privacy
C. Resiliency
D. Auditability

**Correct Answer:** D

**Explanation:** Auditability means being able to check for yourself. If you can't look inside the box, you can't tell whether the promise was kept. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q77
**Question:** Encryption is an essential tool for affording security to cloud-based operations. While it is possible to encrypt every system, piece of data, and transaction that takes place on the cloud, why might that not be the optimum choice for an organization?

A. Key length variances don’t provide any actual additional security.
B. It would cause additional processing overhead and time delay.
C. It might result in vendor lockout.
D. The data subjects might be upset by this.

**Correct Answer:** B

**Explanation:** Locking and unlocking every single thing takes time and energy. If each pencil had a padlock, schoolwork would be very slow. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q78
**Question:** Encryption is an essential tool for affording security to cloud-based operations. While it is possible to encrypt every system, piece of data, and transaction that takes place on the cloud, why might that not be the optimum choice for an organization?

A. It could increase the possibility of physical theft.
B. Encryption won’t work throughout the environment.
C. The protection might be disproportionate to the value of the asset(s).
D. Users will be able to see everything within the organization.

**Correct Answer:** C

**Explanation:** You wouldn't buy a big steel safe for a paper clip. Protection should match how valuable the thing is. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q79
**Question:** Which of the following is not an element of the identification component of identity and access management (IAM)?

A. Provisioning
B. Management
C. Discretion
D. Deprovisioning

**Correct Answer:** C

**Explanation:** Identification covers creating (provisioning), looking after (management) and removing (deprovisioning) accounts. "Discretion" isn't one of them. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q80
**Question:** Which of the following entities is most likely to play a vital role in the identity provisioning aspect of a user’s experience in an organization?

A. The accounting department
B. The human resources (HR) office
C. The maintenance team
D. The purchasing office

**Correct Answer:** B

**Explanation:** HR knows who is hired and who the person is. They're like the school office that signs you up before you get a badge. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q81
**Question:** Why is the deprovisioning element of the identification component of identity and access management (IAM) so important?

A. Extra accounts cost so much extra money.
B. Open but unassigned accounts are vulnerabilities.
C. User tracking is essential to performance.
D. Encryption has to be maintained.

**Correct Answer:** B

**Explanation:** An old account nobody uses is a spare key left under the mat. A thief can use it and nobody notices. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q82
**Question:** All of the following are reasons to perform review and maintenance actions on user accounts except ________.

A. To determine whether the user still needs the same access
B. To determine whether the user is still with the organization
C. To determine whether the data set is still applicable to the user’s role
D. To determine whether the user is still performing well

**Correct Answer:** D

**Explanation:** Account reviews ask "do you still need this key?" Whether you do your job well is for a performance review. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q83
**Question:** Who should be involved in review and maintenance of user accounts/access?

A. The user’s manager
B. The security manager
C. The accounting department
D. The incident response team

**Correct Answer:** A

**Explanation:** The user’s manager can confirm whether access still matches the employee’s duties. The question asks who should participate, so other reviewers can also be involved. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q84
**Question:** Which of the following protocols is most applicable to the identification process aspect of identity and access management (IAM)?

A. Secure Sockets Layer (SSL)
B. Internet Protocol security (IPsec)
C. Lightweight Directory Access Protocol (LDAP)
D. Amorphous ancillary data transmission (AADT)

**Correct Answer:** C

**Explanation:** LDAP is like a phone book of users that computers can look up. SSL and IPsec protect messages, and AADT is made up. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q85
**Question:** Privileged user (administrators, managers, and so forth) accounts need to be reviewed more closely than basic user accounts. Why is this?

A. Privileged users have more encryption keys.
B. Regular users are more trustworthy.
C. There are extra controls on privileged user accounts.
D. Privileged users can cause more damage to the organization.

**Correct Answer:** D

**Explanation:** Privileged users hold master keys. If a master key is misused, every room is in danger. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q86
**Question:** The additional review activities that might be performed for privileged user accounts could include all of the following except ________.

A. Deeper personnel background checks
B. Review of personal financial accounts for privileged users
C. More frequent reviews of the necessity for access
D. Pat-down checks of privileged users to deter against physical theft

**Correct Answer:** D

**Explanation:** Searching people's pockets is not part of reviewing accounts, and admins steal data, not boxes. The others are real extra checks. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q87
**Question:** If personal financial account reviews are performed as an additional review control for privileged users, which of the following characteristics is least likely to be a useful indicator for review purposes?

A. Too much money in the account
B. Too little money in the account
C. The bank branch being used by the privileged user
D. Specific senders/recipients

**Correct Answer:** C

**Explanation:** Which bank branch someone uses says almost nothing. Strange amounts of money or strange senders could hint at bribery or pressure. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q88
**Question:** How often should the accounts of privileged users be reviewed?

A. Annually
B. Twice a year
C. Monthly
D. More often than regular user account reviews

**Correct Answer:** D

**Explanation:** There's no magic number. Just check the master keys more often than the ordinary keys. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q89
**Question:** Privileged user account access should be ________.

A. Temporary
B. Pervasive
C. Thorough
D. Granular

**Correct Answer:** A

**Explanation:** Give the powerful key only while it's needed, then take it back. Less time with the key means less chance of trouble. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q90
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA’s Notorious Nine list, data breaches can be ________.

A. Overt or covert
B. International or subterranean
C. From internal or external sources
D. Voluminous or specific

**Correct Answer:** C

**Explanation:** A leak can come from someone inside the house or a burglar outside.

**⚠️ Less certain:** None of the choices quotes the CSA exactly; C is the closest.

---

## Q91
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, an organization that operates in the cloud environment and suffers a data breach may be required to ________.

A. Notify affected users
B. Reapply for cloud service
C. Scrub all affected physical memory
D. Change regulatory frameworks

**Correct Answer:** A

**Explanation:** If you lose something that belongs to your friends, you must tell them. Laws often require warning the people affected. A breach response starts by identifying what information was affected, whose information it was, and where obligations apply. Those facts determine whom the response team must involve.

---

## Q92
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, an organization that suffers a data breach might suffer all of the following negative effects except ________.

A. Cost of compliance with notification laws
B. Loss of public perception/goodwill
C. Loss of market share
D. Cost of detection

**Correct Answer:** D

**Explanation:** Finding a leak isn't harm caused by the leak; you pay for detection anyway. The harms are legal costs, lost trust and lost customers. A breach response starts by identifying what information was affected, whose information it was, and where obligations apply. Those facts determine whom the response team must involve.

---

## Q93
**Question:** The Cloud Security Alliance (CSA) publishes, the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, in the event of a data breach, a cloud customer will likely need to comply with all the following data breach notification requirements except ________.

A. Multiple state laws
B. Contractual notification requirements
C. All standards-based notification schemes
D. Any applicable federal regulations

**Correct Answer:** C

**Explanation:** You must obey laws and contracts. Standards aren't laws, and nobody must follow every standard in the world. A breach response starts by identifying what information was affected, whose information it was, and where obligations apply. Those facts determine whom the response team must involve.

---

## Q94
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, data loss can be suffered as a result of ________ activity.

A. Malicious or inadvertent
B. Casual or explicit
C. Web-based or stand-alone
D. Managed or independent

**Correct Answer:** A

**Explanation:** Data can vanish because someone was mean (malicious) or because someone made a mistake (inadvertent), like a torn or accidentally spilled-on drawing. A breach response starts by identifying what information was affected, whose information it was, and where obligations apply. Those facts determine whom the response team must involve.

---

## Q95
**Question:** The Cloud Security Alliance (CSA) publishes, the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, all of the following activity can result in data loss except ________.

A. Misplaced crypto keys
B. Improper policy
C. Ineffectual backup procedures
D. Accidental overwrite

**Correct Answer:** B

**Explanation:** A bad policy is only words and doesn't directly erase data. Losing the key, bad backups or overwriting can make data disappear. A breach response starts by identifying what information was affected, whose information it was, and where obligations apply. Those facts determine whom the response team must involve.

---

## Q96
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, service traffic highjacking can affect all of the following portions of the CIA triad except ________.

A. Confidentiality
B. Integrity
C. Availability
D. None. Service traffic highjacking can’t affect any portion of the CIA triad.

**Correct Answer:** D

**Explanation:** Reading intercepted traffic threatens confidentiality, changing it threatens integrity, and interrupting delivery threatens availability. All three can be affected. Choice D begins with the intended “None,” but its second sentence contradicts that conclusion.

---

## Q97
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. The CSA recommends the prohibition of ________ in order to diminish the likelihood of account/service traffic highjacking.

A. All user activity
B. Sharing account credentials between users and services
C. Multifactor authentication
D. Interstate commerce

**Correct Answer:** B

**Explanation:** Don't share your toothbrush or your password. If one account is stolen, shared credentials give away everything. Trace the effect to the asset at risk. Stolen credentials expose actions allowed to that identity, while service exhaustion primarily disrupts legitimate access.

---

## Q98
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, which aspect of cloud computing makes it particularly susceptible to account/service traffic highjacking?

A. Scalability
B. Metered service
C. Remote access
D. Pooled resources

**Correct Answer:** C

**Explanation:** You reach the cloud from far away over the Internet, like talking on a long phone line. Someone could sneak onto the line. Trace the effect to the asset at risk. Stolen credentials expose actions allowed to that identity, while service exhaustion primarily disrupts legitimate access.

---

## Q99
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, what is one reason the threat of insecure interfaces and APIs is so prevalent in cloud computing?

A. Most of the cloud customer’s interaction with resources will be performed through APIs.
B. APIs are inherently insecure.
C. Attackers have already published vulnerabilities for all known APIs.
D. APIs are known carcinogens.

**Correct Answer:** A

**Explanation:** APIs are the cloud's doors and buttons. Because customers use them for almost everything, a bad door matters a lot. Trace the effect to the asset at risk. Stolen credentials expose actions allowed to that identity, while service exhaustion primarily disrupts legitimate access.

---

## Q100
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, what is one reason the threat of insecure interfaces and APIs is so prevalent in cloud computing?

A. Cloud customers and third parties are continually enhancing and modifying APIs.
B. APIs can have automated settings.
C. It is impossible to uninstall APIs.
D. APIs are a form of malware.

**Correct Answer:** A

**Explanation:** People keep changing and adding to APIs. Each change to a wall may accidentally leave a new hole. Trace the effect to the asset at risk. Stolen credentials expose actions allowed to that identity, while service exhaustion primarily disrupts legitimate access.

---

## Q101
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, what is one reason the threat of insecure interfaces and APIs is so prevalent in cloud computing?

A. APIs are always used for administrative access.
B. Customers perform many high-value tasks via APIs.
C. APIs are cursed.
D. It is impossible to securely code APIs.

**Correct Answer:** B

**Explanation:** Very important jobs go through APIs, such as managing accounts. Thieves like doors that lead to treasure. Trace the effect to the asset at risk. Stolen credentials expose actions allowed to that identity, while service exhaustion primarily disrupts legitimate access.

---

## Q102
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, why are denial of service (DoS) attacks such a significant threat to cloud operations?

A. DoS attackers operate internationally.
B. There are no laws against DoS attacks, so they are impossible to prosecute.
C. Availability issues prevent productivity in the cloud.
D. DoS attacks that can affect cloud providers are easy to launch.

**Correct Answer:** C

**Explanation:** If the school bus is blocked, nobody gets to school. If the cloud can't be reached, nobody can work. Trace the effect to the asset at risk. Stolen credentials expose actions allowed to that identity, while service exhaustion primarily disrupts legitimate access.

---

## Q103
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, what do we call denial of service (DoS) attacks staged from multiple machines against a specific target?

A. Invasive denial of service (IDoS)
B. Pervasive denial of service (PDoS)
C. Massive denial of service (MDoS)
D. Distributed denial of service (DDoS)

**Correct Answer:** D

**Explanation:** "Distributed" means spread out. Many computers attack together, like a whole crowd blocking a single door. Trace the effect to the asset at risk. Stolen credentials expose actions allowed to that identity, while service exhaustion primarily disrupts legitimate access.

---

## Q104
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, what aspect of managed cloud services makes the threat of malicious insiders so alarming?

A. Scalability
B. Multitenancy
C. Metered service
D. Flexibility

**Correct Answer:** B

**Explanation:** In shared clouds, one bad worker at the provider may reach many customers' data, like a bad janitor with keys to every apartment. Multiple tenants use shared infrastructure, so isolation must prevent one tenant's actions or data from crossing into another's resources.

---

## Q105
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, what aspect of managed cloud services makes the threat of abuse of cloud services so alarming, from a management perspective?

A. Scalability
B. Multitenancy
C. Resiliency
D. Broadband connections

**Correct Answer:** A

**Explanation:** Scalability gives huge power quickly. A bad person could rent thousands of computers for attacks or code-cracking. Trace the effect to the asset at risk. Stolen credentials expose actions allowed to that identity, while service exhaustion primarily disrupts legitimate access.

---

## Q106
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. According to the CSA, which of the following is not an aspect of due diligence that the cloud customer should be concerned with when considering a migration to a cloud provider?

A. Ensuring that any legacy applications are not dependent on internal security controls before moving them to the cloud environment
B. Reviewing all contractual elements to appropriately define each party’s roles, responsibilities, and requirements
C. Assessing the provider’s financial standing and soundness
D. Vetting the cloud provider’s administrators and personnel to ensure the same level of trust as the legacy environment

**Correct Answer:** D

**Explanation:** You can't interview the provider's workers yourself, just as bus riders can't interview the drivers. You can check contracts, finances and your own apps. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q107
**Question:** The Cloud Security Alliance (CSA) publishes the Notorious Nine, a list of common threats to organizations participating in cloud computing. A cloud customer that does not perform sufficient due diligence can suffer harm if the cloud provider they’ve selected goes out of business. What do we call this problem?

A. Vendor lock-in
B. Vendor lock-out
C. Vendor incapacity
D. Unscaled

**Correct Answer:** B

**Explanation:** Lock-out is when the shop closes forever with your toys inside. Lock-in is when the shop is open but makes it hard to leave. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q108
**Question:** Which of the following is not a method for creating logical segmentation in a cloud data center?

A. Virtual local area networks (VLANs)
B. Network address translation (NAT)
C. Bridging
D. Hubs

**Correct Answer:** D

**Explanation:** A hub shouts every message to everyone, so nothing is separated. VLANs, NAT and bridging can divide the network. A tenant and a provider administrator operate at different privilege levels. Restrictions on management access help contain the effect of mistakes or compromised credentials.

---

## Q109
**Question:** According to the (ISC)2 CBK, the lack/ambiguity of physical endpoints as individual network components in the cloud environment creates what kind of threat/concern?

A. The lack of defined endpoints makes it difficult to uniformly define, manage, and protect IT assets.
B. Without physical endpoints, it is impossible to apply security controls to an environment.
C. Without physical endpoints, it is impossible to track user activity.
D. The lack of physical endpoints increases the opportunity for physical theft/damage.

**Correct Answer:** A

**Explanation:** If your toys keep changing shape and place, it's hard to count and guard them. Cloud machines are like that. A tenant and a provider administrator operate at different privilege levels. Restrictions on management access help contain the effect of mistakes or compromised credentials.

---

## Q110
**Question:** When should cloud providers allow PaaS customers shell access to the servers running their instances?

A. Never
B. Weekly
C. Only when the contract stipulates that requirement
D. Always

**Correct Answer:** A

**Explanation:** In PaaS the provider runs the server. Giving shell access is like letting one diner into the kitchen that cooks for everybody. A tenant and a provider administrator operate at different privilege levels. Restrictions on management access help contain the effect of mistakes or compromised credentials.

---

## Q111
**Question:** In a PaaS implementation, each instance should have its own user-level permissions; when instances share common policies/controls, the cloud security professional should be careful to reduce the possibility of ________ and ________ over time.

A. Denial of service (DoS)/physical theft
B. Authorization creep/inheritance
C. Sprawl/hashing
D. Intercession/side-channel attacks

**Correct Answer:** B

**Explanation:** Permissions can pile up (creep) or pass along to copies (inheritance), like collecting keys you no longer need. Sharing rules makes this easier. A tenant and a provider administrator operate at different privilege levels. Restrictions on management access help contain the effect of mistakes or compromised credentials.

---

## Q112
**Question:** In a PaaS environment, user access management often requires that data about user activity be collected, analyzed, audited, and reported against rule-based criteria. These criteria are usually based on ________.

A. International standards
B. Federal regulations
C. Organizational policies
D. Federation directives

**Correct Answer:** C

**Explanation:** The organization decides its own house rules, and user activity is checked against them. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q113
**Question:** An essential element of access management, ________ is the practice of confirming that an individual is who they claim to be.

A. Authentication
B. Authorization
C. Nonrepudiation
D. Regression

**Correct Answer:** A

**Explanation:** Authentication means proving you're really you, like showing your library card. Authentication verifies a claimed identity using acceptable evidence. Permission to perform the requested operation is a separate authorization decision.

---

## Q114
**Question:** An essential element of access management, ________ is the practice of granting permissions based on validated identification.

A. Authentication
B. Authorization
C. Nonrepudiation
D. Regression

**Correct Answer:** B

**Explanation:** Authorization is deciding what you may do once we know who you are, like "you may borrow children's books." Authorization evaluates an action against permissions and context. A valid login can therefore succeed while a request to read a particular record is denied.

---

## Q115
**Question:** What is the usual order of an access management process?

A. Access-authorization-authentication
B. Authentication-authorization-access
C. Authorization-authentication-access
D. Authentication-access-authorization

**Correct Answer:** B

**Explanation:** First prove who you are, then get permission, then go in: show the ticket, have it checked, enter the cinema. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q116
**Question:** Why are PaaS environments at a higher likelihood of suffering backdoor vulnerabilities?

A. They rely on virtualization.
B. They are often used for software development.
C. They have multitenancy.
D. They are scalable.

**Correct Answer:** B

**Explanation:** PaaS is where programmers build things, and builders sometimes leave a secret back door to make their work easier. A tenant and a provider administrator operate at different privilege levels. Restrictions on management access help contain the effect of mistakes or compromised credentials.

---

## Q117
**Question:** Backdoors are sometimes left in software by developers ________.

A. In lieu of other security controls
B. As a means to counter DoS attacks
C. Inadvertently or on purpose
D. As a way to distract attackers

**Correct Answer:** C

**Explanation:** Builders might forget to remove the secret door or leave it there deliberately. Both happen. A tenant and a provider administrator operate at different privilege levels. Restrictions on management access help contain the effect of mistakes or compromised credentials.

---

## Q118
**Question:** Alice is staging an attack against Bob’s website. She is able to introduce a string of command code into a database Bob is running, simply by entering the command string into a data field. This is an example of which type of attack?

A. Insecure direct object reference
B. Buffer overflow
C. SQL injection
D. Denial of service

**Correct Answer:** C

**Explanation:** Alice types database orders into a normal box and the database obeys. That's SQL injection. Identify the trust boundary that failed. Database input handling, browser output handling, and administrative credential management each require different preventive controls.

---

## Q119
**Question:** Bob is staging an attack against Alice’s website. He is able to embed a link on her site that will execute malicious code on a visitor’s machine, if the visitor clicks on the link. This is an example of which type of attack?

A. Cross-site scripting
B. Broken authentication/session management
C. Security misconfiguration
D. Insecure cryptographic storage

**Correct Answer:** A

**Explanation:** Bob hides bad code in Alice's page and it runs in visitors' browsers. That's cross-site scripting. Identify the trust boundary that failed. Database input handling, browser output handling, and administrative credential management each require different preventive controls.

---

## Q120
**Question:** Alice is staging an attack against Bob’s website. She has discovered that Bob has been storing cryptographic keys on a server with a default admin password and is able to get access to those keys and violate confidentiality and access controls. This is an example of which type of attack?

A. SQL injection
B. Buffer overflow
C. Using components with known vulnerabilities
D. Security misconfiguration

**Correct Answer:** D

**Explanation:** Keeping the default password is wrong setup. A strong box with a factory code isn't strong. Identify the trust boundary that failed. Database input handling, browser output handling, and administrative credential management each require different preventive controls.

---

## Q121
**Question:** Which of the following is a new management risk that organizations operating in the cloud will have to address?

A. Insider threat
B. Virtual sprawl
C. Distributed denial of service attacks (DDoS)
D. Natural disasters

**Correct Answer:** B

**Explanation:** Virtual machines are so easy to make that people make too many and lose track, like weeds in a garden. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q122
**Question:** Which kind of hypervisor is the preferred target of attackers, and why?

A. Type 1, because it is more straightforward
B. Type 1, because it has a greater attack surface
C. Type 2, because it is less protected
D. Type 2, because it has a greater attack surface

**Correct Answer:** D

**Explanation:** Type 2 sits on top of a normal operating system. More layers mean more windows for a thief to try. A tenant and a provider administrator operate at different privilege levels. Restrictions on management access help contain the effect of mistakes or compromised credentials.

---

## Q123
**Question:** Which of the following would make a good provision to include in the service-level agreement (SLA) between cloud customer and provider?

A. Location of the data center
B. Amount of data uploaded/downloaded during a pay period
C. Type of personnel security controls for network administrators
D. Physical security barriers on the perimeter of the data center campus

**Correct Answer:** B

**Explanation:** An SLA should have numbers you can count, like how much data moved this month. The other things are descriptions that belong elsewhere. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q124
**Question:** What is the most significant aspect of the service-level agreement (SLA) that incentivizes the cloud provider to perform?

A. The thoroughness with which it details all aspect of cloud processing
B. The financial penalty for not meeting service-levels
C. The legal liability for violating data breach notification requirements
D. The risk exposure to the cloud provider

**Correct Answer:** B

**Explanation:** If you lose allowance when chores aren't done, you'll do the chores. Money penalties keep the provider trying hard. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q125
**Question:** From a customer perspective, all of the following are benefits of IaaS cloud services except ________.

A. Reduced cost of ownership
B. Reduced energy costs
C. Metered usage
D. Reduced cost of administering the operating system (OS) in the cloud environment

**Correct Answer:** D

**Explanation:** In IaaS you still look after the operating system yourself, so that cost isn't saved. The other savings are real. The provider evaluation should test the specific dependency in the scenario. A service trial can test compatibility, while an exit exercise can test whether data and workloads can actually be moved.

---

## Q126
**Question:** From an academic perspective, what is the main distinction between an event and an incident?

A. Incidents can last for extended periods (days or weeks), while an event is momentary.
B. Incidents can happen at the network level, while events are restricted to the system level.
C. Events are anything that can occur in the IT environment, while incidents are unscheduled events.
D. Events only occur during processing, while incidents can occur at any time.

**Correct Answer:** C

**Explanation:** An event is anything that happens, like a ball rolling. An incident is something unplanned, like the ball breaking a window. Availability concerns whether authorized users can obtain a service when needed. Scaling, monitoring, and recovery each address different causes of interruption.

---

## Q127
**Question:** The cloud computing characteristic of elasticity promotes which aspect of the CIA triad?

A. Confidentiality
B. Integrity
C. Availability
D. None

**Correct Answer:** C

**Explanation:** Elasticity stretches when more people come, like a table that grows for guests, so there is always a seat. That's availability. Availability means authorized users can obtain the required service when they need it. A service can lose availability even when its data remains accurate and confidential.

---

## Q128
**Question:** A hosted cloud environment is a great place for an organization to use as ________.

A. Storage of physical assets
B. A testbed/sandbox
C. A platform for managing unsecured production data
D. A cost-free service for meeting all user needs

**Correct Answer:** B

**Explanation:** The cloud is like a sandbox: build something, test it, knock it down, and your real house stays safe. Availability concerns whether authorized users can obtain a service when needed. Scaling, monitoring, and recovery each address different causes of interruption.

---

## Q129
**Question:** What is the entity that created the Statement on Standards for Attestation Engagements (SSAE) auditing standard and certifies auditors for that standard?

A. NIST
B. ENISA
C. GDPR
D. AICPA

**Correct Answer:** D

**Explanation:** The AICPA is the accountants' group in America. It wrote SSAE, the rules for check-up reports. A report's scope and reporting period determine what assurance it provides. A point-in-time assessment of design cannot show that a control operated consistently over several months.

---

## Q130
**Question:** The current American Institute of Certified Public Accountants (AICPA) standard codifies certain audit reporting mechanisms. What are these called?

A. Sarbanes-Oxley Act (SOX) reports
B. Secure Sockets Layer (SSL) audits
C. Sherwood Applied Business Structure Architecture (SABSA)
D. System and Organization Controls (SOC) reports

**Correct Answer:** D

**Explanation:** The reports are called SOC reports. They're like school report cards for companies. A report's scope and reporting period determine what assurance it provides. A point-in-time assessment of design cannot show that a control operated consistently over several months.

---

## Q131
**Question:** Which of the following is not a report used to assess the design and selection of security controls within an organization?

A. Consensus Assessments Initiative Questionnaire (CAIQ)
B. Cloud Security Alliance Cloud Controls Matrix (CSA CCM)
C. SOC 1
D. SOC 2 Type 1

**Correct Answer:** C

**Explanation:** SOC 1 is about financial reporting. The others look at security controls, so SOC 1 doesn't belong. A SOC 1 report addresses controls relevant to user entities' internal control over financial reporting. Its scope may omit security issues important to a cloud customer.

---

## Q132
**Question:** Which of the following is a report used to assess the implementation and effectiveness of security controls within an organization?

A. SOC 1
B. SOC 2 Type 1
C. SOC 2 Type 2
D. SOC 3

**Correct Answer:** C

**Explanation:** Type 2 watches over time and asks "did it really work?" Type 1 only checks the design on one day. A Type 2 examination covers operating effectiveness over a specified period as well as control design. Check the dates, exceptions, and services included before relying on it.

---

## Q133
**Question:** ________ is an example of due care, and ________ is an example of due diligence.

A. Privacy data security policy; auditing the controls dictated by the privacy data security policy
B. The EU Data Directive; the Gramm-Leach-Bliley Act (GLBA)
C. Locks on doors; turnstiles
D. Perimeter defenses; internal defenses

**Correct Answer:** A

**Explanation:** Due care is doing the right thing, like making a rule to lock doors. Due diligence is checking that the doors really get locked. Due care concerns reasonable protective action. Due diligence includes checking whether that protection remains appropriate and effective over time.

---

## Q134
**Question:** In a Lightweight Directory Access Protocol (LDAP) environment, each entry in a directory server is identified by a ________.

A. Domain name (DN)
B. Distinguished name (DN)
C. Directory name (DN)
D. Default name (DN)

**Correct Answer:** B

**Explanation:** DN means distinguished name: a full, unique address for each entry, so no two are mixed up. A distinguished name identifies a directory entry by its position in the directory tree. Two entries with the same common name can have different distinguished names.

---

## Q135
**Question:** Each of the following is an element of the Identification phase of the identity and access management (IAM) process except ________.

A. Provisioning
B. Inversion
C. Management
D. Deprovisioning

**Correct Answer:** B

**Explanation:** "Inversion" is turning something upside down; it isn't part of handling identities. The other three are. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q136
**Question:** Which of the following is true about two-person integrity?

A. It forces all employees to distrust each other.
B. It requires two different identity and access management matrices (IAM).
C. It forces collusion for unauthorized access.
D. It enables more thieves to gain access to the facility.

**Correct Answer:** C

**Explanation:** When two people must turn two keys, one bad person can't do it alone. They'd have to team up, which is called collusion. Identity proofing connects an account to a person. Authentication checks who is using it, and authorization determines which operations that identity may perform.

---

## Q137
**Question:** All of the following are statutory regulations except ________.

A. Gramm-Leach-Bliley Act (GLBA)
B. Health Information Portability and Accountability Act (HIPAA)
C. Federal Information Systems Management Act (FISMA)
D. Payment Card Industry Data Security Standard (PCI DSS)

**Correct Answer:** D

**Explanation:** PCI DSS is a club rule made by card companies. The others are laws made by the government. A statute derives its authority from a legislature. A contractual standard can still be binding on a participant even though its authority comes from an agreement.

---

## Q138
**Question:** A cloud data encryption situation where the cloud customer retains control of the encryption keys and the cloud provider only processes and stores the data could be considered a ________.

A. Threat
B. Risk
C. Hybrid cloud deployment model
D. Case of infringing on the rights of the provider

**Correct Answer:** C

**Explanation:** You keep the key at home while the locked box sits in the cloud: part yours, part theirs, so a kind of hybrid.

**⚠️ Less certain:** By strict NIST wording, keeping keys isn't a hybrid deployment, but the book's index points to this answer.

---

## Q139
**Question:** Which of the following is one of the benefits of a private cloud deployment?

A. Less cost
B. Higher performance
C. Retaining control of governance
D. Reduction in need for maintenance capability on the customer side

**Correct Answer:** C

**Explanation:** With a private cloud you make the house rules yourself. It usually costs more, not less. Deployment models describe who shares the environment. Service models describe which layers the provider operates. An organization chooses along both dimensions.

---

## Q140
**Question:** What are the two general delivery modes for the SaaS model?

A. Ranked and free
B. Hosted application management and software on demand
C. Intrinsic motivation complex and undulating perspective details
D. Framed and modular

**Correct Answer:** B

**Explanation:** SaaS can be a normal app hosted for you, or one shared app you use whenever you want over the web (on demand). Deployment models describe who shares the environment. Service models describe which layers the provider operates. An organization chooses along both dimensions.

---

## Q141
**Question:** Your organization has migrated into a PaaS configuration. A network administrator within the cloud provider has accessed your data and sold a list of your users to a competitor. Who is required to make data breach notifications in accordance with all applicable laws?

A. The network admin responsible
B. The cloud provider
C. The regulators overseeing your deployment
D. Your organization

**Correct Answer:** D

**Explanation:** It's your users' data, so your organization must tell them, even if the helper did wrong. You can hire help but not give away responsibility. A breach response starts by identifying what information was affected, whose information it was, and where obligations apply. Those facts determine whom the response team must involve.

---

## Q142
**Question:** If an organization wants to retain the most control of their assets in the cloud, which service and deployment model combination should they choose?

A. PaaS, community
B. IaaS, hybrid
C. SaaS, public
D. IaaS, private

**Correct Answer:** D

**Explanation:** IaaS lets you control the most layers, and private means no sharing. Together they're like owning your house. Deployment models describe who shares the environment. Service models describe which layers the provider operates. An organization chooses along both dimensions.

---

## Q143
**Question:** If an organization wants to realize the most cost savings by reducing administrative overhead, which service and deployment model combination should they choose?

A. PaaS, community
B. IaaS, hybrid
C. SaaS, public
D. IaaS, private

**Correct Answer:** C

**Explanation:** SaaS is fully ready-made and public is shared, so there's the least work and cost, like riding a bus instead of owning a car. Deployment models describe who shares the environment. Service models describe which layers the provider operates. An organization chooses along both dimensions.

---
