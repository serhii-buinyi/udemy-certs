# Chapter 2: Cloud Data Security (Domain 2) — Questions, Answers, Explanations

Source: "CCSP Official (ISC)2 Practice Tests" (2018) — questions only. For personal study.
The book's answer key was not available: answers and explanations here are independently written.
Where you see "⚠️ Less certain", read the reason before relying on it.

---

## Q1
**Question:** In which of these options does the encryption engine reside within the application accessing the database?

A. Transparent encryption
B. Symmetric-key encryption
C. Application-level encryption
D. Homomorphic encryption

**Correct Answer:** C

**Explanation:** The locking machine lives inside the app, so data is already locked before it reaches the database, like sealing a letter before mailing it. The application encrypts selected values before passing them to storage. The database may then have limited ability to index or search those fields without special design.

---

## Q2
**Question:** You are the security team leader for an organization that has an infrastructure as a service (IaaS) production environment hosted by a cloud provider. You want to implement an event monitoring (security information and event management (SIEM)/security information management (SIM)/security event management (SEM)) solution in your production environment in order to acquire better data for security defenses and decisions. Which of the following is probably your most significant concern about implementing this solution in the cloud?

A. The solution should give you better analysis capability by automating a great deal of the associated tasks.
B. Dashboards produced by the tool are a flawless management benefit.
C. You will have to coordinate with the cloud provider to ensure that the tool is acceptable and functioning properly.
D. Senior management will be required to approve the acquisition and implementation of the tool.

**Correct Answer:** C

**Explanation:** In a rented house you ask the landlord before installing an alarm. In the cloud, the provider must agree and the tool must work there. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q3
**Question:** Which of the following is not a step in the crypto-shredding process?

A. Encrypt data with a particular encryption engine
B. Encrypt first resulting keys with another encryption engine
C. Save backup of second resulting keys
D. Destroy original second resulting keys

**Correct Answer:** C

**Explanation:** Crypto-shredding locks data, locks the key, and destroys the last key. Keeping a spare copy of that key would ruin the trick. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q4
**Question:** Which of the following sanitization methods is feasible for use in the cloud?

A. Crypto-shredding
B. Degaussing
C. Physical destruction
D. Overwriting

**Correct Answer:** A

**Explanation:** You can't smash or reliably overwrite someone else's machines. But you can lock the data and throw away the key, leaving only scribbles. Crypto-shredding makes encrypted content inaccessible by sanitizing the keys required to decrypt it. Any surviving usable key or plaintext backup can defeat the intended result.

---

## Q5
**Question:** Which of the following is not a method for enhancing data portability?

A. Crypto-shredding
B. Using standard data formats
C. Avoiding proprietary services
D. Favorable contract terms

**Correct Answer:** A

**Explanation:** Portability means moving your toys easily. Crypto-shredding destroys the toys, so it doesn't help you move. Crypto-shredding makes encrypted content inaccessible by sanitizing the keys required to decrypt it. Any surviving usable key or plaintext backup can defeat the intended result.

---

## Q6
**Question:** When implementing a digital rights management (DRM) solution in a cloud environment, which of the following does not pose an additional challenge for the cloud customer?

A. Users might be required to install a DRM agent on their local devices
B. DRM solutions might have difficulty interfacing with multiple different OSs and services
C. DRM solutions might have difficulty interacting with virtualized instances
D. Ownership of intellectual property might be difficult to ascertain

**Correct Answer:** D

**Explanation:** Finding out who owns an idea is equally hard everywhere, so the cloud doesn't add that problem. Agents, many systems and virtual machines do. Data portability depends on being able to export, interpret, and reuse the data elsewhere. A downloaded file can still be unusable without its schema or decoding software.

---

## Q7
**Question:** When implementing cryptography in a cloud environment, where is the worst place to store the keys?

A. With the cloud provider
B. Off the cloud, with the data owner
C. With a third-party provider, in key escrow
D. Anywhere but with the cloud provider

**Correct Answer:** A

**Explanation:** Don't leave your house key with the person you're locking out. Keys beside the data let the provider, or a thief there, open it. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q8
**Question:** Which of the following is not a security concern related to archiving data for long-term storage?

A. Long-term storage of the related cryptographic keys
B. Format of the data
C. Media the data resides on
D. Underground depth of the storage facility

**Correct Answer:** D

**Explanation:** How deep the storage cellar is doesn't matter. Having the key, a readable format and lasting media does. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q9
**Question:** Data dispersion is a cloud data security technique that is most similar to which legacy implementation?

A. Business continuity and disaster recovery (BCDR)
B. Redundant Array of Inexpensive Disks (RAID)
C. Software-defined networking (SDN)
D. Content delivery network (CDN)

**Correct Answer:** B

**Explanation:** RAID spreads pieces of data across several disks. Data dispersion does the same across the cloud, like hiding puzzle pieces in many boxes. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q10
**Question:** Data dispersion uses ________, where the legacy implementation was called “striping.”

A. Chunking
B. Vaulting
C. Lumping
D. Grouping

**Correct Answer:** A

**Explanation:** RAID cuts data into stripes; dispersion cuts it into chunks. Both mean cutting one big thing into smaller pieces. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q11
**Question:** Data dispersion uses ________, where the legacy implementation was called “parity bits.”

A. Smurfing
B. Snarfing
C. Erasure coding
D. Real-time bitlinking

**Correct Answer:** C

**Explanation:** Erasure coding adds smart extra pieces, so a lost puzzle piece can be rebuilt. RAID calls its helper pieces parity bits. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q12
**Question:** Data dispersion provides protection for all the following security aspects except ________.

A. Protecting confidentiality against external attack on the storage area
B. Loss of availability due to single storage device failure
C. Loss due to seizure by law enforcement in a multitenant environment
D. Protecting against loss due to user error

**Correct Answer:** D

**Explanation:** If a user deletes or changes something by mistake, the mistake is faithfully saved everywhere. Dispersion can't tell mistakes from wishes. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q13
**Question:** Your organization is migrating the production environment to an IaaS cloud implementation. Your users will need to be able to get access to their data, install programs, and partition memory space for their own purposes. You should configure the cloud memory as ________.

A. Object
B. Volume
C. Synthetic
D. Database

**Correct Answer:** B

**Explanation:** Volume storage is like being given your own empty drive: you can install programs and divide it up as you like. A block volume presents addressable blocks to a host. The guest operating system can format it with a file system and manage directories itself.

---

## Q14
**Question:** Your organization is migrating the production environment to an IaaS cloud implementation. Your users will need to be able to get access to their data and share data with other users in a defined, structured motif. You should configure the cloud memory as ________.

A. Object storage
B. Volume storage
C. Synthetic storage
D. Databases

**Correct Answer:** A

**Explanation:** Object storage keeps files in an organized folder tree that people can share, like a class library shelf.

**⚠️ Less certain:** Databases (D) also sounds right; the book's index points to object storage.

---

## Q15
**Question:** What is one of the benefits of implementing an egress monitoring solution?

A. Preventing DDoS attacks
B. Inventorying data assets
C. Interviewing data owners
D. Protecting against natural disasters

**Correct Answer:** B

**Explanation:** To guard what leaves, the tool first has to find and list what you have. That gives you an inventory, like counting toys before a trip. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q16
**Question:** Egress monitoring solutions usually include a function that ________.

A. Arbitrates contract breaches
B. Performs personnel evaluation reviews
C. Discovers data assets according to classification/categorization
D. Applies another level of access control

**Correct Answer:** C

**Explanation:** The guard needs to know which papers are secret. So the tool searches and recognizes data by its label or category. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q17
**Question:** Egress monitoring solutions usually include a function that ________.

A. Uses biometrics to scan users
B. Inspects incoming packets
C. Resides on client machines
D. Uses stateful inspection

**Correct Answer:** C

**Explanation:** A little helper program often sits on each user's computer, watching files that are about to leave. Egress is about outgoing, not incoming. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q18
**Question:** Digital rights management (DRM) solutions (sometimes referred to as information rights management, or IRM) can be used to protect all sorts of sensitive data but are usually particularly designed to secure ________.

A. Personally identifiable information (PII)
B. Intellectual property
C. Plans and policies
D. Marketing material

**Correct Answer:** B

**Explanation:** DRM guards creations like songs, books and movies. These are intellectual property. Rights management attaches usage conditions to protected content. A compatible client can enforce permissions such as viewing, printing, or access expiration after delivery.

