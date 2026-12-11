# Chapter 5: Operations (Domain 5) — Questions, Answers, Explanations

Source: "CCSP Official (ISC)2 Practice Tests" (2018) — questions only. For personal study.
The book's answer key was not available: answers and explanations here are independently written.
Where you see "⚠️ Less certain", read the reason before relying on it.

---

## Q1
**Question:** What is the PRIMARY incident response goal?

A. Remediating the incident
B. Reverting to the last known good state
C. Determining the scope of the possible loss
D. Outcomes dictated by business requirements

**Correct Answer:** D

**Explanation:** When something goes wrong, do what helps the business most. A shop may want to reopen fast; a bank may want to lock up first. An incident timeline needs events with reliable timestamps, source identifiers, and enough context to distinguish normal activity from a security-relevant change.

---

## Q2
**Question:** You are in charge of building a cloud data center. Which raised floor level is sufficient to meet standard requirements?

A. 10 inches
B. 8 inches
C. 18 inches
D. 2 feet

**Correct Answer:** D

**Explanation:** The floor should be raised about 24 inches, which is two feet, so plenty of cool air can flow under it. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q3
**Question:** You are in charge of building a cloud data center. What purposes does this raised floor serve?

A. Allows airflow and increases structural soundness for holding large components
B. Cold air feed and a place to run wires for the machines
C. Additional storage for critical components and a dedicated access to a landline
D. Fire suppression systems and personnel safety

**Correct Answer:** B

**Explanation:** The space under the floor is a tunnel for cold air and a hiding place for wires. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q4
**Question:** You are in charge of building a cloud data center. Which of the following is a useful rack configuration for regulating airflow?

A. Exhaust fans on racks facing the inlet vents of other racks
B. Inlet fans on racks facing exhaust fans of other racks
C. All racks perpendicular to each other
D. Exhaust fans on racks facing exhaust fans on other racks

**Correct Answer:** D

**Explanation:** Put the hot backs facing each other, so hot air stays in one aisle and cold in another. Don't blow hot breath into a friend's face. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q5
**Question:** An event is something that can be measured within the environment. An incident is a(n) ________ event.

A. Deleterious
B. Negative
C. Unscheduled
D. Major

**Correct Answer:** C

**Explanation:** An event is anything that happens. An incident is one you didn't plan, like a surprise spill. An incident timeline needs events with reliable timestamps, source identifiers, and enough context to distinguish normal activity from a security-relevant change.

---

## Q6
**Question:** Which of the following factors would probably most affect the design of a cloud data center?

A. Geographic location
B. Functional purpose
C. Cost
D. Intended customers

**Correct Answer:** B

**Explanation:** What it is for decides how you build it: a school and a hospital look different.

**⚠️ Less certain:** Location and cost matter too; purpose comes first.

---

## Q7
**Question:** All of the following elements must be considered in the design of a cloud data center except ________.

A. External standards, such as ITIL or ISO 27001
B. Physical environment
C. Types of services offered
D. Native language of the majority of customers

**Correct Answer:** D

**Explanation:** The computers don't care what language customers speak. Standards, surroundings and services do affect the design. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q8
**Question:** In designing a data center to meet their own needs and provide optimum revenue/profit, the cloud provider will most likely aim to enhance ________.

A. Functionality
B. Automation of services
C. Aesthetic value
D. Inherent value

**Correct Answer:** B

**Explanation:** If robots do the work, the provider needs fewer people and earns more. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q9
**Question:** You are the security officer for a small cloud provider offering public cloud IaaS; your clients are predominantly from the education sector, located in North America. Of the following technology architecture traits, which is probably the one your organization would most likely want to focus on?

A. Reducing mean time to repair (MTTR)
B. Reducing mean time between failure (MTBF)
C. Reducing the recovery time objective (RTO)
D. Automating service enablement

**Correct Answer:** D

**Explanation:** A small provider does best when customers can serve themselves automatically, like a vending machine.

**⚠️ Less certain:** The recovery measures matter too, but are less urgent for schools.

---

## Q10
**Question:** What is perhaps the main way in which software-defined networking (SDN) solutions facilitate security in the cloud environment?

A. Monitoring outbound traffic
B. Monitoring inbound traffic
C. Segmenting networks
D. Preventing DDoS attacks

**Correct Answer:** C

**Explanation:** SDN makes separate lanes for traffic, so one crash doesn't hurt everyone. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q11
**Question:** The logical design of a cloud environment can enhance the security offered in that environment. For instance, in an SaaS cloud, the provider can incorporate ________ capabilities into the application itself.

A. High-speed processing
B. Logging
C. Performance-enhancing
D. Cross-platform functionality

**Correct Answer:** B

**Explanation:** The app can keep a diary (log) of who did what. That helps security; the others help speed or convenience. Useful records identify who performed which action, when it happened, and what resource was affected. Time synchronization and integrity protection make later reconstruction more reliable.

---

## Q12
**Question:** You are tasked with managing a cloud data center in Los Angeles; your customers are mostly from the entertainment industry, and you are offering both PaaS and SaaS capabilities. From a physical design standpoint, you are probably going to be most concerned with ________.

A. Offering digital rights management (DRM) capabilities
B. Insuring against seasonal floods
C. Preventing all malware infection potential
D. Ensuring that the racks and utilities can endure an earthquake

**Correct Answer:** D

**Explanation:** Los Angeles has earthquakes, so shelves and pipes must be able to shake without breaking. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q13
**Question:** You are the security manager for a small retail business involved mainly in direct e-commerce transactions with individual customers (members of the public). The bulk of your market is in Asia, but you do fulfill orders globally. Your company has its own data center located within its headquarters building in Hong Kong, but it also uses a public cloud environment for contingency backup and archiving purposes. Your cloud provider is changing its business model at the end of your contract term, and you have to find a new provider. In choosing providers, which Tier of the Uptime Institute rating system should you be looking for?

A. 1
B. 3
C. 4
D. 8

**Correct Answer:** B

**Explanation:** Tier 3 is strong enough for backups without paying for the very best.

**⚠️ Less certain:** The question needs judgment; Tier 4 is excessive and Tier 1 is weak for global sales.

---

## Q14
**Question:** You are the security manager for a small retail business involved mainly in direct e-commerce transactions with individual customers (members of the public). The bulk of your market is in Asia, but you do fulfill orders globally. Your company has its own data center located within its headquarters building in Hong Kong, but it also uses a public cloud environment for contingency backup and archiving purposes. Your cloud provider is changing its business model at the end of your contract term, and you have to find a new provider. In choosing providers, which of the following functionalities will you consider absolutely essential?

A. DDoS protections
B. Constant data mirroring
C. Encryption
D. Hashing

