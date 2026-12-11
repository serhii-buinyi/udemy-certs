# Chapter 2: Asset Security (Domain 2) — Questions, Answers, Explanations

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition" — Chapter 2 questions (book pages 28-51) + Appendix answers (book pages 352-362).
Note: Questions that depend on an embedded image (e.g. a logo or screenshot) are skipped per instruction and listed at the end.

---

## Q1
**Question:** Angela is an information security architect at a bank and has been assigned to ensure that transactions are secure as they traverse the network. She recommends that all transactions use TLS. What threat is she most likely attempting to stop, and what method is she using to protect against it?

A. Man-in-the-middle, VPN
B. Packet injection, encryption
C. Sniffing, encryption
D. Sniffing, TEMPEST

**Correct Answer:** C

**Explanation:** Encryption is often used to protect traffic like bank transactions from sniffing. While packet injection and man-in-the-middle attacks are possible, they are far less likely to occur, and if a VPN were used, it would be used to provide encryption. TEMPEST is a specification for techniques used to prevent spying using electromagnetic emissions and wouldn’t be used to stop attacks at any normal bank.

---

## Q2
**Question:** Control Objectives for Information and Related Technology (COBIT) is a framework for information technology (IT) management and governance. Which data management role is most likely to select and apply COBIT to balance the need for security controls against business requirements?

A. Business owners
B. Data processors
C. Data owners
D. Data stewards

**Correct Answer:** A

**Explanation:** Business owners have to balance the need to provide value with regulatory, security, and other requirements. This makes the adoption of a common framework like COBIT attractive. Data owners are more likely to ask that those responsible for control selection identify a standard to use. Data processors are required to perform specific actions under regulations like the EU GDPR. Finally, in many organizations, data stewards are internal roles that oversee how data is used.

---

## Q3
**Question:** What term is used to describe a starting point for a minimum security standard?

A. Outline
B. Baseline
C. Policy
D. Configuration guide

**Correct Answer:** B

**Explanation:** A baseline is used to ensure a minimum security standard. A policy is the foundation that a standard may point to for authority, and a configuration guide may be built from a baseline to help staff who need to implement it to accomplish their task. An outline is helpful, but outline isn’t the term you’re looking for here.

---

## Q4
**Question:** When media is labeled based on the classification of the data it contains, what rule is typically applied regarding labels?

A. The data is labeled based on its integrity requirements.
B. The media is labeled based on the highest classification level of the data it contains.
C. The media is labeled with all levels of classification of the data it contains.
D. The media is labeled with the lowest level of classification of the data it contains.

**Correct Answer:** B

**Explanation:** Media is typically labeled with the highest classification level of data it contains. This prevents the data from being handled or accessed at a lower classification level. Data integrity requirements may be part of a classification process but don’t independently drive labeling in a classification scheme.

---

## Q5
**Question:** Which one of the following administrative processes assists organizations in assigning appropriate levels of security control to sensitive information?

A. Information classification
B. Remanence
C. Transmitting data
D. Clearing

**Correct Answer:** A

**Explanation:** The need to protect sensitive data drives information classification. This allows organizations to focus on data that needs to be protected rather than spending effort on less important data. Remanence describes data left on media after an attempt is made to remove the data. Transmitting data isn’t a driver for an administrative process to protect sensitive data, and clearing is a technical process for removing data from media.

---

## Q6
**Question:** How can a data retention policy help to reduce liabilities?

A. By ensuring that unneeded data isn't retained
B. By ensuring that incriminating data is destroyed
C. By ensuring that data is securely wiped so it cannot be restored for legal discovery
D. By reducing the cost of data storage required by law

**Correct Answer:** A

**Explanation:** A data retention policy can help to ensure that outdated data is purged, removing potential additional costs for discovery. Many organizations have aggressive retention policies to both reduce the cost of storage and limit the amount of data that is kept on hand and discoverable. Data retention policies are not designed to destroy incriminating data, and legal requirements for data retention must still be met.

---

## Q7
**Question:** Staff in an information technology (IT) department who are delegated responsibility for day-to-day tasks hold what data role?

A. Business owner
B. User
C. Data processor
D. Custodian

**Correct Answer:** D

**Explanation:** Custodians are delegated the role of handling day-to-day tasks by managing and overseeing how data is handled, stored, and protected. Data processors are systems used to process data. Business owners are typically project or system owners who are tasked with making sure systems provide value to their users or customers.

---

## Q8
**Question:** Susan works for an American company that conducts business with customers in the European Union. What is she likely to have to do if she is responsible for handling PII from those customers?

A. Encrypt the data at all times.
B. Label and classify the data according to HIPAA.
C. Conduct yearly assessments to the PCI DSS standard.
D. Comply with a standard such as the US-EU Privacy Shield.

**Correct Answer:** D

**Explanation:** Privacy Shield compliance helps US companies meet the EU General Data Protection Regulation. Yearly assessments may be useful, but they aren’t required. HIPAA is a US law that applies specifically to healthcare and related organizations, and encrypting all data all the time is impossible (at least if you want to use the data!). PCI DSS is a global contractual regulation for the handling of credit card information.

---

## Q9
**Question:** Ben has been tasked with identifying security controls for systems covered by his organization's information classification system. Why might Ben choose to use a security baseline?

A. It applies in all circumstances, allowing consistent security controls.
B. They are approved by industry standards bodies, preventing liability.
C. They provide a good starting point that can be tailored to organizational needs.
D. They ensure that systems are always in a secure state.

**Correct Answer:** C

**Explanation:** Security baselines provide a starting point to scope and tailor security controls to your organization’s needs. They aren’t always appropriate to specific organizational needs, they cannot ensure that systems are always in a secure state, and they do not prevent liability.

---

## Q10
**Question:** What term is used to describe overwriting media to allow for its reuse in an environment operating at the same sensitivity level?

A. Clearing
B. Erasing
C. Purging
D. Sanitization

**Correct Answer:** A

**Explanation:** Clearing describes preparing media for reuse. When media is cleared, unclassified data is written over all addressable locations on the media. Once that’s completed, the media can be reused. Erasing is the deletion of files or media. Purging is a more intensive form of clearing for reuse in lower-security areas, and sanitization is a series of processes that removes data from a system or media while ensuring that the data is unrecoverable by any means.

---

## Q11
**Question:** Which of the following classification levels is the United States (U.S.) government's classification label for data that could cause damage but wouldn't cause serious or grave damage?

A. Top Secret
B. Secret
C. Confidential
D. Classified

**Correct Answer:** C

**Explanation:** The US government uses the label Confidential for data that could cause damage if it was disclosed without authorization. Exposure of Top Secret data is considered to potentially cause grave damage, while Secret data could cause serious damage. Classified is not a level in the US government classification scheme.

---

## Q12
**Question:** What issue is common to spare sectors and bad sectors on hard drives as well as overprovisioned space on modern SSDs?

A. They can be used to hide data.
B. They can only be degaussed.
C. They are not addressable, resulting in data remanence.
D. They may not be cleared, resulting in data remanence.

**Correct Answer:** D

**Explanation:** Spare sectors, bad sectors, and space provided for wear leveling on SSDs (overprovisioned space) may all contain data that was written to the space that will not be cleared when the drive is wiped. Most wiping utilities only deal with currently addressable space on the drive. SSDs cannot be degaussed, and wear leveling space cannot be reliably used to hide data. These spaces are still addressable by the drive, although they may not be seen by the operating system.