---

## Q19
**Question:** Digital rights management (DRM) solutions (sometimes referred to as information rights management, or IRM) often protect unauthorized distribution of what type of intellectual property?

A. Patents
B. Trademarks
C. Personally identifiable information (PII)
D. Copyright

**Correct Answer:** D

**Explanation:** Copyright protects books, songs and films, and DRM stops people from copying them without permission. Copyright can protect original expression, such as software code, text, or artwork. Ownership and licensing determine who may exercise the applicable rights.

---

## Q20
**Question:** Which of the following characteristics is associated with digital rights management (DRM) solutions (sometimes referred to as information rights management, or IRM)?

A. Persistence
B. Influence
C. Resistance
D. Trepidation

**Correct Answer:** A

**Explanation:** Persistence means the lock travels with the file wherever it goes, like a name sewn into your coat. Rights management attaches usage conditions to protected content. A compatible client can enforce permissions such as viewing, printing, or access expiration after delivery.

---

## Q21
**Question:** Which of the following characteristics is associated with digital rights management (DRM) solutions (sometimes referred to as information rights management, or IRM)?

A. Automatic expiration
B. Multilevel aggregation
C. Enhanced detail
D. Broad spectrum

**Correct Answer:** A

**Explanation:** The permission can have an end date, like a movie rental that stops working after two days. Rights management attaches usage conditions to protected content. A compatible client can enforce permissions such as viewing, printing, or access expiration after delivery.

---

## Q22
**Question:** Which of the following characteristics is associated with digital rights management (DRM) solutions (sometimes referred to as information rights management, or IRM)?

A. Transparent encryption modification
B. Bilateral enhancement
C. Continuous audit trail
D. Encompassing flow

**Correct Answer:** C

**Explanation:** DRM writes down who opened what and when, like a visitor book that never stops. Useful records identify who performed which action, when it happened, and what resource was affected. Time synchronization and integrity protection make later reconstruction more reliable.

---

## Q23
**Question:** Which of the following characteristics is associated with digital rights management (DRM) solutions (sometimes referred to as information rights management, or IRM)?

A. Mapping to existing access control lists (ACLs)
B. Delineating biometric catalogs
C. Preventing multifactor authentication
D. Prohibiting unauthorized transposition

**Correct Answer:** A

**Explanation:** DRM can use the guest list you already have (the ACL) to decide who gets in, so you don't make a new list. Rights management attaches usage conditions to protected content. A compatible client can enforce permissions such as viewing, printing, or access expiration after delivery.

---

## Q24
**Question:** According to the (ISC)2 Cloud Secure Data Life Cycle, which phase comes soon after (or at the same time as) the Create phase?

A. Store
B. Use
C. Deploy
D. Archive

**Correct Answer:** A

**Explanation:** As soon as you draw a picture, you put it somewhere. Store happens right with or after Create. Classification early in the data life cycle lets later systems apply the right sharing and retention policies. Copies and archives also need those controls.

---

## Q25
**Question:** According to the (ISC)2 Cloud Secure Data Life Cycle, which phase comes immediately before the Share phase?

A. Create
B. Destroy
C. Use
D. Encrypt

**Correct Answer:** C

**Explanation:** The order is Create, Store, Use, Share, Archive, Destroy. Use comes just before Share. Classification early in the data life cycle lets later systems apply the right sharing and retention policies. Copies and archives also need those controls.

---

## Q26
**Question:** Why is the term (ISC) 2 Cloud Secure Data Life Cycle actually somewhat inaccurate?

A. The term is not used only by (ISC)2
B. Not all phases are secure
C. Not all phases take place in the cloud
D. It’s not actually a cycle

**Correct Answer:** D

**Explanation:** A cycle goes round like a wheel, but data ends at Destroy and doesn't start again. So it's really a line. Classification early in the data life cycle lets later systems apply the right sharing and retention policies. Copies and archives also need those controls.

---

## Q27
**Question:** According to the (ISC)2 Cloud Secure Data Life Cycle, in which phase should the process of categorization/classification of data occur?

A. Create
B. Store
C. Define
D. Use

**Correct Answer:** A

**Explanation:** Put the label on when the thing is made, like writing your name on your drawing right away. Then everyone knows how to protect it. Classification early in the data life cycle lets later systems apply the right sharing and retention policies. Copies and archives also need those controls.

---

## Q28
**Question:** Which of the following should occur during the final phase of the Cloud Secure Data Life Cycle?

A. Data dispersion
B. Crypto-shredding
C. Cryptoparsing
D. Cryptosporidium

**Correct Answer:** B

**Explanation:** The final phase is Destroy. In the cloud, the practical way is crypto-shredding: locking the data and losing the key forever. Crypto-shredding makes encrypted content inaccessible by sanitizing the keys required to decrypt it. Any surviving usable key or plaintext backup can defeat the intended result.

---

## Q29
**Question:** At what phase of the Cloud Secure Data Life Cycle does data enter long-term storage?

A. The first
B. The second
C. The fourth
D. The fifth

**Correct Answer:** D

**Explanation:** Count: Create 1, Store 2, Use 3, Share 4, Archive 5. Archive, the fifth, is long-term storage. Classification early in the data life cycle lets later systems apply the right sharing and retention policies. Copies and archives also need those controls.

---

## Q30
**Question:** What is a form of cloud storage where data is stored as objects, arranged in a hierarchal structure, like a file tree?

A. Volume storage
B. Databases
C. Content delivery network (CDN)
D. Object storage

**Correct Answer:** D

**Explanation:** A hierarchy of directories and filenames normally describes file storage. Object stores address objects by key and can present a folder-like view using prefixes. The wording of the object-storage choice can give the misleading impression that all object stores implement file systems.

---

## Q31
**Question:** What is a form of cloud storage where data is stored in a logical storage area assigned to the user but not necessarily physically attached or even geographically proximate to the compute node the user is utilizing?

A. Volume storage
B. Databases
C. Content delivery network (CDN)
D. Object storage

**Correct Answer:** A

**Explanation:** Volume storage acts like a disk drive given to you, even though the real disk may be far away. A block volume presents addressable blocks to a host. The guest operating system can format it with a file system and manage directories itself.

---

## Q32
**Question:** What is a form of cloud storage often used for streaming multimedia data to users?

A. Volume storage
B. Databases
C. Content delivery network (CDN)
D. Neutral storage

**Correct Answer:** C

**Explanation:** A CDN keeps copies of videos close to viewers, like ice cream trucks in every street instead of one far factory. Applications access block volumes by block address and objects by identifier. File storage exposes directory and filename operations; some object interfaces simulate folders with name prefixes.

---

## Q33
**Question:** What type of data storage is often used in PaaS arrangements?

A. Ephemeral
B. Database
C. Long-term
D. Nefarious

**Correct Answer:** B

**Explanation:** PaaS is for building apps, and apps need tidy tables to keep information. So databases are common there. Applications access block volumes by block address and objects by identifier. File storage exposes directory and filename operations; some object interfaces simulate folders with name prefixes.

---

## Q34
**Question:** What is a form of cloud data protection where data is spread across multiple storage devices/locations, similar to RAID in the legacy environment?

A. Infringing
B. Data dispersion
C. Voiding
D. Crypto-shredding

**Correct Answer:** B

**Explanation:** Pieces of data are spread over many places, like RAID. If one place breaks, you can still rebuild it. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q35
**Question:** Erasure coding, in the cloud, is similar to what element of RAID implementations in the legacy environment?

A. Deltas
B. Inversion
C. Parity bits
D. Transposition

**Correct Answer:** C

**Explanation:** Parity bits help rebuild a lost piece in RAID, and erasure coding does that job in the cloud. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q36
**Question:** DLP (data loss prevention or data leak protection) solutions are implemented in the hopes of securing ________.

A. Sensitive data that may leave the organization’s control
B. All data within the organization’s control
C. Data being processed by the organization’s users
D. Data that could be intercepted while out of the organization’s control

**Correct Answer:** A

**Explanation:** DLP is the guard at the exit making sure secret papers don't leave when they shouldn't. Outside the gate it can't help. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q37
**Question:** Which of the following will DLP solutions most likely not inspect?

A. Email content
B. FTP traffic
C. Material saved to portable media
D. VoIP conversations

**Correct Answer:** D

**Explanation:** DLP reads text in emails and files. Spoken calls are very hard for it to understand. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q38
**Question:** DLP solutions may use all the following techniques to identify sensitive data except ________.