**Correct Answer:** C

**Explanation:** Customers' secrets are kept in the backup, so they must be locked.

**⚠️ Less certain:** Encryption is the one need that always applies to stored card and personal data.

---

## Q15
**Question:** You are the security manager for a small retail business involved mainly in direct e-commerce transactions with individual customers (members of the public). The bulk of your market is in Asia, but you do fulfill orders globally. Your company has its own data center located within its headquarters building in Hong Kong, but it also uses a public cloud environment for contingency backup and archiving purposes. Which of the following standards are you most likely to adopt?

A. NIST 800-37
B. GDPR
C. ISO 27001
D. SOX

**Correct Answer:** C

**Explanation:** ISO 27001 is a security recipe known around the world, good for a company selling everywhere. ISO/IEC 27001 sets requirements for an information security management system. An assessment considers the certified scope and how the organization manages security risks within it.

---

## Q16
**Question:** You are the security manager for a small retail business involved mainly in direct e-commerce transactions with individual customers (members of the public). The bulk of your market is in Asia, but you do fulfill orders globally. Your company has its own data center located within its headquarters building in Hong Kong, but it also uses a public cloud environment for contingency backup and archiving purposes. Your company has decided to expand its business to include selling and monitoring life-support equipment for medical providers. What characteristic do you need to ensure is offered by your cloud provider?

A. Full automation of security controls within the cloud data center
B. Tier 4 of the Uptime Institute certifications
C. Global remote access
D. Prevention of ransomware infections

**Correct Answer:** B

**Explanation:** Life-support machines must never stop. Tier 4 is the strongest kind of data center. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q17
**Question:** When designing a cloud data center, which of the following aspects is not necessary to ensure continuity of operations during contingency operations?

A. Access to clean water
B. Broadband data connection
C. Extended battery backup
D. Physical access to the data center

**Correct Answer:** C

**Explanation:** Batteries only fill the few minutes until generators start, so they needn't last long.

**⚠️ Less certain:** Clean water (A) is the other candidate, though people and cooling may need it.

---

## Q18
**Question:** You are the security manager for a small surgical center. Your organization is reviewing upgrade options for its current, on-premises data center. In order to best meet your needs, which one of the following options would you recommend to senior management?

A. Building a completely new data center
B. Leasing a data center that is currently owned by another firm
C. Renting private cloud space in a Tier 2 data center
D. Staying with the current data center

**Correct Answer:** D

**Explanation:** A small clinic doesn't need a new building, and Tier 2 is too weak for patients.

**⚠️ Less certain:** A judgment call with little information given.

---

## Q19
**Question:** When building a new data center within an urban environment, which of the following is probably the most restrictive aspect?

A. The size of the plot
B. Utility availability
C. Staffing
D. Municipal codes

**Correct Answer:** D

**Explanation:** Cities have lots of building rules, like a game with many "you can't do that" cards. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q20
**Question:** When building a new data center in a rural setting, which of the following is probably the most restrictive aspect?

A. Natural disasters
B. Staffing
C. Availability of emergency services
D. Municipal codes

**Correct Answer:** B

**Explanation:** Far from town it's hard to find skilled people to work there.

**⚠️ Less certain:** Emergency services or disasters could also be argued.

---

## Q21
**Question:** All Tiers of the Uptime Institute standards for data centers require ________ hours of on-site generator fuel.

A. 6
B. 10
C. 12
D. 15

**Correct Answer:** C

**Explanation:** Every tier needs fuel to run its generators for at least 12 hours. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q22
**Question:** The American Society of Heating, Refrigeration, and Air Conditioning Engineers (ASHRAE) guidelines for internal environmental conditions within a data center suggest that a temperature setting of ________ degrees (F) would be too high.

A. 93
B. 80
C. 72
D. 32

**Correct Answer:** A

**Explanation:** 93°F is too hot for computers, like leaving chocolate in the sun. The guide says about 64 to 81. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q23
**Question:** Internal data center conditions that exceed ASHRAE guidelines for humidity could lead to an increase of the potential for all of the following except ________.

A. Biological intrusion
B. Electrical shorting
C. Corrosion/oxidation
D. Social engineering

**Correct Answer:** D

**Explanation:** Too much moisture brings mold, rust and short circuits. It doesn't make people trick each other. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q24
**Question:** Setting thermostat controls by measuring the ________ temperature will result in the highest energy costs.

A. Server inlet
B. Return air
C. Under-floor
D. External ambient

**Correct Answer:** B

**Explanation:** Measuring the warm air coming back makes the cooler work too hard, so it costs most.

**⚠️ Less certain:** This matches standard data center guidance.

---

## Q25
**Question:** Heating, ventilation, and air conditioning (HVAC) systems cool the data center by pushing warm air into ________.

A. The server inlets
B. Underfloor plenums
C. HVAC intakes
D. The outside world

**Correct Answer:** D

**Explanation:** The cooling system pushes heat out to the world outside, like a refrigerator's warm back.

**⚠️ Less certain:** C is tempting, but air enters an intake by return rather than being pushed out.

---

## Q26
**Question:** It is important to include ________ in the design of underfloor plenums if they are also used for wiring.

A. Mantraps
B. Sequestered channels
C. Heat sinks
D. Tight gaskets

**Correct Answer:** D

**Explanation:** If cold air leaks out around cable holes, it's wasted. Tight rubber seals stop the leaks. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q27
**Question:** Cable management includes all of the following except ________.

A. Tagging cables
B. Removing unused/obsolete cables
C. Banding and bundling cables
D. Removing unused machines

**Correct Answer:** D

**Explanation:** Cable care is about cables: labeling, tying and removing old ones. Machines are a different chore. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q28
**Question:** How often should cable management efforts take place? ________.

A. Annually
B. Continually
C. Quarterly
D. Weekly

**Correct Answer:** B

**Explanation:** Keep tidying all the time, or the wires turn into spaghetti. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q29
**Question:** You are designing a private cloud data center for an insurance underwriter, to be located in a major metropolitan area. Which of the following airflow management schemes is preferable?

A. Hot aisle
B. Cold aisle
C. Either hot aisle or cold aisle
D. Free flow

**Correct Answer:** C

**Explanation:** Both work well. The important thing is to keep hot and cold air apart. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q30
**Question:** Which of the following factors will probably have the most impact on the cost of running your HVAC systems?

A. Whether you choose hot or cold aisle containment
B. The external ambient environment
C. The initial cost of the HVAC systems
D. Proper cable maintenance

**Correct Answer:** B