---

## Q13
**Question:** What term describes data that remains after attempts have been made to remove the data?

A. Residual bytes
B. Data remanence
C. Slack space
D. Zero fill

**Correct Answer:** B

**Explanation:** Data remanence is a term used to describe data left after attempts to erase or remove data. Slack space describes unused space in a disk cluster, zero fill is a wiping methodology that replaces all data bits with zeroes, and residual bytes is a made-up term.

---

**Scenario for Q14–16:** Your organization regularly handles three types of data: information that it shares with customers, information that it uses internally to conduct business, and trade secret information that offers the organization significant competitive advantages. Information shared with customers is used and stored on web servers, while both the internal business data and the trade secret information are stored on internal file servers and employee workstations.

---

## Q14
**Question:** (Data classification scenario) What civilian data classifications best fit this data?

A. Unclassified, confidential, top secret
B. Public, sensitive, private
C. Public, sensitive, proprietary
D. Public, confidential, private

**Correct Answer:** C

**Explanation:** Information shared with customers is public, internal business could be sensitive or private, and trade secrets are proprietary. Thus, public, sensitive, proprietary matches this most closely. Confidential is a military classification, which removes two of the remaining options, and trade secrets are more damaging to lose than a private classification would allow.

---

## Q15
**Question:** (Data classification scenario) What technique could you use to mark your trade secret information in case it was released or stolen and you need to identify it?

A. Classification
B. Symmetric encryption
C. Watermarks
D. Metadata

**Correct Answer:** C

**Explanation:** A watermark is used to digitally label data and can be used to indicate ownership. Encryption would have prevented the data from being accessed if it was lost, while classification is part of the set of security practices that can help make sure the right controls are in place. Finally, metadata is used to label data and might help a data loss prevention system flag it before it leaves your organization.

---

## Q16
**Question:** (Data classification scenario) What type of encryption should you use on the file servers for the proprietary data, and how might you secure the data when it is in motion?

A. TLS at rest and AES in motion
B. AES at rest and TLS in motion
C. VPN at rest and TLS in motion
D. DES at rest and AES in motion

**Correct Answer:** B

**Explanation:** AES is a strong modern symmetric encryption algorithm that is appropriate for encrypting data at rest. TLS is frequently used to secure data when it is in transit. A virtual private network is not necessarily an encrypted connection and would be used for data in motion, while DES is an outdated algorithm and should not be used for data that needs strong security.

---

## Q17
**Question:** What does labeling data allow a DLP system to do?

A. The DLP system can detect labels and apply appropriate protections.
B. The DLP system can adjust labels based on changes in the classification scheme.
C. The DLP system can notify the firewall that traffic should be allowed through.
D. The DLP system can delete unlabeled data.

**Correct Answer:** A

**Explanation:** Data loss prevention (DLP) systems can use labels on data to determine the appropriate controls to apply to the data. DLP systems won’t modify labels in real time and typically don’t work directly with firewalls to stop traffic. Deleting unlabeled data would cause big problems for organizations that haven’t labeled every piece of data!

---

## Q18
**Question:** Why is it cost effective to purchase high-quality media to contain sensitive data?

A. Expensive media is less likely to fail.
B. The value of the data often far exceeds the cost of the media.
C. Expensive media is easier to encrypt.
D. More expensive media typically improves data integrity.

**Correct Answer:** B

**Explanation:** The value of the data contained on media often exceeds the cost of the media, making more expensive media that may have a longer life span or additional capabilities like encryption support a good choice. While expensive media may be less likely to fail, the reason it makes sense is the value of the data, not just that it is less likely to fail. In general, the cost of the media doesn’t have anything to do with the ease of encryption, and data integrity isn’t ensured by better media.

---

## Q19
**Question:** Chris is responsible for workstations throughout his company and knows that some of the company's workstations are used to handle proprietary information. Which option best describes what should happen at the end of their lifecycle for workstations he is responsible for?

A. Erasing
B. Clearing
C. Sanitization
D. Destruction

**Correct Answer:** C

**Explanation:** Sanitization is a combination of processes that ensure that data from a system cannot be recovered by any means. Erasing and clearing are both prone to mistakes and technical problems that can result in remnant data and don’t make sense for systems that handled proprietary information. Destruction is the most complete method of ensuring that data cannot be exposed, and some organizations opt to destroy the entire workstation, but that is not a typical solution due to the cost involved.

---

## Q20
**Question:** Rearrange the following U.S. government data classification levels in order, from least sensitive to most sensitive.

A. Secret
B. Confidential
C. Unclassified
D. Top Secret

**Correct Answer:** C, B, A, D

**Explanation:** The US government’s classification levels from least to most sensitive are: C.   Unclassified B.   Confidential A. Secret D.   Top Secret

---

## Q21
**Question:** What scenario describes data at rest?

A. Data in an IPSec tunnel
B. Data in an e-commerce transaction
C. Data stored on a hard drive
D. Data stored in RAM

**Correct Answer:** C

**Explanation:** Data at rest is inactive data that is physically stored. Data in an IPsec tunnel or part of an e-commerce transaction is data in motion. Data in RAM is ephemeral and is not inactive.

---

## Q22
**Question:** If you are selecting a security standard for a Windows 10 system that processes credit cards, what security standard is your best choice?

A. Microsoft's Windows 10 security baseline
B. The CIS Windows 10 baseline
C. PCI DSS
D. The NSA Windows 10 baseline

**Correct Answer:** C

**Explanation:** PCI DSS, the Payment Card Industry Data Security Standard, provides the set of requirements for credit card processing systems. The Microsoft, NSA, and CIS baseline are all useful for building a Windows 10 security standard, but the PCI DSS standard is a better answer.

---

**Scenario for Q23–25:** The Center for Internet Security (CIS) works with subject matter experts from a variety of industries to create lists of security controls for operating systems, mobile devices, server software, and network devices. Your organization has decided to use the CIS benchmarks for your systems. Answer the following questions based on this decision.

---

## Q23
**Question:** (CIS benchmarks scenario) The CIS benchmarks are an example of what practice?

A. Conducting a risk assessment
B. Implementing data labeling
C. Proper system ownership
D. Using security baselines

**Correct Answer:** D

**Explanation:** The CIS benchmarks are an example of a security baseline. A risk assessment would help identify which controls were needed, and proper system ownership is an important part of making sure baselines are implemented and maintained. Data labeling can help ensure that controls are applied to the right systems and data.

---

## Q24
**Question:** (CIS benchmarks scenario) Adjusting the CIS benchmarks to your organization's mission and your specific IT systems would involve what two processes?

A. Scoping and selection
B. Scoping and tailoring
C. Baselining and tailoring
D. Tailoring and selection

**Correct Answer:** B

**Explanation:** Scoping involves selecting only the controls that are appropriate for your IT systems, while tailoring matches your organization’s mission and the controls from a selected baseline. Baselining is the process of configuring a system or software to match a baseline or building a baseline itself. Selection isn’t a technical term used for any of these processes.

---

## Q25
**Question:** (CIS benchmarks scenario) How should you determine what controls from the baseline a given system or software package should receive?

A. Consult the custodians of the data.
B. Select based on the data classification of the data it stores or handles.
C. Apply the same controls to all systems.
D. Consult the business owner of the process the system or data supports.

**Correct Answer:** B

