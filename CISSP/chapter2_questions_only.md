# Chapter 2: Asset Security (Domain 2) — Questions

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition".

---

## Q1
Angela is an information security architect at a bank and has been assigned to ensure that transactions are secure as they traverse the network. She recommends that all transactions use TLS. What threat is she most likely attempting to stop, and what method is she using to protect against it?

A. Man-in-the-middle, VPN
B. Packet injection, encryption
C. Sniffing, encryption
D. Sniffing, TEMPEST

---

## Q2
Control Objectives for Information and Related Technology (COBIT) is a framework for information technology (IT) management and governance. Which data management role is most likely to select and apply COBIT to balance the need for security controls against business requirements?

A. Business owners
B. Data processors
C. Data owners
D. Data stewards

---

## Q3
What term is used to describe a starting point for a minimum security standard?

A. Outline
B. Baseline
C. Policy
D. Configuration guide

---

## Q4
When media is labeled based on the classification of the data it contains, what rule is typically applied regarding labels?

A. The data is labeled based on its integrity requirements.
B. The media is labeled based on the highest classification level of the data it contains.
C. The media is labeled with all levels of classification of the data it contains.
D. The media is labeled with the lowest level of classification of the data it contains.

---

## Q5
Which one of the following administrative processes assists organizations in assigning appropriate levels of security control to sensitive information?

A. Information classification
B. Remanence
C. Transmitting data
D. Clearing

---

## Q6
How can a data retention policy help to reduce liabilities?

A. By ensuring that unneeded data isn't retained
B. By ensuring that incriminating data is destroyed
C. By ensuring that data is securely wiped so it cannot be restored for legal discovery
D. By reducing the cost of data storage required by law

---

## Q7
Staff in an information technology (IT) department who are delegated responsibility for day-to-day tasks hold what data role?

A. Business owner
B. User
C. Data processor
D. Custodian

---

## Q8
Susan works for an American company that conducts business with customers in the European Union. What is she likely to have to do if she is responsible for handling PII from those customers?

A. Encrypt the data at all times.
B. Label and classify the data according to HIPAA.
C. Conduct yearly assessments to the PCI DSS standard.
D. Comply with a standard such as the US-EU Privacy Shield.

---

## Q9
Ben has been tasked with identifying security controls for systems covered by his organization's information classification system. Why might Ben choose to use a security baseline?

A. It applies in all circumstances, allowing consistent security controls.
B. They are approved by industry standards bodies, preventing liability.
C. They provide a good starting point that can be tailored to organizational needs.
D. They ensure that systems are always in a secure state.

---

## Q10
What term is used to describe overwriting media to allow for its reuse in an environment operating at the same sensitivity level?

A. Clearing
B. Erasing
C. Purging
D. Sanitization

---

## Q11
Which of the following classification levels is the United States (U.S.) government's classification label for data that could cause damage but wouldn't cause serious or grave damage?

A. Top Secret
B. Secret
C. Confidential
D. Classified

---

## Q12
What issue is common to spare sectors and bad sectors on hard drives as well as overprovisioned space on modern SSDs?

A. They can be used to hide data.
B. They can only be degaussed.
C. They are not addressable, resulting in data remanence.
D. They may not be cleared, resulting in data remanence.

---

## Q13
What term describes data that remains after attempts have been made to remove the data?

A. Residual bytes
B. Data remanence
C. Slack space
D. Zero fill

---

**Scenario for Q14–16:** Your organization regularly handles three types of data: information that it shares with customers, information that it uses internally to conduct business, and trade secret information that offers the organization significant competitive advantages. Information shared with customers is used and stored on web servers, while both the internal business data and the trade secret information are stored on internal file servers and employee workstations.

---

## Q14
(Data classification scenario) What civilian data classifications best fit this data?

A. Unclassified, confidential, top secret
B. Public, sensitive, private
C. Public, sensitive, proprietary
D. Public, confidential, private

---

## Q15
(Data classification scenario) What technique could you use to mark your trade secret information in case it was released or stolen and you need to identify it?