**Explanation:** If it's hot outside, the cooler must work much harder, as at home in summer. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q31
**Question:** You are designing a Tier 4 data center for a large hospital. In order to plan for the possibility of losing utility power, in addition to having sufficient generators, you should also plan to locate the data center ________.

A. In an urban setting
B. In a rural environment
C. Near a coast
D. At the border of different counties/regions/states

**Correct Answer:** D

**Explanation:** At a border you can get power from two different companies. If one goes out, the other works. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q32
**Question:** Because most cloud environments rely heavily on virtualization, it is important to lock down or harden the virtualization software, or any software involved in virtualization. Which of the following is not an element of hardening software?

A. Removing unused services/libraries
B. Maintaining a strict license catalog
C. Patching and updating as necessary
D. Removing default accounts

**Correct Answer:** B

**Explanation:** A list of licenses is paperwork; it doesn't make the software any stronger. A documented baseline records the intended settings. Comparing a running host with that baseline exposes drift and helps determine which changes need approval.

---

## Q33
**Question:** Which of the following is not an aspect of host hardening?

A. Removing all unnecessary software and services
B. Patching and updating as needed
C. Performing more frequent and thorough audits on the host
D. Installing host-based firewall and intrusion detection system (IDS)

**Correct Answer:** C

**Explanation:** Auditing is looking, but hardening is fixing. Looking alone doesn't lock the window. A documented baseline records the intended settings. Comparing a running host with that baseline exposes drift and helps determine which changes need approval.

---

## Q34
**Question:** Which of the following is not an element of ongoing configuration maintenance?

A. Penetration tests of guest OSs and hosts
B. Social engineering tests of all users
C. Patch management of guest OSs, hosts, and applications
D. Vulnerability scans of guest OSs and hosts

**Correct Answer:** B

**Explanation:** Tricking users tests people, not the settings of machines. A documented baseline records the intended settings. Comparing a running host with that baseline exposes drift and helps determine which changes need approval.

---

## Q35
**Question:** Storage controllers will be used in conjunction with all the following protocols except ________.

A. HTTPS
B. iSCSI
C. Fibre Channel
D. Fibre Channel over Ethernet

**Correct Answer:** A

**Explanation:** HTTPS is for web pages. The others are the languages storage speaks. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q36
**Question:** Which of these characteristics of a virtualized network adds risks to the cloud environment?

A. Redundancy
B. Scalability
C. Pay-per-use
D. Self-service

**Correct Answer:** D

**Explanation:** If anyone can make new things by themselves, they can make mistakes.

**⚠️ Less certain:** The wording is vague; the other traits are mostly benefits.

---

## Q37
**Question:** Security best practices in a virtualized network environment would include which of the following?

A. Using distinct ports and port groups for various VLANs on a virtual switch rather than running them through the same port
B. Running iSCSI traffic unencrypted in order to have it observed and monitored by NIDS
C. Adding HIDS to all virtual guests
D. Hardening all outward-facing firewalls in order to make them resistant to attack

**Correct Answer:** A

**Explanation:** Give each group its own door, so if one is broken into, the others remain closed. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q38
**Question:** In order to enhance virtual environment isolation and security, a best practice is to ________.

A. Ensure that all virtual switches are not connected to the physical network
B. Ensure that management systems are connected to a different physical network than the production systems
C. Never connect a virtual switch to a physical host
D. Connect physical devices only with virtual switches

**Correct Answer:** B

**Explanation:** Keep the control room on its own road, away from the crowds. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q39
**Question:** Which of the following is a risk that stems from a virtualized environment?

A. Live virtual machines in the production environment are moved from one host to another in the clear.
B. Cloud data centers can become a single point of failure.
C. It is difficult to find and contract with multiple utility providers of the same type (electric, water, etc.).
D. Modern SLA demands are stringent and very hard to meet.

**Correct Answer:** A

**Explanation:** When a virtual machine moves unlocked, somebody can look at it on the way. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q40
**Question:** Which of the following is a risk that stems from a pooled-resources environment?

A. Loss of data to widespread phishing attacks
B. Loss of availability due to widespread DDoS attacks
C. Loss of data to widespread insider threat
D. Loss of data to law enforcement seizure of neighboring assets

**Correct Answer:** D

**Explanation:** If police take a shared machine because of a neighbor, your things go too. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q41
**Question:** Modern managed cloud service providers will often use secure keyboard/video/mouse (KVM) devices within their data centers. These devices are extremely expensive compared to their non-secured counterparts. Which of the following is one of the reasons cloud service providers do this?

A. They have plenty of revenue and can afford it.
B. They are gravely concerned with insider threats.
C. Cloud data centers need very few of these devices.
D. Managed cloud providers often manufacture their own devices as well.

**Correct Answer:** B

**Explanation:** Providers worry about bad workers inside, so they buy special safe switches. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q42
**Question:** The ASHRAE guidelines for internal environmental conditions within a data center suggest that a temperature setting of ________ degrees (F) would be too low.

A. 93
B. 80
C. 72
D. 32

**Correct Answer:** D

**Explanation:** 32°F is freezing. Computers and people don't like it. Separate supply air from heated exhaust so that server inlets receive predictable cooling. Cable openings and obstructions can change airflow even when the thermostat setting is unchanged.

---

## Q43
**Question:** Modern managed cloud service providers will often use secure KVM devices within their data centers. These devices are extremely expensive compared to their non-secured counterparts. Which of the following is one of the reasons cloud service providers do this?

A. The risk of transferring data from one customer to another is significant.
B. The risk of devices leaving the cloud data center is significant.
C. It makes physical inventories much easier to maintain.
D. Audit purposes.

**Correct Answer:** A

**Explanation:** One keyboard controls many machines, so secrets could spill from one customer to another. Secure ones prevent that. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q44
**Question:** A truly airgapped machine selector will ________.

A. Terminate a connection before creating a new connection
B. Be made of composites and not metal
C. Have total Faraday properties
D. Not be portable

**Correct Answer:** A

**Explanation:** It lets go of the first before touching the second, so the two never connect. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q45
**Question:** Which of the following cloud data center functions do not have to be performed on isolated networks?

A. Customer access provision
B. Management system control interface
C. Storage controller access
D. Customer production activities

**Correct Answer:** D

**Explanation:** The customers' ordinary work needn't have a special separate network; control, storage and access do.

**⚠️ Less certain:** The exam answer depends on the book's list of isolated functions.

---

## Q46
**Question:** Which of the following is not a characteristic of a VLAN?

A. Broadcast packets sent by a machine inside the VLAN will reach all other machines in that VLAN.
B. Broadcast packets sent from outside the VLAN will not reach other machines outside the VLAN.
C. Broadcast packets sent from a machine outside the VLAN will not reach machines inside the VLAN.
D. Broadcast packets sent by a machine inside the VLAN will not reach machines outside the VLAN.