A. Pattern matching
B. Inference
C. Keyword identification
D. Metadata tags

**Correct Answer:** B

**Explanation:** Inference means guessing from hints, which DLP isn't built to do. It matches patterns, looks for keywords and reads tags. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q39
**Question:** You are the security manager of a small firm that has just purchased a data loss prevention or data leak protection (DLP) solution to implement in your cloud-based production environment. In which of the following cases would you not have to get permission from the cloud provider to install and implement the tool?

A. If it’s hardware based and your production environment is in an IaaS model
B. If you purchased it from a vendor other than the cloud provider
C. If it’s software based and your production environment is in a PaaS model
D. If it affects all guest instances on any given host device

**Correct Answer:** B

**Explanation:** Where you bought it doesn't matter, so that reason alone needs no permission. Touching the provider's hardware, platform or other guests does.

**⚠️ Less certain:** The wording is unclear, but the other three clearly need permission.

---

## Q40
**Question:** You are the security manager of a small firm that has just purchased a DLP solution to implement in your cloud-based production environment. Before implementing the solution, what should you explain to senior management?

A. The additional risks of external attack associated with using the tool
B. The production impact it will have on the environment
C. What the price of the tool was
D. How the solution works

**Correct Answer:** B

**Explanation:** Tell the bosses that a guard checking every bag may make the line slower. They need to know how work will be affected. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q41
**Question:** You are the security manager of a small firm that has just purchased a DLP solution to implement in your cloud-based production environment. Which of these activities should you perform before deploying the tool?

A. Survey your company’s departments about the data under their control
B. Reconstruct your firewalls
C. Harden all your routers
D. Adjust the hypervisors

**Correct Answer:** A

**Explanation:** First ask each team what treasures they hold. The guard can't protect things nobody told it about. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q42
**Question:** You are the security manager of a small firm that has just purchased a DLP solution to implement in your cloud-based production environment. What should you expect immediately following the implementation of the DLP solution?

A. Immediate decrease in lost data
B. A series of false-positive indications
C. Increase in morale across the organization
D. Increase in gross revenue

**Correct Answer:** B

**Explanation:** A new guard dog barks at the mail carrier too. New DLP tools raise many false alarms until they're tuned. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q43
**Question:** You are the security manager of a small firm that has just purchased a DLP solution to implement in your cloud-based production environment. What should you not expect the tool to address?

A. Sensitive data sent inadvertently in user emails
B. Sensitive data captured by screen shots
C. Sensitive data moved to external devices
D. Sensitive data in the contents of files sent via FTP

**Correct Answer:** B

**Explanation:** A screenshot turns words into a picture, so the guard can't easily read it. Emails and copied files are easier to check. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q44
**Question:** You are the security manager of a small firm that has just purchased a DLP solution to implement in your cloud-based production environment. In order to get truly holistic coverage of your environment, you should be sure to include ________ as a step in the deployment process.

A. Getting signed user agreements from all users
B. Installation of the solution on all assets in the cloud data center
C. Adoption of the tool in all routers between your users and the cloud provider
D. All of your customers to install the tool

**Correct Answer:** A

**Explanation:** To watch everybody's devices, people have to agree to it first.

**⚠️ Less certain:** A is my best judgment: B isn't in a customer's power. The book could say B.

---

## Q45
**Question:** You are the security manager of a small firm that has just purchased a DLP solution to implement in your cloud-based production environment. In order to increase the security value of the DLP, you should consider combining it with ________.

A. Digital rights management (DRM) and security event and incident management (SIEM) tools
B. An investment in upgraded project management software
C. Digital insurance policies
D. The Uptime Institute’s Tier certification

**Correct Answer:** A

**Explanation:** DRM locks the treasures, SIEM listens for alarms and DLP guards the exit. Together they're a stronger team. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q46
**Question:** You are the security manager of a small firm that has just purchased a DLP solution to implement in your cloud-based production environment. You are interested in fielding the solution as an awareness tool, to optimize security for your organization through conditioning user behavior. You decide to set the solution to ________.

A. Suspend user accounts and notify the security office when it detects possible sensitive data egress attempted by a user
B. Halt the transaction and notify the user’s supervisor when the user attempts to transfer sensitive data
C. Query the user as to whether they intend to send sensitive data upon detection of an attempted transfer
D. Sever remote connections upon detection of a possible sensitive data transfer

**Correct Answer:** C

**Explanation:** Asking "are you sure?" teaches people to think before sending, like a friendly reminder instead of a punishment. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q47
**Question:** You are the security manager of a small firm that has just purchased a DLP solution to implement in your cloud-based production environment. You understand that all of the following aspects of cloud computing may make proper deployment of the DLP difficult or costly except ________.

A. Data will not remain in one place or form in the cloud
B. The cloud environment will include redundant and resilient architecture
C. There will be a deleterious impact on production when installing the DLP tool
D. You might not have sufficient proper administrative rights in the cloud infrastructure

**Correct Answer:** C

**Explanation:** Slowing down work when installing can happen anywhere, so it isn't a cloud feature. Moving data, spare copies and limited rights are cloud difficulties. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q48
**Question:** DLP solutions can aid all of the following security-related efforts except ________.

A. Access control
B. Egress monitoring
C. e-discovery/forensics
D. Data categorization/classification

**Correct Answer:** A

**Explanation:** DLP watches data leaving; it doesn't decide who may enter. That's access control. Egress controls observe data at a point where it leaves an endpoint or network. Detection depends on visibility into the content and on rules that recognize the sensitive material.

---

## Q49
**Question:** The cloud security professional should be aware that encryption will most likely be necessary in all the following aspects of a cloud deployment except ________.

A. Data at rest
B. Data in motion
C. Data in use
D. Data of relief

**Correct Answer:** D

**Explanation:** Data can be resting, moving or being used. "Data of relief" is a made-up phrase. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q50
**Question:** As with the legacy environment, cloud data encryption includes all the following elements except ________.

A. The user
B. The data itself
C. The encryption engine
D. The encryption keys

**Correct Answer:** A

**Explanation:** Encryption needs something to lock, a lock machine and a key. The person isn't a part of the lock. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q51
**Question:** Volume-storage encryption in an IaaS motif will protect against data loss due to all of the following activities except ________.

A. Physical loss or theft of a device
B. Disgruntled users
C. Malicious cloud administrators accessing the data
D. Virtual machine snapshots stolen from storage

**Correct Answer:** B

**Explanation:** A grumpy user who has the key can simply open the box. Encryption stops those without the key. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q52
**Question:** In an IaaS motif, all of the following are examples of object-storage encryption except ________.

A. File-level encryption
B. Digital rights management (DRM)
C. Application-level encryption
D. Transport Layer Security (TLS)

**Correct Answer:** D

**Explanation:** TLS protects data while it travels, like an armored truck. The other three protect the stored objects. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q53
**Question:** All of the following are database encryption options that could be used in a PaaS implementation except ________.

A. File-level encryption
B. Secure Sockets Layer (SSL)
C. Transparent encryption
D. Application-level encryption

**Correct Answer:** B

**Explanation:** SSL protects messages on the road, not things inside the database. The others lock the stored data. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q54
**Question:** In application-level encryption, where does the encryption engine reside?

A. In the application accessing the database
B. In the OS on which the application is run
C. Within the database accessed by the application
D. In the volume where the database resides

**Correct Answer:** A

**Explanation:** As the name says, the lock machine is in the application that uses the database. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q55
**Question:** Which of the following database encryption techniques can be used to encrypt specific tables within the database?

A. File-level encryption
B. Transparent encryption
C. Application-level encryption
D. Object-level encryption

**Correct Answer:** B

**Explanation:** Transparent encryption works inside the database and can lock just chosen tables, like locking one drawer in a cabinet. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q56
**Question:** Which of the following database encryption motifs makes it difficult to perform database functions (searches, indexing, etc.)?

A. File-level encryption
B. Transparent encryption
C. Application-level encryption
D. Volume encryption

**Correct Answer:** C

**Explanation:** If the app scrambles everything first, the database sees only gibberish and can't search or sort it. The application encrypts selected values before passing them to storage. The database may then have limited ability to index or search those fields without special design.

---

## Q57
**Question:** According to (ISC)2 , where should the cloud customer’s encryption keys be stored?

A. With the cloud customer
B. With a third-party provider
C. At the cloud provider data center
D. Anywhere but with the cloud provider