A. Classification
B. Symmetric encryption
C. Watermarks
D. Metadata

---

## Q16
(Data classification scenario) What type of encryption should you use on the file servers for the proprietary data, and how might you secure the data when it is in motion?

A. TLS at rest and AES in motion
B. AES at rest and TLS in motion
C. VPN at rest and TLS in motion
D. DES at rest and AES in motion

---

## Q17
What does labeling data allow a DLP system to do?

A. The DLP system can detect labels and apply appropriate protections.
B. The DLP system can adjust labels based on changes in the classification scheme.
C. The DLP system can notify the firewall that traffic should be allowed through.
D. The DLP system can delete unlabeled data.

---

## Q18
Why is it cost effective to purchase high-quality media to contain sensitive data?

A. Expensive media is less likely to fail.
B. The value of the data often far exceeds the cost of the media.
C. Expensive media is easier to encrypt.
D. More expensive media typically improves data integrity.

---

## Q19
Chris is responsible for workstations throughout his company and knows that some of the company's workstations are used to handle proprietary information. Which option best describes what should happen at the end of their lifecycle for workstations he is responsible for?

A. Erasing
B. Clearing
C. Sanitization
D. Destruction

---

## Q20
Rearrange the following U.S. government data classification levels in order, from least sensitive to most sensitive.

A. Secret
B. Confidential
C. Unclassified
D. Top Secret

---

## Q21
What scenario describes data at rest?

A. Data in an IPSec tunnel
B. Data in an e-commerce transaction
C. Data stored on a hard drive
D. Data stored in RAM

---

## Q22
If you are selecting a security standard for a Windows 10 system that processes credit cards, what security standard is your best choice?

A. Microsoft's Windows 10 security baseline
B. The CIS Windows 10 baseline
C. PCI DSS
D. The NSA Windows 10 baseline

---

**Scenario for Q23–25:** The Center for Internet Security (CIS) works with subject matter experts from a variety of industries to create lists of security controls for operating systems, mobile devices, server software, and network devices. Your organization has decided to use the CIS benchmarks for your systems. Answer the following questions based on this decision.

---

## Q23
(CIS benchmarks scenario) The CIS benchmarks are an example of what practice?

A. Conducting a risk assessment
B. Implementing data labeling
C. Proper system ownership
D. Using security baselines

---

## Q24
(CIS benchmarks scenario) Adjusting the CIS benchmarks to your organization's mission and your specific IT systems would involve what two processes?

A. Scoping and selection
B. Scoping and tailoring
C. Baselining and tailoring
D. Tailoring and selection

---

## Q25
(CIS benchmarks scenario) How should you determine what controls from the baseline a given system or software package should receive?

A. Consult the custodians of the data.
B. Select based on the data classification of the data it stores or handles.
C. Apply the same controls to all systems.
D. Consult the business owner of the process the system or data supports.

---

## Q26
What problem with FTP and Telnet makes using SFTP and SSH better alternatives?

A. FTP and Telnet aren't installed on many systems.
B. FTP and Telnet do not encrypt data.
C. FTP and Telnet have known bugs and are no longer maintained.
D. FTP and Telnet are difficult to use, making SFTP and SSH the preferred solution.

---

## Q27
The government defense contractor that Saria works for has recently shut down a major research project and is planning on reusing the hundreds of thousands of dollars of systems and data storage tapes used for the project for other purposes. When Saria reviews the company's internal processes, she finds that she can't reuse the tapes and that the manual says they should be destroyed. Why isn't Saria allowed to degauss and then reuse the tapes to save her employer money?

A. Data permanence may be an issue.
B. Data remanence is a concern.
C. The tapes may suffer from bitrot.
D. Data from tapes can't be erased by degaussing.

---

## Q28
Information maintained about an individual that can be used to distinguish or trace their identity is known as what type of information?

A. Personally identifiable information (PII)
B. Personal health information (PHI)
C. Social Security number (SSN)
D. Secure identity information (SII)

---

## Q29
What is the primary information security risk to data at rest?