**Correct Answer:** B

**Explanation:** Outside messages reach outside machines as usual. A VLAN only separates the inside from the outside. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q47
**Question:** In order for communications from inside a VLAN to reach endpoints outside the VLAN, ________.

A. The communications must go through a gateway
B. The traffic must be encrypted
C. A repeater must be used
D. The external endpoint must be in receive mode

**Correct Answer:** A

**Explanation:** To leave the fenced yard, messages go through the gate, which is the gateway. Traffic separation depends on the path a packet can actually take. Separate management access from tenant traffic and control the points where traffic may cross between networks.

---

## Q48
**Question:** TLS uses ________ to authenticate a connection and create a shared secret for the duration of the session.

A. SAML 2.0
B. X.509 certificates
C. 802.11X
D. The Diffie-Hellman process

**Correct Answer:** B

**Explanation:** X.509 certificates are the ID cards computers show to prove who they are. A certificate binds a public key to a named identity. The TLS handshake also needs proof of possession of the relevant private key and a mechanism for deriving session keys.

---

## Q49
**Question:** Halon is now illegal to use for data center fire suppression. What is the reason it was outlawed?

A. It poses a threat to health and human safety when deployed.
B. It can harm the environment.
C. It does not adequately suppress fires.
D. It causes undue damage to electronic systems.

**Correct Answer:** B

**Explanation:** Halon hurts the ozone layer, Earth's sunscreen, so it was banned. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q50
**Question:** When cloud computing professionals use the term ping, power, pipe, which of the following characteristics is not being described?

A. Logical connectivity
B. Human interaction
C. Electricity
D. HVAC

**Correct Answer:** D

**Explanation:** Ping is access, power is electricity and pipe is the Internet line. Cooling isn't mentioned.

**⚠️ Less certain:** "Human interaction" isn't literal either, but ping means remote access by people.

---

## Q51
**Question:** Which of the following is not a goal of a site survey?

A. Threat definition
B. Target identification
C. Penetration testing
D. Facility characteristics

**Correct Answer:** C

**Explanation:** Walking round to look is a site survey. Trying to break in is something else. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q52
**Question:** Designing system redundancy into a cloud data center allows all the following capabilities except ________.

A. Incorporating additional hardware into the production environment
B. Preventing any chance of service interruption
C. Load-sharing/balancing
D. Planned, controlled failover during contingency operations

**Correct Answer:** B

**Explanation:** Spare parts reduce trouble but can never promise zero trouble. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q53
**Question:** Gaseous fire suppression systems that function by displacing oxygen need to be installed in conjunction with ________.

A. Water cooling
B. Filters
C. Occupant training
D. Failsafe or “last man out” switches

**Correct Answer:** D

**Explanation:** If the gas takes away air, make sure everyone's out. The last person out flips the switch. Facility design starts with workload and continuity requirements. Power, cooling, communications, and safe access each have failure modes that a site assessment should examine.

---

## Q54
**Question:** What aspect of data center planning occurs first?

A. Logical design
B. Physical design
C. Audit
D. Policy revision

**Correct Answer:** A

**Explanation:** First decide what it should do and how pieces connect, then build the walls.

**⚠️ Less certain:** The book may prefer physical design (B).

---

## Q55
**Question:** Which of the following are not examples of personnel controls?

A. Background checks
B. Reference checks
C. Strict access control mechanisms
D. Continuous security training

**Correct Answer:** C

**Explanation:** Locks on computers are technical. Checking people and training them are personnel controls. Privileged access to shared infrastructure can affect many tenants at once. Limit privileges by role, log administrative actions, and remove access when the task ends.

---

## Q56
**Question:** Updating virtual machine management tools will require ________.

A. An infusion of capital
B. An alternate data center
C. Sufficient redundancy
D. Peer review

**Correct Answer:** C

**Explanation:** While you fix one, a spare must do the job. So you need spares. Privileged access to shared infrastructure can affect many tenants at once. Limit privileges by role, log administrative actions, and remove access when the task ends.

---

## Q57
**Question:** Access control to virtualization management tools should be ________.

A. Rule-based
B. Role-based
C. User-based
D. Discretionary

**Correct Answer:** B

**Explanation:** Give keys according to the job, like keys for cooks and keys for drivers. Privileged access to shared infrastructure can affect many tenants at once. Limit privileges by role, log administrative actions, and remove access when the task ends.

---

## Q58
**Question:** Before deploying a specific brand of virtualization toolset, it is important to configure it according to ________.

A. Industry standards
B. Prevailing law of that jurisdiction
C. Vendor guidance
D. Expert opinion

**Correct Answer:** C

**Explanation:** The maker knows best how to set it up safely, like the instructions in a toy box. A documented baseline records the intended settings. Comparing a running host with that baseline exposes drift and helps determine which changes need approval.

---

## Q59
**Question:** Which of the following is essential for getting full security value from your system baseline?

A. Personnel training
B. Documentation
C. HIDS
D. Encryption

**Correct Answer:** B

**Explanation:** Write down what the correct setup is, or nobody can check it. A documented baseline records the intended settings. Comparing a running host with that baseline exposes drift and helps determine which changes need approval.

---

## Q60
**Question:** Which of the following is essential for getting full security value from your system baseline?

A. Capturing and storing an image of the baseline
B. Keeping a copy of upcoming suggested modifications to the baseline
C. Having the baseline vetted by an objective third party
D. Using a baseline from another industry member so as not to engage in repetitious efforts

**Correct Answer:** A

**Explanation:** Keep a photo of the perfect setup, so you can always go back to it. A documented baseline records the intended settings. Comparing a running host with that baseline exposes drift and helps determine which changes need approval.

---

## Q61
**Question:** Patching can be viewed as a configuration modification and therefore subject to the organization’s configuration management program and methods. What might also be an aspect of patching in terms of configuration management?

A. Patching doesn’t need to be performed as a distinct effort; patching can go through the normal change request process like all other modifications.
B. Any patches suggested/required by vendors to maintain compliance with service contracts must be made immediately, regardless of internal process restrictions.
C. Any patches suggested by third parties should not be considered as they may invalidate service contracts/warranties and negatively affect the organization’s security posture.
D. The configuration/change management committee/board might grant blanket approval for patches (at a certain impact level) without need to go through the formal change process.

**Correct Answer:** D

**Explanation:** Small fixes may be approved in advance, so you needn't ask each time. A documented baseline records the intended settings. Comparing a running host with that baseline exposes drift and helps determine which changes need approval.

---

## Q62
**Question:** Clustering hosts allows you to do all the following except ________.