**Correct Answer:** D

**Explanation:** Keep your keys anywhere except with the one who holds your locked box. Home or a trusted friend is fine. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q58
**Question:** Which of the following is not used to determine data retention requirements?

A. Legislation
B. Business needs
C. Average media longevity
D. Contracts

**Correct Answer:** C

**Explanation:** How long a disk lasts doesn't tell you how long you must keep things. Laws, contracts and business needs do. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q59
**Question:** Event monitoring tools (solutions variously referred to as SIEM/SEM/SIM) can aid in which of the following efforts?

A. External hacking detection
B. Prediction of physical device theft
C. Data classification/categorization issues
D. Social engineering attacks

**Correct Answer:** A

**Explanation:** Event tools read many logs and notice odd knocks on your door, such as hackers trying to get in. A SIEM can correlate unusual events only after the relevant source is connected. For example, a temperature alarm can become a security event when the facilities system forwards its readings.

---

## Q60
**Question:** Event monitoring tools (solutions variously referred to as SIEM/SEM/SIM) can aid in which of the following efforts?

A. Detecting untrained personnel
B. Predicting system outages
C. Sending alerts for conflicts of interest
D. Enforcing mandatory vacation

**Correct Answer:** B

**Explanation:** If a machine starts coughing in the logs, the tool can warn it may soon break down. A SIEM can correlate unusual events only after the relevant source is connected. For example, a temperature alarm can become a security event when the facilities system forwards its readings.

---

## Q61
**Question:** Event monitoring tools (solutions variously referred to as SIEM/SEM/SIM) can aid in which of the following efforts?

A. Reducing workload for production personnel
B. Decreasing size of log files
C. Optimizing performance
D. Ensuring adequate lighting of workspaces

**Correct Answer:** C

**Explanation:** Logs also show what is slow, so you can make things run faster. A SIEM can correlate unusual events only after the relevant source is connected. For example, a temperature alarm can become a security event when the facilities system forwards its readings.

---

## Q62
**Question:** Event monitoring tools (solutions variously referred to as SIEM/SEM/SIM) can aid in which of the following efforts?

A. Detecting ambient heating/ventilation/air conditioning (HVAC) problems
B. Ensuring proper cloud migration
C. Deciding risk parameters
D. Protecting all physical entry points against the threat of fire

**Correct Answer:** A

**Explanation:** A monitoring system can detect an HVAC problem if it receives environmental sensor events. The question asks what monitoring can aid. A SIEM can correlate unusual events only after the relevant source is connected. For example, a temperature alarm can become a security event when the facilities system forwards its readings.

---

## Q63
**Question:** In addition to predictive capabilities, event monitoring tools (solutions variously referred to as SIEM/SEM/SIM) are instrumental in what other security function?

A. Personnel safety
B. Vehicle tracking
C. Incident evidence
D. Acoustic dampening

**Correct Answer:** C

**Explanation:** Logs are like footprints after a cookie theft. They help prove what happened and who did it. Event correlation combines records from several sources using fields such as time, account, and device identifier. A SIEM can detect only conditions represented in the telemetry it receives.

---

## Q64
**Question:** Which of the following is one of the benefits of event monitoring tools (solutions variously referred to as SIEM/SEM/SIM)?

A. Greater physical security
B. Psychological deterrence
C. Cost savings
D. More logs can be reviewed, at faster speeds

**Correct Answer:** D

**Explanation:** A machine reads thousands of log pages in seconds, much more than tired people could. Event correlation combines records from several sources using fields such as time, account, and device identifier. A SIEM can detect only conditions represented in the telemetry it receives.

---

## Q65
**Question:** As in the legacy environment, proper key management is crucial in the cloud. Which of the following principles is not true regarding key management?

A. It is good practice to introduce pseudorandom numbers when generating keys
B. Public keys should never be shared with anyone
C. Losing the keys is equivalent to losing the data
D. Symmetric keys should be passed out of band

**Correct Answer:** B

**Explanation:** Public keys are meant to be shared; that's why they're called public. Only private keys stay secret. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q66
**Question:** Which of the following is a good business case for the use of data masking?

A. The shipping department should get only a masked version of the customer’s address
B. The customer service department should get only a masked version of the customer’s Social Security number
C. The billing department should get only a masked version of the customer’s credit card number
D. The Human Resources department should get only a masked version of the employee’s driver’s license number

**Correct Answer:** B

**Explanation:** The helper needs just a few digits to check who you are, not your whole secret number. Shipping needs the full address, and billing needs the card. Static masking creates a separate dataset with substituted values, which is useful in testing. Dynamic masking changes the view returned to a particular user while retaining the original data.

---

## Q67
**Question:** All of the following are methods of data masking suggested by the (ISC)2 CBK except ________.

A. Random substitution
B. Algorithmic substitution
C. Deletion
D. Conflation

**Correct Answer:** D

**Explanation:** Conflation means mixing ideas together; it's not a masking method. Substitution and deletion are. Static masking creates a separate dataset with substituted values, which is useful in testing. Dynamic masking changes the view returned to a particular user while retaining the original data.

---

## Q68
**Question:** If data masking is being performed for software testing purposes, which of the following is not a good masking technique to use?

A. Random substitution
B. Shuffling
C. Deletion
D. Algorithmic substitution

**Correct Answer:** C

**Explanation:** Testing needs pretend data that looks real. If you simply erase it, there's nothing to test with. Static masking creates a separate dataset with substituted values, which is useful in testing. Dynamic masking changes the view returned to a particular user while retaining the original data.

---

## Q69
**Question:** For which use case would it probably be best to use static masking?

A. Creating a test environment for a new application
B. Allowing a customer service representative limited access to account data
C. Providing detailed reports to regulators
D. Notifying shareholders

**Correct Answer:** A

**Explanation:** Static masking makes a separate disguised copy. That's perfect for test rooms where the real data isn't needed. Static masking creates a separate dataset with substituted values, which is useful in testing. Dynamic masking changes the view returned to a particular user while retaining the original data.

---

## Q70
**Question:** For which use case would it probably be best to use dynamic masking?

A. Creating a test environment for a new application
B. Allowing a customer service representative limited access to account data
C. Sending incident response notifications
D. Implementing business continuity and disaster recovery (BCDR)

**Correct Answer:** B

**Explanation:** Dynamic masking covers data live as each person looks, like a sticker over part of the number for the helper on the phone. Static masking creates a separate dataset with substituted values, which is useful in testing. Dynamic masking changes the view returned to a particular user while retaining the original data.

---

## Q71
**Question:** What is one possible risk associated with the use of algorithmic masking for obscuring a data set?

A. You could corrupt the production data.
B. The data could be subject to easy inadvertant disclosure.
C. Algorithms are two-way operations.
D. A null set has no test value.

**Correct Answer:** C

**Explanation:** If a rule can scramble the data, the same rule run backwards may unscramble it. A clever thief could do that. Static masking creates a separate dataset with substituted values, which is useful in testing. Dynamic masking changes the view returned to a particular user while retaining the original data.

---

## Q72
**Question:** ________ is a direct identifier, and ________ is an indirect identifier.

A. Username; password
B. User’s name; user’s age
C. User’s IP address; user’s MAC address
D. Location; income level

**Correct Answer:** B

**Explanation:** A name points right at you. An age only gives a clue, and many clues are needed to find you. A direct identifier can point to one person on its own. Indirect identifiers such as location and date can identify someone when combined, so deleting a name alone may be insufficient.

---

## Q73
**Question:** Anonymization is the process of removing ________ from data sets.

A. Access
B. Cryptographic keys
C. Numeric values
D. Identifying information

**Correct Answer:** D

**Explanation:** Anonymizing is rubbing out anything that tells who the person is, like removing name tags. A direct identifier can point to one person on its own. Indirect identifiers such as location and date can identify someone when combined, so deleting a name alone may be insufficient.

---

## Q74
**Question:** Tokenization is a method of obscuring data that, other than encryption, can be used to comply with ________ standards.

A. Gramm-Leach-Bliley Act (GLBA)
B. Payment Card Industry (PCI)
C. Child Online Protection Act (COPA)
D. Sarbanes-Oxley Act (SOX)

**Correct Answer:** B

**Explanation:** Card rules (PCI) allow swapping real card numbers for tokens, like using arcade tokens instead of money. Tokenization substitutes a value that has limited usefulness outside its intended context. Protecting the lookup or detokenization service is essential because it can recover the original value.