A. Improper classification
B. Data breach
C. Decryption
D. Loss of data integrity

---

## Q30
Full disk encryption like Microsoft's BitLocker is used to protect data in what state?

A. Data in transit
B. Data at rest
C. Unlabeled data
D. Labeled data

---

## Q31
Sue's employer has asked her to use an IPsec VPN to connect to its network. When Sue connects, what does the IPsec VPN allow her to do?

A. Send decrypted data over a public network and act like she is on her employer's internal network.
B. Create a private encrypted network carried via a public network and act like she is on her employer's internal network.
C. Create a virtual private network using TLS while on her employer's internal network.
D. Create a tunneled network that connects her employer's network to her internal home network

---

## Q32
What is the primary purpose of data classification?

A. It quantifies the cost of a data breach.
B. It prioritizes IT expenditures.
C. It allows compliance with breach notification laws.
D. It identifies the value of the data to the organization.

---

## Q33
Fred's organization allows downgrading of systems for reuse after projects have been finished and the systems have been purged. What concern should Fred raise about the reuse of the systems from his Top Secret classified project for a future project classified as Secret?

A. The Top Secret data may be commingled with the Secret data, resulting in a need to relabel the system.
B. The cost of the sanitization process may exceed the cost of new equipment.
C. The data may be exposed as part of the sanitization process.
D. The organization's DLP system may flag the new system due to the difference in data labels.

---

## Q34
Which of the following concerns should not be part of the decision when classifying data?

A. The cost to classify the data
B. The sensitivity of the data
C. The amount of harm that exposure of the data could cause
D. The value of the data to the organization

---

## Q35
Which of the following is the least effective method of removing data from media?

A. Degaussing
B. Purging
C. Erasing
D. Clearing

---

## Q36
Match each of the numbered data elements shown here with one of the lettered categories. You may use the categories once, more than once, or not at all. If a data element matches more than one category, choose the one that is most specific.

Data elements:
1. Medical records
2. Credit card numbers
3. Social Security numbers
4. Driver's license numbers

Categories:
A. PCI DSS
B. PHI
C. PII

---

**Scenario for Q37-39:** The healthcare company that Lauren works for handles HIPAA data as well as internal business data, protected health information, and day-to-day business communications. Its internal policy uses the following requirements for securing HIPAA data at rest and in transit. Confidential (HIPAA): encrypt at rest and in transit; full disk encryption required for all workstations; files can only be sent in encrypted form, and passwords must be transferred under separate cover; printed documents must be labeled with "HIPAA handling required." Private (PHI): encrypt at rest and in transit; PHI must be stored on secure servers, and copies should not be kept on local workstations; printed documents must be labeled with "Private." Sensitive (business confidential): encryption is recommended but not required. Public: information can be sent unencrypted.

---