A. Meet high-availability demands
B. Optimize performance with load balancing
C. Enhance scalability
D. Apply updates/patches/configuration modifications instantly

**Correct Answer:** D

**Explanation:** Clustering helps with sharing work and growing, but no change is instant everywhere. A documented baseline records the intended settings. Comparing a running host with that baseline exposes drift and helps determine which changes need approval.

---

## Q63
**Question:** Which of the following is not a way to apportion resources in a pooled environment?

A. Reservations
B. Limits
C. Tokens
D. Shares

**Correct Answer:** C

**Explanation:** Reservations, limits and shares divide resources. Tokens don't. In a shared resource pool, use reservations for minimum capacity, limits for maximum consumption, and shares for priority under contention.

---

## Q64
**Question:** A loosely coupled storage cluster will have performance and capacity limitations based on the ________.

A. Physical backplane connecting it
B. Total number of nodes in the cluster
C. Amount of usage demanded
D. The performance and capacity in each node

**Correct Answer:** D

**Explanation:** In a loose team each member brings their own strength, so the limit depends on each.

**⚠️ Less certain:** Standard CCSP wording for loosely coupled clusters.

---

## Q65
**Question:** When putting a system into maintenance mode, it’s important to do all of the following except ________.

A. Transfer any live virtual guests off the host
B. Turn off logging
C. Lock out the system from accepting any new guests
D. Notify customers if there are any interruptions

**Correct Answer:** B

**Explanation:** Never turn off the diary. During repairs is just when you want a record. A maintenance or service commitment should describe the result the operator can verify. Retain logs across planned changes so the team can distinguish expected disruption from an incident.

---

## Q66
**Question:** Typically, a cloud customer seeking stand-alone hosting will expect all of the following except ________.

A. More control over governance of the environment
B. Greater granular control of the environment
C. Higher overall security of the environment
D. Lower costs for the environment

**Correct Answer:** D

**Explanation:** Having your own house costs more than sharing. So don't expect lower costs. A maintenance or service commitment should describe the result the operator can verify. Retain logs across planned changes so the team can distinguish expected disruption from an incident.

---

## Q67
**Question:** Methods for achieving “high availability” cloud environments include all of the following except ________.

A. Extreme redundancy
B. Multiple system vendors for the same services
C. Explicitly documented BCDR functions in the SLA/contract
D. Failover capability back to the customer’s on-premises environment

**Correct Answer:** D

**Explanation:** Running back home isn't what makes the cloud always ready. Spares, several makers and clear promises do. A maintenance or service commitment should describe the result the operator can verify. Retain logs across planned changes so the team can distinguish expected disruption from an incident.

---

## Q68
**Question:** You are in charge of a cloud migration for your organization. You anticipate attack traffic from various sources, each using a variety of both automated and manual intrusion techniques. In order to deter novel attacks used only against your organization, it would be best to employ firewalls that use ________ to detect threats.

A. Attack signatures
B. Behavioral outliers
C. Content filters
D. Biometric templates

**Correct Answer:** B

**Explanation:** New tricks aren't in the book of known tricks. So look for strange behavior. Distinguish preventive controls from tools that supply evidence. Detection can trigger investigation or containment only when the relevant activity is visible to the monitoring system.

---

## Q69
**Question:** Firewalls can be included in all the following aspects of a cloud environment except ________.

A. The guest OS
B. The cloud data center physical architecture
C. Bandwidth providers used to connect to the cloud
D. Applications used to manipulate data in the cloud

**Correct Answer:** C

**Explanation:** The Internet company's road isn't part of your cloud, so you can't put your guard there. Distinguish preventive controls from tools that supply evidence. Detection can trigger investigation or containment only when the relevant activity is visible to the monitoring system.

---

## Q70
**Question:** A honeypot can be used for all the following purposes except ________.

A. Gathering threat intelligence
B. Luring attackers
C. Distracting attackers
D. Delaying attackers

**Correct Answer:** B

**Explanation:** A honeypot distracts, slows and studies attackers. Luring people into crime isn't right.

**⚠️ Less certain:** In daily speech honeypots do lure; exams separate this from lawful use.

---

## Q71
**Question:** Which of the following should honeypots contain?

A. Inward-facing connections
B. Network schematics
C. Production data
D. Detection systems

**Correct Answer:** D

**Explanation:** A honeypot is a fake treasure with a hidden camera. The camera is the detection system. Distinguish preventive controls from tools that supply evidence. Detection can trigger investigation or containment only when the relevant activity is visible to the monitoring system.

---

## Q72
**Question:** Because all cloud access is remote access, contact between users and the environment should include all of the following except ________.

A. Encryption
B. Secure login with complex passwords
C. Once in-all in
D. Logging and audits

**Correct Answer:** C

**Explanation:** One ticket shouldn't open every ride. "Once in, all in" is dangerous. Privileged access to shared infrastructure can affect many tenants at once. Limit privileges by role, log administrative actions, and remove access when the task ends.

---

## Q73
**Question:** Most attacks that overcome encryption protections exploit ________.

A. Mathematical principles
B. Misconfigurations
C. Supercomputers
D. Statistical probabilities

**Correct Answer:** B

**Explanation:** The lock is strong, but people put it on wrong. Thieves use mistakes. Distinguish preventive controls from tools that supply evidence. Detection can trigger investigation or containment only when the relevant activity is visible to the monitoring system.

---

## Q74
**Question:** Administrators and engineers who work for cloud service providers will have a significant amount of control over multiple customer environments and therefore pose a severe risk. Which of the following is not a technique used to mitigate this level of increased risk from privileged users in the cloud data center?

A. Two-person control
B. Enhanced logging of administrative activity
C. Granting privileged access only on a temporary basis
D. Assigning permanent administrators to select customer accounts

**Correct Answer:** D

**Explanation:** Don't leave the same person in charge of the same treasure forever; nobody would notice wrongdoing. Privileged access to shared infrastructure can affect many tenants at once. Limit privileges by role, log administrative actions, and remove access when the task ends.

---

## Q75
**Question:** Which of these is a vital action to determine whether the BCDR effort has a chance of being successful?

A. Perform an integrity check on archived data to ensure that the backup process is not corrupting the data.
B. Encrypt all archived data in order to ensure that it can’t be exposed while at rest in the long term.
C. Periodically restore from backups.
D. Train all personnel on BCDR actions they should take to preserve health and human safety.

**Correct Answer:** C

**Explanation:** Try opening the backup now and then. If you never try, you don't know whether it works. A patch program needs an asset inventory, a test environment, a rollback path, and a way to verify installation. Offline machine images require attention before they rejoin production.

---

## Q76
**Question:** Patches do all the following except ________.