**Explanation:** The controls implemented from a security baseline should match the data classification of the data used or stored on the system. Custodians are trusted to ensure the day-to-day security of the data and should do so by ensuring that the baseline is met and maintained. Business owners often have a conflict of interest between functionality and data security, and of course, applying the same controls everywhere is expensive and may not meet business needs or be a responsible use of resources.

---

## Q26
**Question:** What problem with FTP and Telnet makes using SFTP and SSH better alternatives?

A. FTP and Telnet aren't installed on many systems.
B. FTP and Telnet do not encrypt data.
C. FTP and Telnet have known bugs and are no longer maintained.
D. FTP and Telnet are difficult to use, making SFTP and SSH the preferred solution.

**Correct Answer:** B

**Explanation:** FTP and Telnet do not provide encryption for the data they transmit and should not be used if they can be avoided. SFTP and SSH provide encryption to protect both the data they send and the credentials that are used to log in via both utilities.

---

## Q27
**Question:** The government defense contractor that Saria works for has recently shut down a major research project and is planning on reusing the hundreds of thousands of dollars of systems and data storage tapes used for the project for other purposes. When Saria reviews the company's internal processes, she finds that she can't reuse the tapes and that the manual says they should be destroyed. Why isn't Saria allowed to degauss and then reuse the tapes to save her employer money?

A. Data permanence may be an issue.
B. Data remanence is a concern.
C. The tapes may suffer from bitrot.
D. Data from tapes can't be erased by degaussing.

**Correct Answer:** B

**Explanation:** Many organizations require the destruction of media that contains data at higher levels of classification. Often the cost of the media is lower than the potential costs of data exposure, and it is difficult to guarantee that reused media doesn’t contain remnant data. Tapes can be erased by degaussing, but degaussing is not always fully effective. Bitrot describes the slow loss of data on aging media, while data permanence is a term sometimes used to describe the life span of data and media.

---

## Q28
**Question:** Information maintained about an individual that can be used to distinguish or trace their identity is known as what type of information?

A. Personally identifiable information (PII)
B. Personal health information (PHI)
C. Social Security number (SSN)
D. Secure identity information (SII)

**Correct Answer:** A

**Explanation:** NIST Special Publication 800-122 defines PII as any information that can be used to distinguish or trace an individual’s identity, such as name, Social Security number, date and place of birth, mother’s maiden name, biometric records, and other information that is linked or linkable to an individual such as medical, educational, financial, and employment information. PHI is health-related information about a specific person, Social Security numbers are issued to individuals in the United States, and SII is a made-up term.

---

## Q29
**Question:** What is the primary information security risk to data at rest?

A. Improper classification
B. Data breach
C. Decryption
D. Loss of data integrity

**Correct Answer:** B

**Explanation:** The biggest threat to data at rest is typically a data breach. Data at rest with a high level of sensitivity is often encrypted to help prevent this. Decryption is not as significant of a threat if strong encryption is used and encryption keys are well secured. Data integrity issues could occur, but proper backups can help prevent this, and of course data could be improperly classified, but this is not the primary threat to the data.

---

## Q30
**Question:** Full disk encryption like Microsoft's BitLocker is used to protect data in what state?

A. Data in transit
B. Data at rest
C. Unlabeled data
D. Labeled data

**Correct Answer:** B

**Explanation:** Full disk encryption only protects data at rest. Since it encrypts the full disk, it does not distinguish between labeled and unlabeled data.

---

## Q31
**Question:** Sue's employer has asked her to use an IPsec VPN to connect to its network. When Sue connects, what does the IPsec VPN allow her to do?

A. Send decrypted data over a public network and act like she is on her employer's internal network.
B. Create a private encrypted network carried via a public network and act like she is on her employer's internal network.
C. Create a virtual private network using TLS while on her employer's internal network.
D. Create a tunneled network that connects her employer's network to her internal home network

**Correct Answer:** B

**Explanation:** One way to use an IPsec VPN is to create a private, encrypted network (or tunnel) via a public network, allowing users to be a virtual part of their employer’s internal network. IPsec is distinct from TLS and provides encryption for confidentiality and integrity, and of course, in this scenario Sue is connecting to her employer’s network rather than the employer connecting to hers.

---

## Q32
**Question:** What is the primary purpose of data classification?

A. It quantifies the cost of a data breach.
B. It prioritizes IT expenditures.
C. It allows compliance with breach notification laws.
D. It identifies the value of the data to the organization.

**Correct Answer:** D

**Explanation:** Classification identifies the value of data to an organization. This can often help drive IT expenditure prioritization and could help with rough cost estimates if a breach occurred, but that’s not the primary purpose. Finally, most breach laws call out specific data types for notification rather than requiring organizations to classify data themselves.

---

## Q33
**Question:** Fred's organization allows downgrading of systems for reuse after projects have been finished and the systems have been purged. What concern should Fred raise about the reuse of the systems from his Top Secret classified project for a future project classified as Secret?

A. The Top Secret data may be commingled with the Secret data, resulting in a need to relabel the system.
B. The cost of the sanitization process may exceed the cost of new equipment.
C. The data may be exposed as part of the sanitization process.
D. The organization's DLP system may flag the new system due to the difference in data labels.

**Correct Answer:** B

**Explanation:** Downgrading systems and media is rare due to the difficulty of ensuring that sanitization is complete. The need to completely wipe (or destroy) the media that systems use means that the cost of reuse is often significant and may exceed the cost of purchasing a new system or media. The goal of purging is to ensure that no data remains, so commingling data should not be a concern, nor should the exposure of the data; only staff with the proper clearance should handle the systems! Finally, a DLP system should flag data based on labels, not on the system it comes from.

---

## Q34
**Question:** Which of the following concerns should not be part of the decision when classifying data?

A. The cost to classify the data
B. The sensitivity of the data
C. The amount of harm that exposure of the data could cause
D. The value of the data to the organization

**Correct Answer:** A

**Explanation:** Classification should be conducted based on the value of the data to the organization, its sensitivity, and the amount of harm that could result from exposure of the data. Cost should be considered when implementing controls and is weighed against the damage that exposure would create.

---

## Q35
**Question:** Which of the following is the least effective method of removing data from media?

A. Degaussing
B. Purging
C. Erasing
D. Clearing

**Correct Answer:** C

**Explanation:** Erasing, which describes a typical deletion process in many operating systems, typically removes only the link to the file and leaves the data that makes up the file itself. The data will remain in place but not indexed until the space is needed and it is overwritten. Degaussing works only on magnetic media, but it can be quite effective on it. Purging and clearing both describe more elaborate removal processes.

---

## Q36
**Question:** Match each of the numbered data elements shown here with one of the lettered categories. You may use the categories once, more than once, or not at all. If a data element matches more than one category, choose the one that is most specific.

Data elements:
1. Medical records
2. Credit card numbers
3. Social Security numbers
4. Driver's license numbers

Categories:
A. PCI DSS
B. PHI
C. PII

**Correct Answer:** 1=B, 2=A, 3=C, 4=C

**Explanation:** The data elements match with the categories as follows: Data elements 1.   Medical records: B. PHI. 2.   Credit card numbers: A. PCI DSS. 3.   Social Security numbers: C. PII. 4.   Driver’s license numbers: C. PII. Medical records are an example of protected health information (PHI). Credit card numbers are personally identifiable information (PII), but they are also covered by the Payment Card Industry Data Security Standard (PCI DSS), which is a more specific category governing only credit card information and is a better answer. Social Security numbers and driver’s license numbers are examples of PII.

---