## Q37
(Lauren's HIPAA classification scenario) What encryption technology would be appropriate for HIPAA documents in transit?

A. BitLocker
B. DES
C. TLS
D. SSL

---

## Q38
(Lauren's HIPAA classification scenario) Lauren's employer asks Lauren to classify patient X-ray data that has an internal patient identifier associated with it but does not have any way to directly identify a patient. The company's data owner believes that exposure of the data could cause damage (but not exceptional damage) to the organization. How should Lauren classify the data?

A. Public
B. Sensitive
C. Private
D. Confidential

---

## Q39
(Lauren's HIPAA classification scenario) What technology could Lauren's employer implement to help prevent confidential data from being emailed out of the organization?

A. DLP
B. IDS
C. A firewall
D. UDP

---

## Q40
A U.S. government database contains Secret, Confidential, and Top Secret data. How should it be classified?

A. Top Secret
B. Confidential
C. Secret
D. Mixed classification

---

## Q41
What tool is used to prevent employees who leave from sharing proprietary information with their new employers?

A. Encryption
B. NDA
C. Classification
D. Purging

---

## Q42
What encryption algorithm is used by both BitLocker and Microsoft's Encrypting File System?

A. Blowfish
B. Serpent
C. AES
D. 3DES

---

## Q43
Chris is responsible for his organization's security standards and has guided the selection and implementation of a security baseline for Windows PCs in his organization. How can Chris most effectively make sure that the workstations he is responsible for are being checked for compliance and that settings are being applied as necessary?

A. Assign users to spot-check baseline compliance.
B. Use Microsoft Group Policy.
C. Create startup scripts to apply policy at system start.
D. Periodically review the baselines with the data owner and system owners.

---

## Q44
What term is used to describe a set of common security configurations, often provided by a third party?

A. Security policy
B. Baseline
C. DSS
D. NIST SP 800-53

---

## Q45
What type of policy describes how long data is retained and maintained before destruction?

A. Classification
B. Audit
C. Record retention
D. Availability

---

## Q46
Which attack helped drive vendors to move away from SSL toward TLS-only by default?

A. POODLE
B. Stuxnet
C. BEAST
D. CRIME

---

## Q47
What security measure can provide an additional security control in the event that backup tapes are stolen or lost?

A. Keep multiple copies of the tapes.
B. Replace tape media with hard drives.
C. Use appropriate security labels.
D. Use AES-256 encryption.

---

## Q48
Joe works at a major pharmaceutical research and development company and has been tasked with writing his organization's data retention policy. As part of its legal requirements, the organization must comply with the U.S. Food and Drug Administration's Code of Federal Regulations Title 21. To do so, it is required to retain records with electronic signatures. Why would a signature be part of a retention requirement?

A. It ensures that someone has reviewed the data.
B. It provides confidentiality.
C. It ensures that the data has not been changed.
D. It validates who approved the data.

---

## Q49
What protocol is preferred over Telnet for remote server administration via the command line?

A. SCP
B. SFTP
C. WDS
D. SSH

---

## Q50
What method uses a strong magnetic field to erase media?

A. Magwipe
B. Degaussing
C. Sanitization
D. Purging

---

## Q51
Steve is concerned about the fact that employees leaving his organization were often privy to proprietary information. Which one of the following controls is most effective against this threat?

A. Sanitization
B. NDAs
C. Clearing
D. Encryption

---

## Q52
Alex works for a government agency that is required to meet U.S. federal government requirements for data security. To meet these requirements, Alex has been tasked with making sure data is identifiable by its classification level. What should Alex do to the data?

A. Classify the data.
B. Encrypt the data.
C. Label the data.
D. Apply DRM to the data.

---

## Q53
Ben is following the National Institute of Standards and Technology (NIST) Special Publication 800-88 guidelines for sanitization and disposition. In that decision flowchart, media with a Moderate security categorization is first asked "Reuse Media?"; if no, the media is destroyed, and if yes, it is asked "Leaving Org Control?" — a No leads to Clear and a Yes leads to Purge. Every branch then feeds into Validate and finally Document before exit. He is handling information that his organization classified as sensitive, which is a moderate security categorization in the NIST model. If the media is going to be sold as surplus, what process does Ben need to follow?

A. Destroy, validate, document
B. Clear, purge, document
C. Purge, document, validate
D. Purge, validate, document

---

## Q54
What methods are often used to protect data in transit?

A. Telnet, ISDN, UDP
B. BitLocker, FileVault
C. AES, Serpent, IDEA
D. TLS, VPN, IPSec

---

## Q55
Which one of the following data roles bears ultimate organizational responsibility for data?

A. System owners
B. Business owners
C. Data owners
D. Mission owners

---

## Q56
What U.S. government agency oversees compliance with the Privacy Shield framework for organizations wishing to use the personal data of EU citizens?

A. The FAA
B. The FDA
C. The DoD
D. The Department of Commerce

---

**Scenario for Q57-59:** Chris has recently been hired into a new organization. The organization that Chris belongs to uses the following classification process: (1) Criteria are set for classifying data. (2) Data owners are established for each type of data. (3) Data is classified. (4) Required controls are selected for each classification. (5) Baseline security standards are selected for the organization. (6) Controls are scoped and tailored. (7) Controls are applied and enforced. (8) Access is granted and managed.

---

## Q57
(Chris's classification process scenario) If Chris is one of the data owners for the organization, what steps in this process is he most likely responsible for?

A. He is responsible for steps 3, 4, and 5.
B. He is responsible for steps 1, 2, and 3.
C. He is responsible for steps 5, 6, and 7.
D. All of the steps are his direct responsibility.

---

## Q58
(Chris's classification process scenario) Chris manages a team of system administrators. What data role are they fulfilling if they conduct steps 6, 7, and 8 of the classification process?

A. They are system owners and administrators.
B. They are administrators and custodians.
C. They are data owners and administrators.
D. They are custodians and users.

---

## Q59
(Chris's classification process scenario) If Chris's company operates in the European Union and has been contracted to handle the data for a third party, what role is his company operating in when it uses this process to classify and handle data?

A. Business owners
B. Mission owners
C. Data processors
D. Data administrators

---

## Q60
Which of the following is not one of the European Union's General Data Protection Regulation (GDPR) principles?

A. Information must be processed fairly.
B. Information must be deleted within one year of acquisition.
C. Information must be maintained securely.
D. Information must be accurate.

---

## Q61
Ben's company, which is based in the European Union, hires a third-party organization that processes data for it. Who has responsibility to protect the privacy of the data and ensure that it isn't used for anything other than its intended purpose?

A. Ben's company is responsible.
B. The third-party data processor is responsible.
C. The data controller is responsible.
D. Both organizations bear equal responsibility.

---

## Q62
Major Hunter, a member of the armed forces, has been entrusted with information that, if exposed, could cause serious damage to national security. Under U.S. government classification standards, how should this data be classified?

A. Unclassified
B. Top Secret
C. Confidential
D. Secret

---

## Q63
When a computer is removed from service and disposed of, the process that ensures that all storage media has been removed or destroyed is known as what?

A. Sanitization
B. Purging
C. Destruction
D. Declassification

---

## Q64
Linux systems that use bcrypt are using a tool based on what DES alternative encryption scheme?

A. 3DES
B. AES
C. Diffie-Hellman
D. Blowfish

---

## Q65
Susan works in an organization that labels all removable media with the classification level of the data it contains, including public data. Why would Susan's employer label all media instead of labeling only the media that contains data that could cause harm if it was exposed?

A. It is cheaper to order all prelabeled media.
B. It prevents sensitive media from not being marked by mistake.
C. It prevents reuse of public media for sensitive data.
D. Labeling all media is required by HIPAA.

---

## Q66
Data stored in RAM is best characterized as what type of data?

A. Data at rest
B. Data in use
C. Data in transit
D. Data at large

---

## Q67
The NIST SP 800-88 sample Certificate of Sanitization records the person performing sanitization, the media information, the sanitization details (method type, method used, tool used, verification method), the media destination, and a signature attesting the information is accurate — and then adds a separate VALIDATION block capturing a second person's name, title, organization, location, phone, signature, and date. What issue is that validation portion intended to help prevent?

A. Destruction
B. Reuse
C. Data remanence
D. Attribution

---

## Q68
Why is declassification rarely chosen as an option for media reuse?

A. Purging is sufficient for sensitive data.
B. Sanitization is the preferred method of data removal.
C. It is more expensive than new media and may still fail.
D. Clearing is required first.

---

## Q69
Incineration, crushing, shredding, and disintegration all describe what stage in the lifecycle of media?

A. Sanitization
B. Degaussing
C. Purging
D. Destruction

---

## Q70
The European Union (EU) General Data Protection Regulation (GDPR) does not include which of the following key elements?

A. The need to collect information for specified, explicit, and legitimate purposes
B. The need to ensure that collection is limited to the information necessary to achieve the stated purpose
C. The need to protect data against accidental destruction
D. The need to encrypt information at rest

---

## Q71
Why might an organization use unique screen backgrounds or designs on workstations that deal with data of different classification levels?

A. To indicate the software version in use
B. To promote a corporate message
C. To promote availability
D. To indicate the classification level of the data or system

---

## Q72
Charles has been asked to downgrade the media used for storage of private data for his organization. What process should Charles follow?

A. Degauss the drives, and then relabel them with a lower classification level.
B. Pulverize the drives, and then reclassify them based on the data they contain.
C. Follow the organization's purging process, and then downgrade and replace labels.
D. Relabel the media, and then follow the organization's purging process to ensure that the media matches the label.

---

## Q73
Which of the following tasks are not performed by a system owner per NIST SP 800-18?

A. Develops a system security plan
B. Establishes rules for appropriate use and protection of data
C. Identifies and implements security controls
D. Ensures that system users receive appropriate security training

---

## Q74
NIST SP 800-60 provides a process shown in a diagram to assess information systems. The diagram takes "Identify Information Systems" as a process input, then runs four steps — (1) Identify Information Types, (2) Select Provisional Impact Levels, (3) Review Provisional Impact Levels and Adjust/Finalize Information Impact Levels, and (4) Assign System Security Category — producing Security Categorization as an output, which feeds FIPS 200 / SP 800-53 Security Control Selection. What process does this diagram show?

A. Selecting a standard and implementing it
B. Categorizing and selecting controls
C. Baselining and selecting controls
D. Categorizing and sanitizing

---

**Scenario for Q75-77:** The following diagram shows a typical workstation and server and their connections to each other and the internet. A user workstation is labelled A and a server is labelled E, with an Internet cloud labelled C. The network link from the workstation up to the Internet is labelled B, the link from the Internet down to the server is labelled D, and the direct link between the workstation and the server is labelled F.

---

## Q75
(Workstation and server diagram scenario) Which letters on this diagram are locations where you might find data at rest?

A. A, B, and C
B. C and E
C. A and E
D. B, D, and F

---

## Q76
(Workstation and server diagram scenario) What would be the best way to secure data at points B, D, and F?

A. AES-256
B. SSL
C. TLS
D. 3DES

---

## Q77
(Workstation and server diagram scenario) What is the best way to secure files that are sent from workstation A via the internet service (C) to remote server E?

A. Use AES at rest at point A, and use TLS in transit via B and D.
B. Encrypt the data files and send them.
C. Use 3DES and TLS to provide double security.
D. Use full disk encryption at A and E, and use SSL at B and D.

---

## Q78
Susan needs to provide a set of minimum security requirements for email. What steps should she recommend for her organization to ensure that the email remains secure?

A. All email should be encrypted.
B. All email should be encrypted and labeled.
C. Sensitive email should be encrypted and labeled.
D. Only highly sensitive email should be encrypted.

---

## Q79
What term describes the process of reviewing baseline security controls and selecting only the controls that are appropriate for the IT system you are trying to protect?

A. Standard creation
B. CIS benchmarking
C. Baselining
D. Scoping

---

## Q80
What data role does a system that is used to process data have?

A. Mission owner
B. Data owner
C. Data processor
D. Custodian

---

## Q81
Which one of the following is not considered PII under U.S. federal government regulations?

A. Name
B. Social security number
C. Student ID number
D. ZIP code

---

## Q82
What type of health information is the Health Insurance Portability and Accountability Act required to protect?

A. PII
B. PHI
C. SHI
D. HPHI

---

## Q83
What encryption algorithm would provide strong protection for data stored on a USB thumb drive?

A. TLS
B. SHA1
C. AES
D. DES

---

## Q84
Lauren's multinational company wants to ensure compliance with the EU GDPR. Which principle of the GDPR states that the individual should have the right to receive personal information concerning himself or herself and share it with another data controller?

A. Onward transfer
B. Data integrity
C. Enforcement
D. Data portability

---

## Q85
What is the best method to sanitize a solid-state drive (SSD)?

A. Clearing
B. Zero fill
C. Disintegration
D. Degaussing

---

**Scenario for Q86-88:** As shown in a security lifecycle diagram (loosely based on the NIST reference architecture), NIST uses a five-step process for risk management arranged in a cycle: Step 1 Categorize Systems and Data, Step 2 Select Security Controls, Step 3 Implement Security Controls, Step 4 Assess Security Controls, and Step 5 Monitor Security. Use your knowledge of data roles and practices to answer the following questions based on the NIST framework process.

---

## Q86
(NIST security lifecycle scenario) What data role will own responsibility for step 1, the categorization of information systems; to whom will they delegate step 2; and what data role will be responsible for step 3?

A. Data owners, system owners, custodians
B. Data processors, custodians, users
C. Business owners, administrators, custodians
D. System owners, business owners, administrators

---

## Q87
(NIST security lifecycle scenario) If the systems that are being assessed all handle credit card information (and no other sensitive data), at what step would the PCI DSS first play an important role?

A. Step 1
B. Step 2
C. Step 3
D. Step 4

---

## Q88
(NIST security lifecycle scenario) What data security role is primarily responsible for step 5?

A. Data owners
B. Data processors
C. Custodians
D. Users

---

## Q89
Susan's organization performs a zero fill on hard drives before they are sent to a third-party organization to be shredded. What issue is her organization attempting to avoid?

A. Data remanence while at the third-party site
B. Mishandling of drives by the third party
C. Classification mistakes
D. Data permanence

---

## Q90
Embedded data used to help identify the owner of a file is an example of what type of label?

A. Copyright notice
B. DLP
C. Digital watermark
D. Steganography

---

## Q91
Retaining and maintaining information for as long as it is needed is known as what?

A. Data storage policy
B. Data storage
C. Asset maintenance
D. Record retention

---

## Q92
Which of the following activities is not a consideration during data classification?

A. Who can access the data
B. What the impact would be if the data was lost or breached
C. How much the data cost to create
D. What protection regulations may be required for the data

---

## Q93
What type of encryption is typically used for data at rest?

A. Asymmetric encryption
B. Symmetric encryption
C. DES
D. OTP

---

## Q94
Which data role is tasked with granting appropriate access to staff members?

A. Data processors
B. Business owners
C. Custodians
D. Administrators

---

## Q95
Which California law requires conspicuously posted privacy policies on commercial websites that collect the personal information of California residents?

A. The Personal Information Protection and Electronic Documents Act
B. The California Online Privacy Protection Act
C. California Online Web Privacy Act
D. California Civil Code 1798.82

---

## Q96
Fred is preparing to send backup tapes offsite to a secure third-party storage facility. What steps should Fred take before sending the tapes to that facility?

A. Ensure that the tapes are handled the same way the original media would be handled based on their classification.
B. Increase the classification level of the tapes because they are leaving the possession of the company.
C. Purge the tapes to ensure that classified data is not lost.
D. Decrypt the tapes in case they are lost in transit.

---

## Q97
Which of the following does not describe data in motion?

A. Data on a backup tape that is being shipped to a storage facility
B. Data in a TCP packet
C. Data in an e-commerce transaction
D. Data in files being copied between locations

---

## Q98
A new law is passed that would result in significant financial harm to your company if the data that it covers was stolen or inadvertently released. What should your organization do about this?

A. Select a new security baseline.
B. Relabel the data.
C. Encrypt all of the data at rest and in transit.
D. Review its data classifications and classify the data appropriately.

---

## Q99
Ed has been asked to send data that his organization classifies as confidential and proprietary via email. What encryption technology would be appropriate to ensure that the contents of the files attached to the email remain confidential as they traverse the internet?

A. SSL
B. TLS
C. PGP
D. VPN

---

## Q100
Which mapping correctly matches data classifications between nongovernment and government classification schemes?

A. Top Secret - Confidential/Proprietary; Secret - Private; Confidential - Sensitive
B. Secret - Business confidential; Classified - Proprietary; Confidential - Business internal
C. Top Secret - Business sensitive; Secret - Business internal; Confidential - Business proprietary
D. Secret - Proprietary; Classified - Private; Unclassified - Public

---