A. Address newly discovered vulnerabilities
B. Solve cloud interoperability problems
C. Add new features and capabilities to existing systems
D. Address performance issues

**Correct Answer:** B

**Explanation:** Patches fix and improve one thing. They don't make different clouds friends. Patching a running host and patching a saved VM image are separate tasks. Test the update against dependent applications, record the version, and verify it after the workload starts.

---

## Q77
**Question:** When applying patches, it is necessary to do all of the following except ________.

A. Test the patch in a sandbox that simulates the production environment
B. Put the patch through the formal change management process
C. Be prepared to roll back to the last known good build
D. Inform users of any impact/interruptions

**Correct Answer:** B

**Explanation:** Many patches are approved in advance, so the long formal process isn't always needed.

**⚠️ Less certain:** Follows question 61; many organizations do require it.

---

## Q78
**Question:** Which of the following is a risk associated with automated patching?

A. Users can be leveraged by intruders.
B. A patch might not be applicable to a given environment.
C. Patches can come loaded with malware, in a Trojan horse attack.
D. Automated patching is slow and inefficient.

**Correct Answer:** B

**Explanation:** The robot puts the same shoe on everybody, even if it doesn't fit. Patching a running host and patching a saved VM image are separate tasks. Test the update against dependent applications, record the version, and verify it after the workload starts.

---

## Q79
**Question:** Which of the following is a risk associated with automated patching, especially in the cloud?

A. Snapshot/saved VM images won’t take a patch.
B. Remote access disallows patching.
C. Cloud service providers aren’t responsible for patching.
D. Patches aren’t applied among all cloud data centers.

**Correct Answer:** A

**Explanation:** A sleeping virtual machine can't take its medicine, so it wakes up still sick. Patching a running host and patching a saved VM image are separate tasks. Test the update against dependent applications, record the version, and verify it after the workload starts.

---

## Q80
**Question:** Which of the following is a risk associated with automated patching, especially in the cloud?

A. Patches might interfere with some tenants’ production environments.
B. Patches don’t work with SaaS service models.
C. Patches don’t work with private cloud builds.
D. Vendors don’t issue patches to cloud providers.

**Correct Answer:** A

**Explanation:** A fix that helps one neighbor may break another's things. Patching a running host and patching a saved VM image are separate tasks. Test the update against dependent applications, record the version, and verify it after the workload starts.

---

## Q81
**Question:** Which of the following is a risk associated with manual patching, especially in the cloud?

A. It can happen too quickly.
B. Vendors only release patches that work with their proprietary automated tools.
C. It’s not scalable.
D. Users can be tricked into installing malware that looks like a patch.

**Correct Answer:** C

**Explanation:** Fixing a thousand machines by hand takes forever. The longer a vulnerable asset remains unpatched, the longer it remains exposed. Record accepted exceptions and compensating controls so the team can revisit that trade-off.

---

## Q82
**Question:** Which of the following is a risk associated with manual patching especially in the cloud?

A. No notice before the impact is realized
B. Lack of applicability to the environment
C. Patches may or may not address the vulnerability they were designed to fix.
D. The possibility for human error

**Correct Answer:** D

**Explanation:** Manual patching creates opportunities to skip a host, select an incorrect package, or overlook a failed installation. Inventory and post-installation checks make these errors easier to detect.

---

## Q83
**Question:** You are the security manager for an organization that uses the cloud for its production environment. According to your contract with the cloud provider, your organization is responsible for patching. A new patch is issued by one of your vendors. You decide not to apply it immediately, for fear of interoperability problems. What additional risk are you accepting?

A. The cloud provider will suspend your access for violating its terms of service.
B. The cloud provider may sue your organization for breach of contract.
C. Your organization is subject to the vulnerability the patch addresses.
D. Your end clients will no longer trust your organization, and this will hurt your revenue flow.

**Correct Answer:** C

**Explanation:** If you don't fix the hole, someone may come in through it. The longer a vulnerable asset remains unpatched, the longer it remains exposed. Record accepted exceptions and compensating controls so the team can revisit that trade-off.

---

## Q84
**Question:** You are the security manager for an organization that uses the cloud for its production environment. According to your contract with the cloud provider, your organization is responsible for patching. A new patch is issued by one of your vendors. You decide not to apply it immediately, for fear of interoperability problems. Who might impose penalties on your organization for this decision if the vulnerability is exploited?

A. The cloud provider
B. Regulators
C. Your end clients
D. Your ISP

**Correct Answer:** B

**Explanation:** The people who make the rules can punish you for not fixing. The longer a vulnerable asset remains unpatched, the longer it remains exposed. Record accepted exceptions and compensating controls so the team can revisit that trade-off.

---

## Q85
**Question:** Which of the following aspects of a cloud environment is most likely to add risk to the patch management process?

A. Variations in user training/familiarity with the cloud
B. A cloud services contract that specifies which parties are responsible for which aspects of patching
C. VMs located physically in one location but operating in different time zones
D. The prevalence of attacker activity at the time the patch is applied

**Correct Answer:** C

**Explanation:** Fixes happen at a chosen time, but "midnight" isn't the same for everyone. The longer a vulnerable asset remains unpatched, the longer it remains exposed. Record accepted exceptions and compensating controls so the team can revisit that trade-off.

---

## Q86
**Question:** Which type of web application monitoring most closely measures actual activity?

A. Synthetic performance monitoring
B. Real-user monitoring (RUM)
C. Security information and event management (SIEM)
D. Database application monitor (DAM)

**Correct Answer:** B

**Explanation:** Real-user monitoring watches what real people really do. Real-user monitoring records actual sessions and therefore reflects the users' devices and paths. Synthetic monitoring runs controlled transactions on a schedule, including when no users are active.

---

## Q87
**Question:** When utilizing real-user monitoring (RUM) for web application activity analysis, which of the following do you need to take into account?

A. False positives
B. Attacker baseline actions
C. Privacy concerns
D. Sandboxed environments

**Correct Answer:** C

**Explanation:** Watching real people may bother them, so think about their privacy. Real-user monitoring records actual sessions and therefore reflects the users' devices and paths. Synthetic monitoring runs controlled transactions on a schedule, including when no users are active.

---

## Q88
**Question:** Synthetic performance monitoring may be preferable to real user monitoring (RUM) because ________.

A. It costs less.
B. It is a more accurate depiction of user behavior.
C. It is more comprehensive.
D. It can take place in the cloud.

**Correct Answer:** C

**Explanation:** Pretend users can be made to try everything, so you test more. Real-user monitoring records actual sessions and therefore reflects the users' devices and paths. Synthetic monitoring runs controlled transactions on a schedule, including when no users are active.