---

## Q75
**Question:** Tokenization requires at least ________ database(s).

A. One
B. Two
C. Three
D. Four

**Correct Answer:** B

**Explanation:** One box holds the real data and another holds the tokens. If they were together, the trick wouldn't work. Tokenization substitutes a value that has limited usefulness outside its intended context. Protecting the lookup or detokenization service is essential because it can recover the original value.

---

## Q76
**Question:** Data owners might consider using tokenization for all of the following reasons except ________.

A. Regulatory or contractual compliance
B. Inference
C. Reduced cost of compliance
D. Mitigating risk from data lost to intrusion

**Correct Answer:** B

**Explanation:** Inference is guessing secrets from clues, a danger and not a reason to tokenize. The others are good reasons. Tokenization substitutes a value that has limited usefulness outside its intended context. Protecting the lookup or detokenization service is essential because it can recover the original value.

---

## Q77
**Question:** Bit-splitting, also known as data dispersion, might be thought of as ________ in the cloud.

A. RAID
B. BIOS
C. DDoS
D. SYN-ACK

**Correct Answer:** A

**Explanation:** RAID spreads data on several disks; bit-splitting spreads it over the cloud. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q78
**Question:** Bit-splitting also provides security against data breaches by ________.

A. Removing all access to unauthorized parties
B. Ensuring that an unauthorized user only gets a useless fragment of data
C. Moving data across jurisdictional boundaries
D. Tracking all incoming access requests

**Correct Answer:** B

**Explanation:** A thief steals one puzzle piece and can't see the picture. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q79
**Question:** If bit-splitting is used to store data sets across multiple jurisdictions, how may this enhance security?

A. By making seizure of data by law enforcement more difficult
B. By hiding it from attackers in a specific jurisdiction
C. By ensuring that users can only accidentally disclose data to one geographic area
D. By restricting privilege user access

**Correct Answer:** A

**Explanation:** If pieces sit in many countries, police in one country can't easily grab the whole thing. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q80
**Question:** Which of the following is a possible negative aspect of bit-splitting?

A. Less security
B. Greatest risk of unauthorized access
C. Significantly greater processing overhead
D. Violating regulatory compliance

**Correct Answer:** C

**Explanation:** Cutting, scrambling and gluing pieces back takes a lot of computer effort, which can make it slower. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q81
**Question:** Which of the following is a possible negative aspect of bit-splitting?

A. It may require trust in additional third parties beyond the primary cloud service provider.
B. There may be cause for management concern that the technology will violate internal policy.
C. Users will have far greater difficulty understanding the implementation.
D. Limited vendors make acquisition and support challenging.

**Correct Answer:** A

**Explanation:** Pieces may sit with several companies, so you have to trust more than one helper. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q82
**Question:** Which of the following is a possible negative aspect of bit-splitting?

A. Greater chance of physical theft of assets
B. Loss of public image
C. Some risk to availability, depending on the implementation
D. A small fire hazard

**Correct Answer:** C

**Explanation:** If too many pieces can't be reached, you can't rebuild the picture. It depends on how it was set up. Dispersion distributes fragments across locations. The reconstruction threshold determines how many fragments must remain available to recover the original.

---

## Q83
**Question:** Which of the following is a theoretical technology that is intended to allow encrypted material to be processed and manipulated without decrypting it first?

A. Inverse postulation
B. Homomorphic encryption
C. Didactic alignment
D. Obverse reinstantiation

**Correct Answer:** B

**Explanation:** Homomorphic encryption is like doing a puzzle inside a locked glove box: you work on it without opening it. Supported calculations take place directly on ciphertext. Decrypting the output yields the corresponding result without revealing the original input to the party doing the calculation.

---

## Q84
**Question:** Which of the following is a data discovery approach used by e-commerce retailers to discern and predict shoppers’ needs?

A. Big data
B. Real-time analytics
C. Agile analytics
D. Agile business intelligence

**Correct Answer:** B

**Explanation:** Real-time analytics watches shoppers right now and quickly suggests things they may like. Historical analysis describes patterns in existing observations. Predictive analysis uses those patterns to estimate likely future behavior; the forecast still needs validation against actual outcomes.

---

## Q85
**Question:** Which of the following is a data discovery approach that offers insight to trends of trends, using both historical and predictive approaches?

A. Obverse polyglotism
B. Big data
C. Real-time analytics
D. Agile analytics/business intelligence

**Correct Answer:** D

**Explanation:** Agile analytics and business intelligence look back and look ahead in quick steps, to find patterns in patterns. Historical analysis describes patterns in existing observations. Predictive analysis uses those patterns to estimate likely future behavior; the forecast still needs validation against actual outcomes.

---

## Q86
**Question:** Which of the following is not a data discovery technique?

A. Metadata
B. Labels
C. Content analysis
D. Data hover

**Correct Answer:** D

**Explanation:** "Data hover" is made up. Real searches use metadata, labels or the content itself. Metadata and labels describe an item without requiring a full content scan. Content inspection can uncover sensitive fields that were mislabeled, but requires access to readable content.

---

## Q87
**Question:** Which of the following data discovery techniques involves using extra information automatically appended/included with the intended data when the data is created?

A. Metadata
B. Labels
C. Content analysis
D. Data hover

**Correct Answer:** A

**Explanation:** Metadata is the automatic note about data, like a photo storing the date it was taken. Metadata and labels describe an item without requiring a full content scan. Content inspection can uncover sensitive fields that were mislabeled, but requires access to readable content.

---

## Q88
**Question:** When labeling is used as a data discovery technique, who should be applying the labels?

A. The security office
B. Users
C. Data owners
D. Regulators

**Correct Answer:** C

**Explanation:** The owner knows the data best, so the owner puts on the label, like you naming your own drawings. Metadata and labels describe an item without requiring a full content scan. Content inspection can uncover sensitive fields that were mislabeled, but requires access to readable content.

---

## Q89
**Question:** When data labels are being used in an environment (for discovery and other purposes), when should the labels be applied?

A. During the risk assessment
B. As part of the business impact analysis (BIA)
C. At collection/creation
D. When the discovery tools are implemented

**Correct Answer:** C

**Explanation:** Put on the label when the data is born. Later you may forget. Metadata and labels describe an item without requiring a full content scan. Content inspection can uncover sensitive fields that were mislabeled, but requires access to readable content.

---

## Q90
**Question:** Which of the following tools might be useful in data discovery efforts that are based on content analysis?

A. DLP
B. Digital Rights Management (DRM)
C. iSCSI
D. Fibre Channel over Ethernet (FCoE)

**Correct Answer:** A

**Explanation:** DLP already reads inside files to find secrets, so it helps with searching by content. Data loss prevention can inspect attempted transfers and apply rules based on sensitive content, labels, or destination. It needs visibility at the point where the transfer takes place.

---

## Q91
**Question:** All of the following might be used as data discovery characteristics in a content-analysis-based data discovery effort except ________.

A. Keywords
B. Pattern-matching
C. Frequency
D. Inheritance

**Correct Answer:** D

**Explanation:** Content analysis looks at words, patterns and how often they appear. Inheritance isn't something you read in the content. Metadata and labels describe an item without requiring a full content scan. Content inspection can uncover sensitive fields that were mislabeled, but requires access to readable content.

---

## Q92
**Question:** What is the risk to the organization posed by dashboards that display data discovery results?

A. Increased chance of external penetration
B. Flawed management decisions based on massaged displays
C. Higher likelihood of inadvertent disclosure
D. Raised incidence of physical theft

**Correct Answer:** B

**Explanation:** A pretty chart can hide the messy truth. Bosses may choose badly if the picture was polished too much. Discovery can inspect content, metadata, and existing labels. Validate a sample of results because an incorrect label can propagate into access, retention, or audit decisions.

---

## Q93
**Question:** Which of these is most likely to have the greatest negative impact on data discovery effort?

A. Bandwidth latency issues
B. Poor physical security of the data center
C. Severe statutory regulation
D. Inaccurate or incomplete data

**Correct Answer:** D

**Explanation:** If the labels and data are wrong or missing, you'll find wrong things, like using a broken map. Discovery can inspect content, metadata, and existing labels. Validate a sample of results because an incorrect label can propagate into access, retention, or audit decisions.

---

## Q94
**Question:** Cloud customers performing data discovery efforts will have to ensure that the cloud provider attends to all of the following requirements except ________.