**Scenario for Q37-39:** The healthcare company that Lauren works for handles HIPAA data as well as internal business data, protected health information, and day-to-day business communications. Its internal policy uses the following requirements for securing HIPAA data at rest and in transit. Confidential (HIPAA): encrypt at rest and in transit; full disk encryption required for all workstations; files can only be sent in encrypted form, and passwords must be transferred under separate cover; printed documents must be labeled with "HIPAA handling required." Private (PHI): encrypt at rest and in transit; PHI must be stored on secure servers, and copies should not be kept on local workstations; printed documents must be labeled with "Private." Sensitive (business confidential): encryption is recommended but not required. Public: information can be sent unencrypted.

---

## Q37
**Question:** (Lauren's HIPAA classification scenario) What encryption technology would be appropriate for HIPAA documents in transit?

A. BitLocker
B. DES
C. TLS
D. SSL

**Correct Answer:** C

**Explanation:** TLS is a modern encryption method used to encrypt and protect data in transit. BitLocker is a full disk encryption technology used for data at rest. DES and SSL are both outdated encryption methods and should not be used for data that requires high levels of security.

---

## Q38
**Question:** (Lauren's HIPAA classification scenario) Lauren's employer asks Lauren to classify patient X-ray data that has an internal patient identifier associated with it but does not have any way to directly identify a patient. The company's data owner believes that exposure of the data could cause damage (but not exceptional damage) to the organization. How should Lauren classify the data?

A. Public
B. Sensitive
C. Private
D. Confidential

**Correct Answer:** C

**Explanation:** We know that the data classification will not be the top level classification of “Confidential” because the loss of the data would not cause severe damage. This means we have to choose between private (PHI) and sensitive (confidential). Calling this private due to the patient’s personal health information fits the classification scheme, giving us the correct answer.

---

## Q39
**Question:** (Lauren's HIPAA classification scenario) What technology could Lauren's employer implement to help prevent confidential data from being emailed out of the organization?

A. DLP
B. IDS
C. A firewall
D. UDP

**Correct Answer:** A

**Explanation:** A data loss prevention (DLP) system or software is designed to identify labeled data or data that fits specific patterns and descriptions to help prevent it from leaving the organization. An IDS is designed to identify intrusions. Although some IDS systems can detect specific types of sensitive data using pattern matching, they have no ability to stop traffic. A firewall uses rules to control traffic routing, while UDP is a network protocol.

---

## Q40
**Question:** A U.S. government database contains Secret, Confidential, and Top Secret data. How should it be classified?

A. Top Secret
B. Confidential
C. Secret
D. Mixed classification

**Correct Answer:** A

**Explanation:** When data is stored in a mixed classification environment, it is typically classified based on the highest classification of data included. In this case, the US government’s highest classification is Top Secret. Mixed classification is not a valid classification in this scheme.

---

## Q41
**Question:** What tool is used to prevent employees who leave from sharing proprietary information with their new employers?

A. Encryption
B. NDA
C. Classification
D. Purging

**Correct Answer:** B

**Explanation:** A nondisclosure agreement, or NDA, is a legal agreement that prevents employees from sharing proprietary data with their new employers. Purging is used on media, while classification is used on data. Encryption can help secure data, but it doesn’t stop employees who can decrypt or copy the data from sharing it.

---

## Q42
**Question:** What encryption algorithm is used by both BitLocker and Microsoft's Encrypting File System?

A. Blowfish
B. Serpent
C. AES
D. 3DES

**Correct Answer:** C

**Explanation:** By default, BitLocker and Microsoft’s Encrypting File System (EFS) both use AES (Advanced Encryption Standard), which is the NIST-approved replacement for DES (Data Encryption Standard). Serpent was a competitor of AES, and 3DES was created as a possible replacement for DES.

---

## Q43
**Question:** Chris is responsible for his organization's security standards and has guided the selection and implementation of a security baseline for Windows PCs in his organization. How can Chris most effectively make sure that the workstations he is responsible for are being checked for compliance and that settings are being applied as necessary?

A. Assign users to spot-check baseline compliance.
B. Use Microsoft Group Policy.
C. Create startup scripts to apply policy at system start.
D. Periodically review the baselines with the data owner and system owners.

**Correct Answer:** B

**Explanation:** Group Policy provides the ability to monitor and apply settings in a security baseline. Manual checks by users and using startup scripts provide fewer reviews and may be prone to failure, while periodic review of the baseline won’t result in compliance being checked.

---

## Q44
**Question:** What term is used to describe a set of common security configurations, often provided by a third party?

A. Security policy
B. Baseline
C. DSS
D. NIST SP 800-53

**Correct Answer:** B

**Explanation:** A baseline is a set of security configurations that can be adopted and modified to fit an organization’s security needs. A security policy is written to describe an organization’s approach to security, while DSS is the second half of the Payment Card Industry Data Security Standard. The NIST SP-800 series of documents address computer security in a variety of areas.

---

## Q45
**Question:** What type of policy describes how long data is retained and maintained before destruction?

A. Classification
B. Audit
C. Record retention
D. Availability

**Correct Answer:** C

**Explanation:** Record retention policies describe how long an organization should retain data and may also specify how and when destruction should occur. Classification policies describe how and why classification should occur and who is responsible, while availability and audit policies may be created for specific purposes.

---

## Q46
**Question:** Which attack helped drive vendors to move away from SSL toward TLS-only by default?

A. POODLE
B. Stuxnet
C. BEAST
D. CRIME

**Correct Answer:** A

**Explanation:** The POODLE (or Padding Oracle On Downgraded Legacy Encryption) attack helped force the move from SSL 3.0 to TLS because it allowed attackers to easily access SSL encrypted messages. Stuxnet was a worm aimed at the Iranian nuclear program, while CRIME and BEAST were earlier attacks against SSL.

---

## Q47
**Question:** What security measure can provide an additional security control in the event that backup tapes are stolen or lost?

A. Keep multiple copies of the tapes.
B. Replace tape media with hard drives.
C. Use appropriate security labels.
D. Use AES-256 encryption.

**Correct Answer:** D

**Explanation:** Using strong encryption, like AES-256, can help ensure that loss of removable media like tapes doesn’t result in a data breach. Security labels may help with handling processes, but they won’t help once the media is stolen or lost. Having multiple copies will ensure that you can still access the data but won’t increase the security of the media. Finally, using hard drives instead of tape only changes the media type and not the risk from theft or loss.

---

## Q48
**Question:** Joe works at a major pharmaceutical research and development company and has been tasked with writing his organization's data retention policy. As part of its legal requirements, the organization must comply with the U.S. Food and Drug Administration's Code of Federal Regulations Title 21. To do so, it is required to retain records with electronic signatures. Why would a signature be part of a retention requirement?

A. It ensures that someone has reviewed the data.
B. It provides confidentiality.
C. It ensures that the data has not been changed.
D. It validates who approved the data.

**Correct Answer:** D

**Explanation:** Electronic signatures, as used in this rule, prove that the signature was provided by the intended signer. Electronic signatures as part of the FDA code are intended to ensure that electronic records are “trustworthy, reliable, and generally equivalent to paper records and handwritten signatures executed on paper.” Signatures cannot provide confidentiality or integrity and don’t ensure that someone has reviewed the data.

---

## Q49
**Question:** What protocol is preferred over Telnet for remote server administration via the command line?

A. SCP
B. SFTP
C. WDS
D. SSH

**Correct Answer:** D

**Explanation:** Secure Shell (SSH) is an encrypted protocol for remote login and command-line access. SCP and SFTP are both secure file transfer protocols, while WDS is the acronym for Windows Deployment Services, which provides remote installation capabilities for Windows operating systems.

---

## Q50
**Question:** What method uses a strong magnetic field to erase media?

A. Magwipe
B. Degaussing
C. Sanitization
D. Purging

**Correct Answer:** B

**Explanation:** Degaussing uses strong magnetic fields to erase magnetic media. Magwipe is a made-up term. Sanitization is a combination of processes used to remove data from a system or media to ensure that it cannot be recovered. Purging is a form of clearing used on media that will be reused in a lower classification or lower-security environment.

---

## Q51
**Question:** Steve is concerned about the fact that employees leaving his organization were often privy to proprietary information. Which one of the following controls is most effective against this threat?

A. Sanitization
B. NDAs
C. Clearing
D. Encryption

**Correct Answer:** B

**Explanation:** Nondisclosure agreements (NDAs) are used to enforce confidentiality agreements with employees and may remain in effect even after an employee leaves the organization. Other controls, such as sanitization, clearing, and encryption, would not be effective against information in an employee’s memory.

---

## Q52
**Question:** Alex works for a government agency that is required to meet U.S. federal government requirements for data security. To meet these requirements, Alex has been tasked with making sure data is identifiable by its classification level. What should Alex do to the data?

A. Classify the data.
B. Encrypt the data.
C. Label the data.
D. Apply DRM to the data.

**Correct Answer:** C

**Explanation:** Data labels are crucial to identify the classification level of information contained on the media. Digital rights management (DRM) tools provide ways to control how data is used, while encrypting it can help maintain the confidentiality and integrity of the data. Classifying the data is necessary to label it, but it doesn’t automatically place a label on the data.

---

## Q53
**Question:** Ben is following the National Institute of Standards and Technology (NIST) Special Publication 800-88 guidelines for sanitization and disposition. In that decision flowchart, media with a Moderate security categorization is first asked "Reuse Media?"; if no, the media is destroyed, and if yes, it is asked "Leaving Org Control?" — a No leads to Clear and a Yes leads to Purge. Every branch then feeds into Validate and finally Document before exit. He is handling information that his organization classified as sensitive, which is a moderate security categorization in the NIST model. If the media is going to be sold as surplus, what process does Ben need to follow?

A. Destroy, validate, document
B. Clear, purge, document
C. Purge, document, validate
D. Purge, validate, document

**Correct Answer:** D

**Explanation:** The NIST SP 800-88 process for sanitization and disposition shows that media that will be reused and was classified at a moderate level should be purged and then that purge should be validated. Finally, it should be documented.

---

## Q54
**Question:** What methods are often used to protect data in transit?

A. Telnet, ISDN, UDP
B. BitLocker, FileVault
C. AES, Serpent, IDEA
D. TLS, VPN, IPSec

**Correct Answer:** D

**Explanation:** Data in transit is data that is traversing a network or is otherwise in motion. TLS, VPNs, and IPsec tunnels are all techniques used to protect data in transit. AES, Serpent, and IDEA are all symmetric algorithms, while Telnet, ISDN, and UDP are all protocols. BitLocker and FileVault are both used to encrypt data, but they protect only stored data, not data in transit.

---

## Q55
**Question:** Which one of the following data roles bears ultimate organizational responsibility for data?

A. System owners
B. Business owners
C. Data owners
D. Mission owners

**Correct Answer:** C

**Explanation:** The data owner has ultimate responsibility for data belonging to an organization and is typically the CEO, president, or another senior employee. Business and mission owners typically own processes or programs. System owners own a system that processes sensitive data.

---

## Q56
**Question:** What U.S. government agency oversees compliance with the Privacy Shield framework for organizations wishing to use the personal data of EU citizens?

A. The FAA
B. The FDA
C. The DoD
D. The Department of Commerce

**Correct Answer:** D

**Explanation:** The US Department of Commerce oversees Privacy Shield. Only US organizations subject to the jurisdiction of the Federal Trade Commission (FTC) or US air carriers and ticket agents subject to the jurisdiction of the Department of Transportation (DOT) are permitted to participate in Safe Harbor.

---

**Scenario for Q57-59:** Chris has recently been hired into a new organization. The organization that Chris belongs to uses the following classification process: (1) Criteria are set for classifying data. (2) Data owners are established for each type of data. (3) Data is classified. (4) Required controls are selected for each classification. (5) Baseline security standards are selected for the organization. (6) Controls are scoped and tailored. (7) Controls are applied and enforced. (8) Access is granted and managed.

---

## Q57
**Question:** (Chris's classification process scenario) If Chris is one of the data owners for the organization, what steps in this process is he most likely responsible for?

A. He is responsible for steps 3, 4, and 5.
B. He is responsible for steps 1, 2, and 3.
C. He is responsible for steps 5, 6, and 7.
D. All of the steps are his direct responsibility.

**Correct Answer:** A

**Explanation:** Chris is most likely to be responsible for classifying the data that he owns as well as assisting with or advising the system owners on security requirements and control selection. In an organization with multiple data owners, Chris is unlikely to set criteria for classifying data on his own. As a data owner, Chris will also not typically have direct responsibility for scoping, tailoring, applying, or enforcing those controls.

---

## Q58
**Question:** (Chris's classification process scenario) Chris manages a team of system administrators. What data role are they fulfilling if they conduct steps 6, 7, and 8 of the classification process?

A. They are system owners and administrators.
B. They are administrators and custodians.
C. They are data owners and administrators.
D. They are custodians and users.

**Correct Answer:** B

**Explanation:** The system administrators are acting in the roles of data administrators who grant access and will also act as custodians who are tasked with the day-to-day application of security controls. They are not acting as data owners who own the data itself. Typically, system administrators are delegated authority by system owners, such as a department head, and of course they are tasked with providing access to users.

---

## Q59
**Question:** (Chris's classification process scenario) If Chris's company operates in the European Union and has been contracted to handle the data for a third party, what role is his company operating in when it uses this process to classify and handle data?

A. Business owners
B. Mission owners
C. Data processors
D. Data administrators

**Correct Answer:** C

**Explanation:** Third-party organizations that process personal data on behalf of a data controller are known as data processors. The organization that they are contracting with would act in the role of the business or mission owners, and others within Chris’s organization would have the role of data administrators, granting access as needed to the data based on their operational procedures and data classification.

---

## Q60
**Question:** Which of the following is not one of the European Union's General Data Protection Regulation (GDPR) principles?

A. Information must be processed fairly.
B. Information must be deleted within one year of acquisition.
C. Information must be maintained securely.
D. Information must be accurate.

**Correct Answer:** B

**Explanation:** The GDPR does include requirements that data be processed fairly, maintained securely, and maintained accurately. It does not include a requirement that information be deleted within one year, although it does specify that information should not be kept longer than necessary.

---

## Q61
**Question:** Ben's company, which is based in the European Union, hires a third-party organization that processes data for it. Who has responsibility to protect the privacy of the data and ensure that it isn't used for anything other than its intended purpose?

A. Ben's company is responsible.
B. The third-party data processor is responsible.
C. The data controller is responsible.
D. Both organizations bear equal responsibility.

**Correct Answer:** D

**Explanation:** Under EU regulations, both the organization sharing data and the third-party data processor bear responsibility for maintaining the privacy and security of personal information.

---

## Q62
**Question:** Major Hunter, a member of the armed forces, has been entrusted with information that, if exposed, could cause serious damage to national security. Under U.S. government classification standards, how should this data be classified?

A. Unclassified
B. Top Secret
C. Confidential
D. Secret

**Correct Answer:** D

**Explanation:** The U.S. government specifies Secret as the classification level for information that, if disclosed, could cause serious harm to national security. Top Secret is reserved for information that could cause exceptionally grave harm, while confidential data could be expected to cause less harm. Unclassified is not an actual classification but only indicates that the data may be released to unclassified individuals. Organizations may still restrict access to unclassified information.

---

## Q63
**Question:** When a computer is removed from service and disposed of, the process that ensures that all storage media has been removed or destroyed is known as what?

A. Sanitization
B. Purging
C. Destruction
D. Declassification

**Correct Answer:** A

**Explanation:** Sanitization is the combination of processes used to remove data from a system or media. When a PC is disposed of, sanitization includes the removal or destruction of drives, media, and any other storage devices it may have. Purging, destruction, and declassification are all other handling methods.

---

## Q64
**Question:** Linux systems that use bcrypt are using a tool based on what DES alternative encryption scheme?

A. 3DES
B. AES
C. Diffie-Hellman
D. Blowfish

**Correct Answer:** D

**Explanation:** Bcrypt is based on Blowfish (the b is a key hint here). AES and 3DES are both replacements for DES, while Diffie-Hellman is a protocol for key exchange.

---

## Q65
**Question:** Susan works in an organization that labels all removable media with the classification level of the data it contains, including public data. Why would Susan's employer label all media instead of labeling only the media that contains data that could cause harm if it was exposed?

A. It is cheaper to order all prelabeled media.
B. It prevents sensitive media from not being marked by mistake.
C. It prevents reuse of public media for sensitive data.
D. Labeling all media is required by HIPAA.

**Correct Answer:** B

**Explanation:** Requiring all media to have a label means that when unlabeled media is found, it should immediately be considered suspicious. This helps to prevent mistakes that might leave sensitive data unlabeled. Prelabeled media is not necessarily cheaper (nor may it make sense to buy!), while reusing public media simply means that it must be classified based on the data it now contains. HIPAA does not have specific media labeling requirements.

---

## Q66
**Question:** Data stored in RAM is best characterized as what type of data?

A. Data at rest
B. Data in use
C. Data in transit
D. Data at large

**Correct Answer:** B

**Explanation:** Data in use is data that is in a temporary storage location while an application or process is using it. Thus, data in memory is best described as data in use or ephemeral data. Data at rest is in storage, while data in transit is traveling over a network or other channel. Data at large is a made-up term.

---

## Q67
**Question:** The NIST SP 800-88 sample Certificate of Sanitization records the person performing sanitization, the media information, the sanitization details (method type, method used, tool used, verification method), the media destination, and a signature attesting the information is accurate — and then adds a separate VALIDATION block capturing a second person's name, title, organization, location, phone, signature, and date. What issue is that validation portion intended to help prevent?

A. Destruction
B. Reuse
C. Data remanence
D. Attribution

**Correct Answer:** C

**Explanation:** Validation processes are conducted to ensure that the sanitization process was completed, avoiding data remanence. A form like this one helps to ensure that each device has been checked and that it was properly wiped, purged, or sanitized. This can allow reuse, does not prevent destruction, and does not help with attribution, which is a concept used with encryption to prove who created or sent a file.

---

## Q68
**Question:** Why is declassification rarely chosen as an option for media reuse?

A. Purging is sufficient for sensitive data.
B. Sanitization is the preferred method of data removal.
C. It is more expensive than new media and may still fail.
D. Clearing is required first.

**Correct Answer:** C

**Explanation:** Ensuring that data cannot be recovered is difficult, and the time and effort required to securely and completely wipe media as part of declassification can exceed the cost of new media. Sanitization, purging, and clearing may be part of declassification, but they are not reasons that it is not frequently chosen as an option for organizations with data security concerns.

---

## Q69
**Question:** Incineration, crushing, shredding, and disintegration all describe what stage in the lifecycle of media?

A. Sanitization
B. Degaussing
C. Purging
D. Destruction

**Correct Answer:** D

**Explanation:** Destruction is the final stage in the lifecycle of media and can be done via disintegration, incineration, or a variety of other methods that result in the media and data being nonrecoverable. Sanitization is a combination of processes used when data is being removed from a system or media. Purging is an intense form of clearing, and degaussing uses strong magnetic fields to wipe data from magnetic media.

---

## Q70
**Question:** The European Union (EU) General Data Protection Regulation (GDPR) does not include which of the following key elements?

A. The need to collect information for specified, explicit, and legitimate purposes
B. The need to ensure that collection is limited to the information necessary to achieve the stated purpose
C. The need to protect data against accidental destruction
D. The need to encrypt information at rest

**Correct Answer:** D

**Explanation:** The GDPR does include the need to collect information for specified, explicit, and legitimate purposes; the need to ensure that collection is limited to the information necessary to achieve the stated purpose; and the need to protect data against accidental destruction. It does not include a specific requirement to encrypt information at rest.

---

## Q71
**Question:** Why might an organization use unique screen backgrounds or designs on workstations that deal with data of different classification levels?

A. To indicate the software version in use
B. To promote a corporate message
C. To promote availability
D. To indicate the classification level of the data or system

**Correct Answer:** D

**Explanation:** Visual indicators like a distinctive screen background can help employees remember what level of classification they are dealing with and thus the handling requirements that they are expected to follow.

---

## Q72
**Question:** Charles has been asked to downgrade the media used for storage of private data for his organization. What process should Charles follow?

A. Degauss the drives, and then relabel them with a lower classification level.
B. Pulverize the drives, and then reclassify them based on the data they contain.
C. Follow the organization's purging process, and then downgrade and replace labels.
D. Relabel the media, and then follow the organization's purging process to ensure that the media matches the label.

**Correct Answer:** C

**Explanation:** If an organization allows media to be downgraded, the purging process should be followed, and then the media should be relabeled. Degaussing may be used for magnetic media but won’t handle all types of media. Pulverizing would destroy the media, preventing reuse, while relabeling first could lead to mistakes that result in media that hasn’t been purged entering use.

---

## Q73
**Question:** Which of the following tasks are not performed by a system owner per NIST SP 800-18?

A. Develops a system security plan
B. Establishes rules for appropriate use and protection of data
C. Identifies and implements security controls
D. Ensures that system users receive appropriate security training

**Correct Answer:** B

**Explanation:** The data owner sets the rules for use and protection of data. The remaining options all describe tasks for the system owner, including implementation of security controls.

---

## Q74
**Question:** NIST SP 800-60 provides a process shown in a diagram to assess information systems. The diagram takes "Identify Information Systems" as a process input, then runs four steps — (1) Identify Information Types, (2) Select Provisional Impact Levels, (3) Review Provisional Impact Levels and Adjust/Finalize Information Impact Levels, and (4) Assign System Security Category — producing Security Categorization as an output, which feeds FIPS 200 / SP 800-53 Security Control Selection. What process does this diagram show?

A. Selecting a standard and implementing it
B. Categorizing and selecting controls
C. Baselining and selecting controls
D. Categorizing and sanitizing

**Correct Answer:** B

**Explanation:** In the NIST SP 800-60 diagram, the process determines appropriate categorization levels resulting in security categorization and then uses that as an input to determine controls. Standard selection would occur at an organizational level, while baselining occurs when systems are configured to meet a baseline. Sanitization would require the intentional removal of data from machines or media.

---

**Scenario for Q75-77:** The following diagram shows a typical workstation and server and their connections to each other and the internet. A user workstation is labelled A and a server is labelled E, with an Internet cloud labelled C. The network link from the workstation up to the Internet is labelled B, the link from the Internet down to the server is labelled D, and the direct link between the workstation and the server is labelled F.

---

## Q75
**Question:** (Workstation and server diagram scenario) Which letters on this diagram are locations where you might find data at rest?

A. A, B, and C
B. C and E
C. A and E
D. B, D, and F

**Correct Answer:** C

**Explanation:** A and E can both be expected to have data at rest. C, the Internet, is an unknown, and the data can’t be guaranteed to be at rest. B, D, and F are all data in transit across network links.

---

## Q76
**Question:** (Workstation and server diagram scenario) What would be the best way to secure data at points B, D, and F?

A. AES-256
B. SSL
C. TLS
D. 3DES

**Correct Answer:** C

**Explanation:** B, D, and F all show network links. Of the answers provided, Transport Layer Security (TLS) provides the best security for data in motion. AES-256 and 3DES are both symmetric ciphers and are more likely to be used for data at rest. SSL has been replaced with TLS and should not be a preferred solution.

---

## Q77
**Question:** (Workstation and server diagram scenario) What is the best way to secure files that are sent from workstation A via the internet service (C) to remote server E?

A. Use AES at rest at point A, and use TLS in transit via B and D.
B. Encrypt the data files and send them.
C. Use 3DES and TLS to provide double security.
D. Use full disk encryption at A and E, and use SSL at B and D.

**Correct Answer:** B

**Explanation:** Sending a file that is encrypted before it leaves means that exposure of the file in transit will not result in a confidentiality breach and the file will remain secure until decrypted at location E. Since answers A, C, and D do not provide any information about what happens at point C, they should be considered insecure, as the file may be at rest at point C in an unencrypted form.

---

## Q78
**Question:** Susan needs to provide a set of minimum security requirements for email. What steps should she recommend for her organization to ensure that the email remains secure?

A. All email should be encrypted.
B. All email should be encrypted and labeled.
C. Sensitive email should be encrypted and labeled.
D. Only highly sensitive email should be encrypted.

**Correct Answer:** C

**Explanation:** Encrypting and labeling sensitive email will ensure that it remains confidential and can be identified. Performing these actions only on sensitive email will reduce the cost and effort of encrypting all email, allowing only sensitive email to be the focus of the organization’s efforts. Only encrypting highly sensitive email not only skips labeling but might expose other classifications of email that shouldn’t be exposed.

---

## Q79
**Question:** What term describes the process of reviewing baseline security controls and selecting only the controls that are appropriate for the IT system you are trying to protect?

A. Standard creation
B. CIS benchmarking
C. Baselining
D. Scoping

**Correct Answer:** D

**Explanation:** Scoping is performed when you match baseline controls to the IT system you’re working to secure. Creation of standards is part of the configuration process and may involve the use of baselines. Baselining can mean the process of creating a security baseline or configuring systems to meet the baseline. CIS, the Center for Internet Security, provides a variety of security baselines.

---

## Q80
**Question:** What data role does a system that is used to process data have?

A. Mission owner
B. Data owner
C. Data processor
D. Custodian

**Correct Answer:** C

**Explanation:** Systems used to process data are data processors. Data owners are typically CEOs or other very senior staff, custodians are granted rights to perform day-to-day tasks when handling data, and mission owners are typically program or information system owners.

---

## Q81
**Question:** Which one of the following is not considered PII under U.S. federal government regulations?

A. Name
B. Social security number
C. Student ID number
D. ZIP code

**Correct Answer:** D

**Explanation:** Personally identifiable information includes any information that can uniquely identify an individual. This would include name, Social Security number, and any other unique identifier (including a student ID number). ZIP code, by itself, does not uniquely identify an individual.

---

## Q82
**Question:** What type of health information is the Health Insurance Portability and Accountability Act required to protect?

A. PII
B. PHI
C. SHI
D. HPHI

**Correct Answer:** B

**Explanation:** Protected health information, or PHI, includes a variety of data in multiple formats, including oral and recorded data, such as that created or received by healthcare providers, employers, and life insurance providers. PHI must be protected by HIPAA. PII is personally identifiable information. SHI and HPHI are both made-up acronyms.

---

## Q83
**Question:** What encryption algorithm would provide strong protection for data stored on a USB thumb drive?

A. TLS
B. SHA1
C. AES
D. DES

**Correct Answer:** C

**Explanation:** AES is a strong symmetric cipher that is appropriate for use with data at rest. SHA1 is a cryptographic hash, while TLS is appropriate for data in motion. DES is an outdated and insecure symmetric encryption method.

---

## Q84
**Question:** Lauren's multinational company wants to ensure compliance with the EU GDPR. Which principle of the GDPR states that the individual should have the right to receive personal information concerning himself or herself and share it with another data controller?

A. Onward transfer
B. Data integrity
C. Enforcement
D. Data portability

**Correct Answer:** D

**Explanation:** The principle of data portability says that the data subject has the right to receive personal information and to transfer that information to another data controller. The principle of data integrity states that data should be reliable and that information should not be used for purposes other than those that users are made aware of by notice and that they have accepted through choice. Enforcement is aimed at ensuring that compliance with principles is assured. Onward transfer limits transfers to other organizations that comply with the principles of notice and choice.

---

## Q85
**Question:** What is the best method to sanitize a solid-state drive (SSD)?

A. Clearing
B. Zero fill
C. Disintegration
D. Degaussing

**Correct Answer:** C

**Explanation:** Due to problems with remnant data, the US National Security Agency requires physical destruction of SSDs. This process, known as disintegration, results in very small fragments via a shredding process. Zero fill wipes a drive by replacing data with zeros, degaussing uses magnets to wipe magnetic media, and clearing is the process of preparing media for reuse.

---

**Scenario for Q86-88:** As shown in a security lifecycle diagram (loosely based on the NIST reference architecture), NIST uses a five-step process for risk management arranged in a cycle: Step 1 Categorize Systems and Data, Step 2 Select Security Controls, Step 3 Implement Security Controls, Step 4 Assess Security Controls, and Step 5 Monitor Security. Use your knowledge of data roles and practices to answer the following questions based on the NIST framework process.

---

## Q86
**Question:** (NIST security lifecycle scenario) What data role will own responsibility for step 1, the categorization of information systems; to whom will they delegate step 2; and what data role will be responsible for step 3?

A. Data owners, system owners, custodians
B. Data processors, custodians, users
C. Business owners, administrators, custodians
D. System owners, business owners, administrators

**Correct Answer:** A

**Explanation:** The data owner bears responsibility for categorizing information systems and delegates selection of controls to system owners, while custodians implement the controls. Users don’t perform any of these actions, while business owners are tasked with ensuring that systems are fulfilling their business purpose.

---

## Q87
**Question:** (NIST security lifecycle scenario) If the systems that are being assessed all handle credit card information (and no other sensitive data), at what step would the PCI DSS first play an important role?

A. Step 1
B. Step 2
C. Step 3
D. Step 4

**Correct Answer:** B

**Explanation:** PCI DSS provides a set of required security controls and standards. Step 2 would be guided by the requirements of PCI DSS. PCI DSS will not greatly influence step 1 because all of the systems handle credit card information, making PCI DSS apply to all systems covered. Steps 3 and 4 will be conducted after PCI DSS has guided the decisions in step 2.

---

## Q88
**Question:** (NIST security lifecycle scenario) What data security role is primarily responsible for step 5?

A. Data owners
B. Data processors
C. Custodians
D. Users

**Correct Answer:** C

**Explanation:** Custodians are tasked with the day-to-day monitoring of the integrity and security of data. Step 5 requires monitoring, which is a custodial task. A data owner may grant rights to custodians but will not be responsible for conducting monitoring. Data processors process data on behalf of the data controller, and a user simply uses the data via a computing system.

---

## Q89
**Question:** Susan's organization performs a zero fill on hard drives before they are sent to a third-party organization to be shredded. What issue is her organization attempting to avoid?

A. Data remanence while at the third-party site
B. Mishandling of drives by the third party
C. Classification mistakes
D. Data permanence

**Correct Answer:** B

**Explanation:** Susan’s organization is limiting its risk by sending drives that have been sanitized before they are destroyed. This limits the possibility of a data breach if drives are mishandled by the third party, allowing them to be stolen, resold, or simply copied. The destruction of the drives will handle any issues with data remanence, while classification mistakes are not important if the drives have been destroyed. Data permanence and the life span of the data are not important on a destroyed drive.

---

## Q90
**Question:** Embedded data used to help identify the owner of a file is an example of what type of label?

A. Copyright notice
B. DLP
C. Digital watermark
D. Steganography

**Correct Answer:** C

**Explanation:** A digital watermark is used to identify the owner of a file or to otherwise label it. A copyright notice provides information about the copyright asserted on the file, while data loss prevention (DLP) is a solution designed to prevent data loss. Steganography is the science of hiding information, often in images or files.

---

## Q91
**Question:** Retaining and maintaining information for as long as it is needed is known as what?

A. Data storage policy
B. Data storage
C. Asset maintenance
D. Record retention

**Correct Answer:** D

**Explanation:** Record retention is the process of retaining and maintaining information for as long as it is needed. A data storage policy describes how and why data is stored, while data storage is the process of actually keeping the data. Asset maintenance is a non-information-security-related process for maintaining physical assets.

---

## Q92
**Question:** Which of the following activities is not a consideration during data classification?

A. Who can access the data
B. What the impact would be if the data was lost or breached
C. How much the data cost to create
D. What protection regulations may be required for the data

**Correct Answer:** C

**Explanation:** The cost of the data is not directly included in the classification process. Instead, the impact to the organization if the data were exposed or breached is considered. Who can access the data and what regulatory or compliance requirements cover the data are also important considerations.

---

## Q93
**Question:** What type of encryption is typically used for data at rest?

A. Asymmetric encryption
B. Symmetric encryption
C. DES
D. OTP

**Correct Answer:** B

**Explanation:** Symmetric encryption like AES is typically used for data at rest. Asymmetric encryption is often used during transactions or communications when the ability to have public and private keys is necessary. DES is an outdated encryption standard, and OTP is the acronym for onetime password.

---

## Q94
**Question:** Which data role is tasked with granting appropriate access to staff members?

A. Data processors
B. Business owners
C. Custodians
D. Administrators

**Correct Answer:** D

**Explanation:** Administrators have the rights to assign permissions to access and handle data. Custodians are trusted with day-to-day data handling tasks. Business owners are typically system or project owners, and data processors are systems used to process data.

---

## Q95
**Question:** Which California law requires conspicuously posted privacy policies on commercial websites that collect the personal information of California residents?

A. The Personal Information Protection and Electronic Documents Act
B. The California Online Privacy Protection Act
C. California Online Web Privacy Act
D. California Civil Code 1798.82

**Correct Answer:** B

**Explanation:** The California Online Privacy Protection Act (COPPA) requires that operators of commercial websites and services post a prominently displayed privacy policy if they collect personal information on California residents. The Personal Information Protection and Electronic Documents Act is a Canadian privacy law, while California Civil Code 1798.82 is part of the set of California codes that requires breach notification. The California Online Web Privacy Act does not exist.

---

## Q96
**Question:** Fred is preparing to send backup tapes offsite to a secure third-party storage facility. What steps should Fred take before sending the tapes to that facility?

A. Ensure that the tapes are handled the same way the original media would be handled based on their classification.
B. Increase the classification level of the tapes because they are leaving the possession of the company.
C. Purge the tapes to ensure that classified data is not lost.
D. Decrypt the tapes in case they are lost in transit.

**Correct Answer:** A

**Explanation:** Tapes are frequently exposed due to theft or loss in transit. That means that tapes that are leaving their normal storage facility should be handled according to the organization’s classification schemes and handling requirements. Purging the tapes would cause the loss of data, while increasing the classification level of the tapes. The tapes should be encrypted rather than decrypted.

---

## Q97
**Question:** Which of the following does not describe data in motion?

A. Data on a backup tape that is being shipped to a storage facility
B. Data in a TCP packet
C. Data in an e-commerce transaction
D. Data in files being copied between locations

**Correct Answer:** A

**Explanation:** The correct answer is the tape that is being shipped to a storage facility. You might think that the tape in shipment is “in motion,” but the key concept is that the data is not being accessed and is instead in storage. Data in a TCP packet, in an e-commerce transaction, or in local RAM is in motion and is actively being used.

---

## Q98
**Question:** A new law is passed that would result in significant financial harm to your company if the data that it covers was stolen or inadvertently released. What should your organization do about this?

A. Select a new security baseline.
B. Relabel the data.
C. Encrypt all of the data at rest and in transit.
D. Review its data classifications and classify the data appropriately.

**Correct Answer:** D

**Explanation:** When the value of data changes due to legal, compliance, or business reasons, reviewing classifications and reclassifying the data is an appropriate response. Once the review is complete, data can be reclassified and handled according to its classification level. Simply relabeling the data avoids the classification process and may not result in the data being handled appropriately. Similarly, selecting a new baseline or simply encrypting the data may not handle all of the needs that the changes affecting the data create.

---

## Q99
**Question:** Ed has been asked to send data that his organization classifies as confidential and proprietary via email. What encryption technology would be appropriate to ensure that the contents of the files attached to the email remain confidential as they traverse the internet?

A. SSL
B. TLS
C. PGP
D. VPN

**Correct Answer:** C

**Explanation:** PGP, or Pretty Good Privacy (or its open-source alternative, GPG) provide strong encryption of files, which can then be sent via email. Email traverses multiple servers and will be unencrypted at rest at multiple points along its path as it is stored and forwarded to its destination.

---

## Q100
**Question:** Which mapping correctly matches data classifications between nongovernment and government classification schemes?

A. Top Secret - Confidential/Proprietary; Secret - Private; Confidential - Sensitive
B. Secret - Business confidential; Classified - Proprietary; Confidential - Business internal
C. Top Secret - Business sensitive; Secret - Business internal; Confidential - Business proprietary
D. Secret - Proprietary; Classified - Private; Unclassified - Public

**Correct Answer:** A

**Explanation:** While many nongovernment organizations create their own classification schemes, a common model with levels that align with the US government’s classification labels is shown here. In the given options, B and D do not match the US government’s Top Secret, Secret, Confidential scheme, and C incorrectly matches business proprietary data with confidential data as well as Top Secret data with business sensitive data. Business internal is often another term for business sensitive, meaning that it is used to match two classifications!

---