---

## Q89
**Question:** You are the security manager for an organization with a cloud-based production environment. You are tasked with setting up the event monitoring and logging systems. In your jurisdiction, private entities are allowed to monitor all activity involving their systems, without exception. Which of the following best describes a logging motif you would recommend?

A. Logging every event, at all levels of granularity, including continual screen shots, keystroke logging, and browser history
B. Sufficient logging to reconstruct a narrative of events at some later date
C. Only logging data related to incidents after they have occurred
D. Logging specific data sets recommended by industry standards and guidelines

**Correct Answer:** B

**Explanation:** Write down enough to tell the story later. Too much is impossible to read. Synchronizing clocks makes it possible to place events from different hosts in order. Restrict access to logs because their contents may reveal account identifiers or sensitive activity.

---

## Q90
**Question:** Who should be performing log review?

A. Only certified, trained log review professionals with a great deal of experience with the logging tool
B. The internal audit body
C. External audit providers
D. Someone with knowledge of the operation and a security background

**Correct Answer:** D

**Explanation:** You need someone who knows both the job and the dangers. Synchronizing clocks makes it possible to place events from different hosts in order. Restrict access to logs because their contents may reveal account identifiers or sensitive activity.

---

## Q91
**Question:** Which of these subsystems is probably most important for acquiring useful log information?

A. Fan
B. RAM
C. Clock
D. UPS

**Correct Answer:** C

**Explanation:** If clocks are wrong, the story is out of order. Synchronizing clocks makes it possible to place events from different hosts in order. Restrict access to logs because their contents may reveal account identifiers or sensitive activity.

---

## Q92
**Question:** A SIEM (security information and event management) system does not eliminate the need for human participation in ________.

A. Log collection
B. Responding to alerts
C. Mathematical normalization of different logs
D. Detecting and alerts

**Correct Answer:** B

**Explanation:** A machine can shout "Help!", but a person decides what to do. Synchronizing clocks makes it possible to place events from different hosts in order. Restrict access to logs because their contents may reveal account identifiers or sensitive activity.

---

## Q93
**Question:** Log data should be protected ________.

A. One level below the sensitivity level of the systems from which it was collected
B. At least at the same sensitivity level as the systems from which it was collected
C. With encryption in transit, at rest, and in use
D. According to NIST guidelines

**Correct Answer:** B

**Explanation:** A diary about secrets is also secret. Guard it just as well. Synchronizing clocks makes it possible to place events from different hosts in order. Restrict access to logs because their contents may reveal account identifiers or sensitive activity.

---

## Q94
**Question:** Risk is usually viewed with consideration for all the following elements except ________.

A. Impact that could occur if a given circumstance is realized
B. The likelihood/probability a circumstance will occur
C. In the context of specific threats to an organization
D. According to risks recently realized by other organizations in the same industry

**Correct Answer:** D

**Explanation:** What happened to another company isn't the main thing. Look at threats, chance and harm to you. In quantitative analysis, single loss expectancy is asset value times exposure factor. Annualized loss expectancy multiplies that result by expected annual frequency; costs alone do not establish frequency.

---

## Q95
**Question:** Risk management entails evaluating all of the following except ________.

A. Threats
B. Vulnerabilities
C. Countermeasures
D. Customers

**Correct Answer:** D

**Explanation:** Risk is about dangers, weak spots and protections, not customers. In quantitative analysis, single loss expectancy is asset value times exposure factor. Annualized loss expectancy multiplies that result by expected annual frequency; costs alone do not establish frequency.

---

## Q96
**Question:** Impact resulting from risk being realized is often measured in terms of ________.

A. Amount of data lost
B. Money
C. Amount of property lost
D. Number of people affected

**Correct Answer:** B

**Explanation:** Counting the harm in money makes it easy to compare. In quantitative analysis, single loss expectancy is asset value times exposure factor. Annualized loss expectancy multiplies that result by expected annual frequency; costs alone do not establish frequency.

---

## Q97
**Question:** You are the security officer for a small nonprofit organization. You are tasked with performing a risk assessment for your organization; you have one month to complete it. The IT personnel you work with have been with the organization for many years and have built the systems and infrastructure from the ground up. They have little training and experience in the field of risk. Which type of risk assessment would you choose to conduct?

A. Quantitative
B. Qualitative
C. Pro forma
D. Informal

**Correct Answer:** B

**Explanation:** You have little time and no experts in numbers. So use words: high, medium, low. In quantitative analysis, single loss expectancy is asset value times exposure factor. Annualized loss expectancy multiplies that result by expected annual frequency; costs alone do not establish frequency.

---

## Q98
**Question:** Which of the following is most useful in determining the single loss expectancy (SLE) of an asset?

A. The frequency with which you expect that type of loss to occur
B. The dollar value of the asset
C. The sensitivity of the asset
D. The size and scope of the asset

**Correct Answer:** B

**Explanation:** To know how much you'd lose, first know how much it's worth. Single loss expectancy equals asset value multiplied by the fraction lost in one event. Annualizing that loss also requires an event frequency. A recurring insurance payment is a cost, not an estimate of how often fires occur.

---

## Q99
**Question:** Which of the following will likely best help you predict the annualized rate of occurrence (ARO) of a specific loss?

A. Threat intelligence data
B. Historical data
C. Vulnerability scans
D. Aggregation analysis

**Correct Answer:** B

**Explanation:** What happened before helps guess what will happen again. Single loss expectancy equals asset value multiplied by the fraction lost in one event. Annualizing that loss also requires an event frequency. A recurring insurance payment is a cost, not an estimate of how often fires occur.

---

## Q100
**Question:** Which of the following has the most effect on exposure factor (EF)?

A. The type of threat vector
B. The source location of the attack
C. The target of the attack
D. The jurisdiction where the attack takes place

**Correct Answer:** A

**Explanation:** Fire burns everything but a small leak spoils a bit. The kind of danger decides how much is lost. Single loss expectancy equals asset value multiplied by the fraction lost in one event. Annualizing that loss also requires an event frequency. A recurring insurance payment is a cost, not an estimate of how often fires occur.

---

## Q101
**Question:** You are a consultant, performing an external security review on a large manufacturing firm. You determine that its newest assembly plant, which cost $24 million, could be completely destroyed by a fire but that a fire suppression system could effectively protect the plant. The fire suppression system costs $15 million. An insurance policy that would cover the full replacement cost of the plant costs $1 million per month. What is the annual rate of occurrence (ARO) in this scenario?

A. 12
B. $24 million
C. 1
D. $10 million

**Correct Answer:** C

**Explanation:** The story gives no history, so the simple guess is once a year.