A. Allowing sufficient access to large volumes of data
B. Preserving metadata tags
C. Assigning labels
D. Preserving and maintaining the data

**Correct Answer:** C

**Explanation:** Labeling is the customer's job as owner. The provider just needs to keep the data and its tags safe. Discovery can inspect content, metadata, and existing labels. Validate a sample of results because an incorrect label can propagate into access, retention, or audit decisions.

---

## Q95
**Question:** Where should the cloud provider’s data discovery requirements be listed?

A. NIST SP 800-53
B. Applicable laws and regulations
C. PCI DSS
D. The managed services contract and SLA

**Correct Answer:** D

**Explanation:** Promises between you and the provider go in the contract and the SLA. If it isn't written down, you can't count on it. Discovery can inspect content, metadata, and existing labels. Validate a sample of results because an incorrect label can propagate into access, retention, or audit decisions.

---

## Q96
**Question:** Who will determine data classifications for the cloud customer?

A. The cloud provider
B. NIST
C. Regulators
D. The cloud customer

**Correct Answer:** D

**Explanation:** It's your data, so you decide how secret it is. Classification has a practical consequence only when an organization maps the category to handling rules, such as who may read the data and how it must be stored.

---

## Q97
**Question:** An organization’s data classification scheme must include which of the following categories?

A. File size
B. Origin of the data
C. Sensitivity of the data
D. Whatever the data owner decides

**Correct Answer:** D

**Explanation:** There's no fixed list. The owner decides which categories make sense.

**⚠️ Less certain:** Sensitivity (C) is the commonest category, but "must" makes D the best fit.

---

## Q98
**Question:** Classification is usually considered a facet of data ________.

A. Security
B. Labeling
C. Control
D. Markup

**Correct Answer:** A

**Explanation:** Data classification guides the selection of security controls. Labeling records or communicates an assigned classification. Classification has a practical consequence only when an organization maps the category to handling rules, such as who may read the data and how it must be stored.

---

## Q99
**Question:** Data classification can be ________ or ________.

A. Inverse or obverse
B. Automatic or manual
C. Correct or incorrect
D. Diurnal or nocturnal

**Correct Answer:** B

**Explanation:** A computer can sort it by rule (automatic) or a person can (manual). Classification has a practical consequence only when an organization maps the category to handling rules, such as who may read the data and how it must be stored.

---

## Q100
**Question:** Data may need to be reclassified for all the following reasons except ________.

A. Color change
B. Time
C. Repurposing
D. Transfer of ownership

**Correct Answer:** A

**Explanation:** Painting data another color changes nothing. Time passing, new uses or new owners can change how secret it is. Classification has a practical consequence only when an organization maps the category to handling rules, such as who may read the data and how it must be stored.

---

## Q101
**Question:** Proper ________ need to be assigned to each data classification/category.

A. Dollar values
B. Metadata
C. Security controls
D. Policies

**Correct Answer:** C

**Explanation:** Each box gets the lock it needs: strong for secrets, light for ordinary things. Classification has a practical consequence only when an organization maps the category to handling rules, such as who may read the data and how it must be stored.

---

## Q102
**Question:** Data transformation in a cloud environment should be of great concern to organizations considering cloud migration because ________ could affect data classification processes/implementations.

A. Multitenancy
B. Virtualization
C. Remote access
D. Physical distance

**Correct Answer:** B

**Explanation:** Turning real machines into virtual ones changes the form of the data, so old labels may get lost or stop fitting. A hypervisor lets several isolated guests share a physical host. This raises utilization but makes host capacity and management privileges important shared dependencies.

---

## Q103
**Question:** Who is ultimately responsible for a data breach that includes personally identifiable information (PII), in the event of negligence on the part of the cloud provider?

A. The user
B. The subject
C. The cloud provider
D. The cloud customer

**Correct Answer:** D

**Explanation:** You can hire a babysitter, but you're still the parent. The customer remains responsible for the data. The subject is the person identified by the information. In a typical hosted arrangement the customer decides its business purpose and the provider processes it under instructions.

---

## Q104
**Question:** In a personally identifiable information (PII) context, who is the subject?

A. The cloud customer
B. The cloud provider
C. The regulator
D. The individual

**Correct Answer:** D

**Explanation:** The subject is the person the information is about, like you in your own photo. The subject is the person identified by the information. In a typical hosted arrangement the customer decides its business purpose and the provider processes it under instructions.

---

## Q105
**Question:** In a personally identifiable information (PII) context, who is the processor?

A. The cloud customer
B. The cloud provider
C. The regulator
D. The individual

**Correct Answer:** B

**Explanation:** The processor works on data for someone else. In the cloud, that's the provider. The subject is the person identified by the information. In a typical hosted arrangement the customer decides its business purpose and the provider processes it under instructions.

---

## Q106
**Question:** In a personally identifiable information (PII) context, who is the controller?

A. The cloud customer
B. The cloud provider
C. The regulator
D. The individual

**Correct Answer:** A

**Explanation:** The controller decides why and how the data is used. That's the customer. The subject is the person identified by the information. In a typical hosted arrangement the customer decides its business purpose and the provider processes it under instructions.

---

## Q107
**Question:** In a personally identifiable information (PII) context, which of the following is not normally considered “processing”?

A. Storing
B. Viewing
C. Destroying
D. Printing

**Correct Answer:** B

**Explanation:** Just looking is the mildest action, so the book treats it as not processing.

**⚠️ Less certain:** Under GDPR even viewing counts as processing; this is the intended exam answer only.

---

## Q108
**Question:** Which of the following countries does not have a national privacy law that concerns personally identifiable information (PII) and applies to all entities?

A. Argentina
B. The United States
C. Italy
D. Australia

**Correct Answer:** B

**Explanation:** The US has separate rules for health, banks and children but, in the book's view, no one national privacy law for everyone. Determine who decides the purpose of processing, who carries it out, and whose information is involved. Those roles can differ even when the information resides on the provider's hardware.

---

## Q109
**Question:** In protections afforded to personally identifiable information (PII) under the Health Information Portability and Accountability Act (HIPAA), the subject must ________ in order to allow the vendor to share their personal data.

A. Opt in
B. Opt out
C. Undergo screening
D. Provide a biometric template

**Correct Answer:** A

**Explanation:** Opt in means "ask me first." With health data, you have to say yes before it's shared. With opt-in, processing based on consent waits for an affirmative choice. With opt-out, the activity begins by default unless the individual objects. Whether either approach is lawful depends on the context.

---

## Q110
**Question:** In protections afforded to personally identifiable information (PII) under the Gramm-Leach-Bliley Act (GLBA), the subject must ________ in order to prevent the vendor from sharing their personal data.

A. Opt in
B. Opt out
C. Undergo screening
D. Provide a biometric template

**Correct Answer:** B

**Explanation:** Opt out means speaking up to stop something. The bank may share your information until you say no. With opt-in, processing based on consent waits for an affirmative choice. With opt-out, the activity begins by default unless the individual objects. Whether either approach is lawful depends on the context.

---

## Q111
**Question:** The European Union, with its implementation of privacy directives and regulations, treats individual privacy as ________.

A. A passing fad
B. A human right
C. A legal obligation
D. A business expense

**Correct Answer:** B

**Explanation:** Europe says privacy belongs to every person, like the right to be safe. Determine who decides the purpose of processing, who carries it out, and whose information is involved. Those roles can differ even when the information resides on the provider's hardware.

---

## Q112
**Question:** If your organization collects/creates privacy data associated with European Union (EU) citizens, and you operate in the cloud, you must prevent your provider from storing/ moving/processing that data where?

A. Argentina
B. The United States
C. Japan
D. Israel

**Correct Answer:** B

**Explanation:** When the book was written, the US had no law Europe considered strong enough, while the others did.

**⚠️ Less certain:** Dated: the EU-US Data Privacy Framework (2023) now permits some transfers.

---

## Q113
**Question:** European Union (EU) personal privacy protections include the right to be ________.

A. Secure
B. Delivered
C. Forgotten
D. Protected

**Correct Answer:** C

**Explanation:** The right to be forgotten lets you ask for your information to be erased, like asking for an old photo to be taken down. Determine who decides the purpose of processing, who carries it out, and whose information is involved. Those roles can differ even when the information resides on the provider's hardware.

---

## Q114
**Question:** The Cloud Security Alliance (CSA) has developed a model for cloud privacy frameworks called the Privacy Level Agreement (PLA). Why might a cloud service provider be reluctant to issue or adhere to a PLA?

A. A PLA might limit the provider’s liability
B. A PLA would force the provider to accept more liability
C. A PLA is nonbinding
D. A PLA is not enforceable

**Correct Answer:** B

**Explanation:** A PLA is a written promise about privacy. More promises mean more trouble if they're broken, so providers hesitate. Determine who decides the purpose of processing, who carries it out, and whose information is involved. Those roles can differ even when the information resides on the provider's hardware.

---

## Q115
**Question:** The Cloud Security Alliance’s (CSA’s) Cloud Controls Matrix (CCM) lists security controls from all the following frameworks except ________.

A. ISACA’s COBIT
B. PCI DSS
C. The Capability Maturity Model (CMM)
D. ISO 27001

**Correct Answer:** C

**Explanation:** CMM grades how grown-up your processes are; it isn't a set of security controls. The others are. A control mapping helps compare requirements across frameworks. It does not establish that a particular device or deployment implements those controls effectively.

---

## Q116
**Question:** The Cloud Security Alliance’s (CSA’s) Cloud Controls Matrix (CCM) lists security controls from all the following laws except ________.

A. Health Information Portability and Accountability Act (HIPAA)
B. Family Education Rights and Privacy Act (FERPA)
C. Personal Information Protection and Electronic Documents Act (PIPEDA)
D. Digital Millennium Copyright Act (DMCA)

**Correct Answer:** D

**Explanation:** DMCA is about copying songs and movies. The other laws protect private information. A control mapping helps compare requirements across frameworks. It does not establish that a particular device or deployment implements those controls effectively.

---

## Q117
**Question:** Digital rights management (DRM) tools might be used to protect all the following assets except ________.

A. A trusted device
B. Proprietary software
C. Medical records
D. Financial data

**Correct Answer:** A

**Explanation:** DRM guards files, not gadgets. A trusted device is a thing, not content. A control mapping helps compare requirements across frameworks. It does not establish that a particular device or deployment implements those controls effectively.

---

## Q118
**Question:** Deploying digital rights management (DRM) tools in a bring your own device (BYOD) environment will require ________.

A. User consent and action
B. Enhanced security protocols
C. Use of the cloud
D. Newer, upgraded devices

**Correct Answer:** A

**Explanation:** It's the worker's own phone, so they must agree and install the helper app themselves. A control mapping helps compare requirements across frameworks. It does not establish that a particular device or deployment implements those controls effectively.

---

## Q119
**Question:** Deploying digital rights management (DRM) tools in a bring your own device (BYOD) environment will require ________.

A. A uniform browser installation
B. Platform-agnostic solutions
C. Turnstiles
D. A secondary BC/DR vendor

**Correct Answer:** B

**Explanation:** People bring all kinds of phones. The tool must work on every kind, like a toy that fits any battery. A control mapping helps compare requirements across frameworks. It does not establish that a particular device or deployment implements those controls effectively.

---

## Q120
**Question:** The Cloud Security Alliance’s (CSA’s) Cloud Controls Matrix (CCM) addresses all the following security architecture elements except ________.

A. Physical security
B. IaaS
C. Application security
D. Business drivers

**Correct Answer:** D

**Explanation:** The CCM lists safety controls and where they apply. It doesn't explain why your business wants things.

**⚠️ Less certain:** The other three clearly appear in the CCM.

---

## Q121
**Question:** DRM requires that every data resource is provisioned with ________.

A. A tracking device
B. An access policy
C. A hardware security module (HSM)
D. A biometric system

**Correct Answer:** B

**Explanation:** Each item needs its rule card saying who may open it and how. A rights-management policy can restrict authorized users, permitted actions, and duration. The client opening the content must be able to interpret and enforce the attached policy.

---

## Q122
**Question:** Digital rights management (DRM) tools can be combined with ________, to enhance security capabilities.

A. Roaming identity services (RIS)
B. Egress monitoring solutions (DLP)
C. Internal hardware settings (BIOS)
D. Remote Authentication Dial-In User Service (RADIUS)

**Correct Answer:** B

**Explanation:** DRM locks the file and DLP watches the door. Together they protect better. A rights-management policy can restrict authorized users, permitted actions, and duration. The client opening the content must be able to interpret and enforce the attached policy.

---

## Q123
**Question:** Digital rights management (DRM) tools should enforce ________, which is the characteristic of access rights following the object, in whatever form or location it might be or move to.

A. Continuous audit trail
B. Limiting printing output
C. Persistence
D. Automatic expiration

**Correct Answer:** C

**Explanation:** Persistence: the rule sticks to the file wherever it goes, like a shadow. A rights-management policy can restrict authorized users, permitted actions, and duration. The client opening the content must be able to interpret and enforce the attached policy.

---

## Q124
**Question:** Digital rights management (DRM) tools should enforce ________, which is the practice of capturing all relevant system events.

A. Continuous audit trail
B. Limiting printing output
C. Persistence
D. Automatic expiration

**Correct Answer:** A

**Explanation:** A continuous audit trail writes down every important thing that happens. Useful records identify who performed which action, when it happened, and what resource was affected. Time synchronization and integrity protection make later reconstruction more reliable.

---

## Q125
**Question:** Digital rights management (DRM) tools should enforce ________, which is the capability to revoke access based on the decision of the object owner or an administrator action.

A. Integration with email filtering engines
B. Disabling screencap capabilities
C. Continuous audit trail
D. Dynamic policy control

**Correct Answer:** D

**Explanation:** Dynamic policy control lets the owner change their mind and take access away at any time. A rights-management policy can restrict authorized users, permitted actions, and duration. The client opening the content must be able to interpret and enforce the attached policy.

---

## Q126
**Question:** Digital rights management (DRM) tools should enforce ________, which is the revocation of access based on time.

A. Persistence
B. Disabling screencap capabilities
C. Automatic expiration
D. Dynamic policy control

**Correct Answer:** C

**Explanation:** Automatic expiration ends access when time is up, like a ticket with a date. A rights-management policy can restrict authorized users, permitted actions, and duration. The client opening the content must be able to interpret and enforce the attached policy.

---

## Q127
**Question:** Digital rights management (DRM) tools should enforce ________, which is interoperability with the organization’s other access control activities.

A. Persistence
B. Support for existing authentication security infrastructure
C. Continuous audit trail
D. Dynamic policy control

**Correct Answer:** B

**Explanation:** It should work with the login systems you already use, like a new door that takes your old key. A rights-management policy can restrict authorized users, permitted actions, and duration. The client opening the content must be able to interpret and enforce the attached policy.

---

## Q128
**Question:** In a data retention policy, what is perhaps the most crucial element?

A. Location of the data archive
B. Frequency of backups
C. Security controls in long-term storage
D. Data recovery procedures

**Correct Answer:** D

**Explanation:** Saving things is useless if you can't get them back, so the way to recover them matters most.

**⚠️ Less certain:** The other elements matter too; D is the book's usual emphasis.

---

## Q129
**Question:** ________ is the practice of taking data out of the production environment and putting it into long-term storage.

A. Deletion
B. Archiving
C. Crypto-shredding
D. Storing

**Correct Answer:** B

**Explanation:** Archiving is putting winter clothes in the attic: not used now, but kept. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q130
**Question:** In general, all policies within an organization should include each of the following elements except ________.

A. The date on which the policy will expire
B. Assigning an entity to review the applicability of the possibility occasionally
C. The assignment of an entity to monitor and maintain the process described in the policy
D. A list of the laws, regulations, practices, and/or standards that drove the creation of the policy

**Correct Answer:** A

**Explanation:** Policies don't need an end date; they're reviewed and updated. The others should be there. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q131
**Question:** The goals of secure sanitization (or “data destruction”) include all of the following except ________.

A. Removing data objects/files
B. Minimizing or eliminating data remanence
C. Removing pointers and metadata about specific files/objects
D. Creating a secure, archived copy for business continuity and disaster recovery (BCDR) purposes

**Correct Answer:** D

**Explanation:** Destroying means nothing is left. Making a copy is the opposite. A successful delete operation may remove a reference while replicas or backups still exist. Choose a sanitization method that fits the storage medium and the customer's level of control.

---

## Q132
**Question:** Why is deleting a file/object insufficient for secure sanitization purposes?