**⚠️ Less certain:** The number isn't truly derivable; 12 counts payments, and the others are dollar amounts.

---

## Q102
**Question:** You are a consultant performing an external security review on a large manufacturing firm. You determine that its newest assembly plant, which cost $24 million, could be completely destroyed by a fire but that a fire suppression system could effectively protect the plant. The fire suppression system costs $15 million. An insurance policy that would cover the full replacement cost of the plant costs $1 million per month. What would you recommend?

A. Accept the risk of fire, and save money by not spending anything on controls/ countermeasures.
B. Get the fire suppression system.
C. Get the insurance policy.
D. It is impossible to decide from this information.

**Correct Answer:** D

**Explanation:** The costs alone do not establish the best risk treatment. Fire frequency, control effectiveness, and the comparison period affect the decision. Single loss expectancy equals asset value multiplied by the fraction lost in one event. Annualizing that loss also requires an event frequency. A recurring insurance payment is a cost, not an estimate of how often fires occur.

---

## Q103
**Question:** You are a consultant performing an external security review on a large manufacturing firm. You determine that its newest assembly plant, which cost $24 million, could be completely destroyed by a fire but that a fire suppression system could effectively protect the plant. The fire suppression system costs $15 million. An insurance policy that would cover the full replacement cost of the plant costs $1 million per month. In order to establish the true annualized loss expectancy (ALE), you would need all of the following information except ________.

A. The amount of revenue generated by the plant
B. The rate at which the plant generates revenue
C. The length of time it would take to rebuild the plant
D. The amount of product the plant creates

**Correct Answer:** D

**Explanation:** Money lost and time to rebuild matter, but how many toys were made doesn't if you know the money. Single loss expectancy equals asset value multiplied by the fraction lost in one event. Annualizing that loss also requires an event frequency. A recurring insurance payment is a cost, not an estimate of how often fires occur.

---

## Q104
**Question:** You are a consultant performing an external security review on a large manufacturing firm. You determine that its newest assembly plant, which cost $24 million, could be completely destroyed by a fire but that a fire suppression system could effectively protect the plant. The fire suppression system costs $15 million. An insurance policy that would cover the full replacement cost of the plant costs $1 million per month. The plant generates $2 million of revenue each month. The time to rebuild the plant at the current location is six months. What should you recommend?

A. Accept the risk of fire, and save money by not spending anything on controls/ countermeasures.
B. Get the fire suppression system.
C. Get the insurance policy.
D. It is impossible to decide from this information.

**Correct Answer:** B

**Explanation:** The fire would cost $24 million plus $12 million in lost sales, $36 million in all. A $15 million protection is cheaper; insurance costs $12 million each year. Single loss expectancy equals asset value multiplied by the fraction lost in one event. Annualizing that loss also requires an event frequency. A recurring insurance payment is a cost, not an estimate of how often fires occur.

---

## Q105
**Question:** Risk mitigation must always also entail which other method of addressing risk?

A. Risk acceptance
B. Risk avoidance
C. Risk transfer
D. Risk attenuation

**Correct Answer:** A

**Explanation:** You can never remove all danger. The little bit left must be accepted. A safeguard can leave residual risk or introduce a new hazard. Evaluate both when deciding whether the remaining exposure is within the organization's risk tolerance.

---

## Q106
**Question:** Which of the following poses a secondary risk?

A. Fire exit signs
B. Oxygen-displacing fire suppression
C. Automated fire detection systems
D. Fail-safe fire egress paths

**Correct Answer:** B

**Explanation:** The protection itself can hurt: taking away air stops fire but also breathing. A safeguard can leave residual risk or introduce a new hazard. Evaluate both when deciding whether the remaining exposure is within the organization's risk tolerance.

---

## Q107
**Question:** Which of the following is not true about risk mitigation?

A. A given control/countermeasure should never cost more than the impact of the risk it mitigates.
B. Risk cannot be reduced to zero.
C. The end state of risk mitigation is risk at a tolerable level.
D. Risk mitigation is always the best means to address risk.

**Correct Answer:** D

**Explanation:** Reducing isn't always best. Sometimes you avoid, share or accept. A safeguard can leave residual risk or introduce a new hazard. Evaluate both when deciding whether the remaining exposure is within the organization's risk tolerance.

---

## Q108
**Question:** Which of the following is not true about risk mitigation?

A. The cost of the control/countermeasure per year is simple: the overall cost (of acquisition, implementation, and maintenance) divided by life span, in years.
B. Ignoring risk is not risk mitigation; ignoring risk is risk acceptance.
C. The cost of mitigation can be compared against the cost of a control/countermeasure to determine the optimum course of action.
D. Risk is fluid, so all risk assessments are pointless.

**Correct Answer:** D

**Explanation:** Even if things change, checking is still useful, like checking the weather. A safeguard can leave residual risk or introduce a new hazard. Evaluate both when deciding whether the remaining exposure is within the organization's risk tolerance.

---

## Q109
**Question:** Which comes first?

A. Accreditation
B. Operation
C. Maintenance
D. Certification

**Correct Answer:** D

**Explanation:** First you test (certify), then the boss agrees (accredit), and then it's used and cared for. Risk management connects control selection and assessment to a decision about residual risk. Monitoring after deployment keeps that decision tied to current operating conditions.

---

## Q110
**Question:** The NIST Risk Management Framework (RMF) is required for federal agencies in the United States. Which of the following is not a characteristic of the RMF?

A. Automation of controls wherever possible
B. Focuses on continual improvement and near real-time risk management
C. Is based on cost metrics and perceived threats
D. Links risk management at the process level to risk management at the managerial level

**Correct Answer:** C

**Explanation:** RMF isn't about cost and feelings. It's about steady checking, automation and connecting all levels. Risk management connects control selection and assessment to a decision about residual risk. Monitoring after deployment keeps that decision tied to current operating conditions.

---

## Q111
**Question:** Symmetric encryption involves ________.

A. Two key pairs, mathematically related
B. Unknown parties, sharing information
C. Signed certificates
D. A shared secret

**Correct Answer:** D

**Explanation:** Both friends share one secret key, like two copies of one house key. Symmetric encryption uses a shared secret. Participants may provision that secret over a separate trusted channel or derive it through an authenticated key agreement.

---

## Q112
**Question:** Symmetric encryption involves ________.

A. The Diffie-Hellman key exchange
B. Passing keys out of band
C. Mathematically related key pairs
D. A one-way mathematical algorithm for validating messages

**Correct Answer:** B

**Explanation:** Symmetric encryption requires both parties to have the same secret key. Passing it through a separately protected channel is one provisioning method. Authenticated key agreement is another, so out-of-band delivery is an option rather than an inherent requirement.

---