A. Drives/disks must be demagnetized for true secure destruction
B. Physical destruction is the only acceptable method of secure sanitization
C. Deletion usually only removes pointers/indicators of file location
D. Only administrators should be allowed to delete files/objects

**Correct Answer:** C

**Explanation:** Deleting only removes the book from the catalog; the book still sits on the shelf until something replaces it. Logical deletion can remove the customer's access while copies remain on underlying media. Shared hardware, replication, and provider-controlled backups limit what a tenant can directly verify.

---

## Q133
**Question:** Data destruction in the cloud is difficult because ________.

A. Cloud data doesn’t have substance
B. Regulations prevent it
C. The hardware belongs to the provider
D. Most of the data is subterranean

**Correct Answer:** C

**Explanation:** You can't smash a computer that belongs to somebody else. Logical deletion can remove the customer's access while copies remain on underlying media. Shared hardware, replication, and provider-controlled backups limit what a tenant can directly verify.

---

## Q134
**Question:** Data destruction in the cloud is difficult because ________.

A. Data in the cloud is constantly being replicated and backed up
B. Delete commands are prohibited in the cloud
C. ISPs will not allow destruction of data stored in the cloud
D. The end clients may prevent it

**Correct Answer:** A

**Explanation:** The cloud keeps making copies. You erase one and others may remain. Logical deletion can remove the customer's access while copies remain on underlying media. Shared hardware, replication, and provider-controlled backups limit what a tenant can directly verify.

---

## Q135
**Question:** Data destruction in the cloud is difficult because ________.

A. Only law enforcement is permitted to destroy cloud data
B. The largest cloud vendors have prevented customers from destroying data
C. Cloud data renews itself automatically
D. The cloud is often a multitenant environment

**Correct Answer:** D

**Explanation:** Other people share the same machine. Destroying it would break their things too. Logical deletion can remove the customer's access while copies remain on underlying media. Shared hardware, replication, and provider-controlled backups limit what a tenant can directly verify.

---

## Q136
**Question:** Which of the following is the best and only completely secure method of data destruction?

A. Degaussing
B. Crypto-shredding
C. Physical destruction of resources that store the data
D. Legal order issued by the prevailing jurisdiction where the data is geographically situated

**Correct Answer:** C

**Explanation:** Breaking the hardware to bits is the only fully certain way, like burning a letter to ash. A successful delete operation may remove a reference while replicas or backups still exist. Choose a sanitization method that fits the storage medium and the customer's level of control.

---

## Q137
**Question:** Aside from the fact that the cloud customer probably cannot locate/reach the physical storage assets of the cloud provider, and that wiping an entire storage space would impact other customers, why would degaussing probably not be an effective means of secure sanitization in the cloud?

A. All the data storage space in the cloud is already gaussed.
B. Cloud data storage may not be affected by degaussing.
C. Federal law prohibits it in the United States.
D. The blast radius is too wide.

**Correct Answer:** B

**Explanation:** Degaussing uses magnets. Many cloud drives are SSDs with no magnetism, so nothing happens. A successful delete operation may remove a reference while replicas or backups still exist. Choose a sanitization method that fits the storage medium and the customer's level of control.

---

## Q138
**Question:** Is overwriting a feasible secure sanitization method in the cloud?

A. Yes, but only if you use multiple passes
B. No, because you can’t get physical access to cloud storage resources
C. Yes, but it requires a final pass with all zeros or ones
D. No, because the logical location of the stored data is almost impossible to determine

**Correct Answer:** D

**Explanation:** You can't scribble over something if you don't know where it's kept. Cloud data keeps moving. A successful delete operation may remove a reference while replicas or backups still exist. Choose a sanitization method that fits the storage medium and the customer's level of control.

---

## Q139
**Question:** All of the following are reasons overwriting is not a viable secure sanitization method for data stored in the cloud except ________.

A. Overwriting an entire storage resource would affect other tenants’ data
B. Regulators usually frown on the practice
C. Locating the specific storage locations of cloud data is almost impossible
D. Data is being backed constantly in the cloud; before you finished overwriting an entire data set, it would have been replicated elsewhere

**Correct Answer:** B

**Explanation:** Regulators don't mind overwriting. The real problems are sharing, moving and copying of data. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q140
**Question:** Which of the following might make crypto-shredding difficult or useless?

A. Cloud provider also managing the organization’s keys
B. Lack of physical access to the environment
C. External attackers
D. Lack of user training and awareness

**Correct Answer:** A

**Explanation:** The trick works only if you can really destroy the key. If the provider manages it, a copy may survive. Where encryption occurs determines which systems see plaintext. Key custody and the treatment of key backups determine who can recover it later.

---

## Q141
**Question:** Crypto-shredding requires at least ________ cryptosystem(s).

A. One
B. Two
C. Three
D. Four

**Correct Answer:** B

**Explanation:** Cryptographic erasure makes encrypted data inaccessible by sanitizing the keys required to decrypt it. Two layers of keys are one possible design. Two distinct cryptosystems are not an inherent requirement, so the keyed number is specific to the assumed design.

---

## Q142
**Question:** In addition to having it for business continuity and disaster recovery (BCDR) purposes, data archiving might also be useful for ________.

A. Ensuring profitability
B. Increasing performance
C. Motivating users
D. Correcting accidental errors

**Correct Answer:** D

**Explanation:** If you spoil your drawing, the saved older copy lets you fix it. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q143
**Question:** In addition to having it for business continuity and disaster recovery (BCDR) purposes, data archiving might also be useful for ________.

A. Team building and morale
B. Forensic investigation
C. Choosing security controls
D. Enhancing quality

**Correct Answer:** B

**Explanation:** Old records help detectives find out what happened. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q144
**Question:** In addition to having it for business continuity and disaster recovery (BCDR) purposes, data archiving might also be useful for ________.

A. Compliance/audit
B. Monitoring performance
C. Gathering investment
D. Enforcing policy

**Correct Answer:** A

**Explanation:** When an inspector asks for proof, the saved records can show it. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q145
**Question:** Who is responsible for performing archiving activities in a managed cloud environment?

A. The cloud customer
B. The cloud provider
C. The customer’s regulator
D. Depends on the contract

**Correct Answer:** D

**Explanation:** The contract says whose chore it is. It could be you or the provider. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q146
**Question:** Data archiving/retention policies should include ________.

A. How long the data must be kept before destruction
B. The depth of underground storage bunkers used for archiving
C. The names of specific personnel tasked with restoring data in the event of data loss in the operational environment
D. The name(s) of senior management involved in publishing the policy

**Correct Answer:** A

**Explanation:** The policy should say how long to keep things before throwing them away. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q147
**Question:** What should data archiving/retention policies include?

A. Names of personnel allowed to receive backup media, if third-party offsite archiving services are used
B. Explicit statement of data formats and types of storage media
C. A list of personnel whose data will be archived on a regular basis
D. Which ISP should be used for backup procedures

**Correct Answer:** B

**Explanation:** Write down the format and the kind of media, so years later you still have a machine that can read it. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q148
**Question:** If the organization operates in a cloud environment, security operations procedures should include specific contact information for all of the following except ________.

A. Applicable regulatory entities
B. Federal and local law enforcement
C. The originator or publisher of the governing policy
D. The cloud provider’s security response office

**Correct Answer:** C

**Explanation:** In an emergency you call the police, regulators or provider, not the person who wrote the rulebook. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q149
**Question:** If the organization operates in a cloud environment, security operations procedures should include guidance for all of the following audit/logging processes except ________.

A. Definition of security events/incidents
B. The brand/vendor of the cloud provider’s audit/logging tool
C. Process for adding new audit/logging rules
D. Process for filtering out false positives by amending the rule set

**Correct Answer:** B

**Explanation:** You need to know what to log, not the brand of the provider's tool. An archive must remain readable for the retention period. A useful policy identifies the responsible owner, required formats, and the conditions for retrieval or disposal.

---

## Q150
**Question:** What does nonrepudiation mean?

A. Prohibiting certain parties from a private conversation
B. Ensuring that a transaction is completed before saving the results
C. Ensuring that someone cannot turn off auditing capabilities while performing a function
D. Preventing any party that participates in a transaction from claiming that it did not

**Correct Answer:** D

**Explanation:** Nonrepudiation means you can't say "it wasn't me." Like a signed note, it proves you took part. A verifiable signature can associate a message with a particular signing key. The evidentiary value also depends on identity verification, key protection, and reliable records.

---
