# Chapter 4: Communication and Network Security (Domain 4) — Questions

Source: "CISSP Official (ISC)2 Practice Tests, 2nd Edition", Chapter 4.

---

## Q1
What important factor differentiates Frame Relay from X.25?

A. Frame Relay supports multiple PVCs over a single WAN carrier connection.
B. Frame Relay is a cell-switching technology instead of a packet-switching technology like X.25.
C. Frame Relay does not provide a committed information rate (CIR).
D. Frame Relay only requires a DTE on the provider side.

---

## Q2
During a security assessment of a wireless network, Jim discovers that LEAP is in use on a network using WPA. What recommendation should Jim make?

A. Continue to use LEAP. It provides better security than TKIP for WPA networks.
B. Use an alternate protocol like PEAP or EAP-TLS and implement WPA2 if supported.
C. Continue to use LEAP to avoid authentication issues, but move to WPA2.
D. Use an alternate protocol like PEAP or EAP-TLS, and implement Wired Equivalent Privacy to avoid wireless security issues.

---

## Q3
Ben has connected his laptop to his tablet PC using an 802.11g connection. What wireless network mode has he used to connect these devices?

A. Infrastructure mode
B. Wired extension mode
C. Ad hoc mode
D. Stand-alone mode

---

## Q4
Lauren's and Nick's PCs simultaneously send traffic by transmitting at the same time. What network term describes the range of systems on a network that could be affected by this same issue?

A. The subnet
B. The supernet
C. A collision domain
D. A broadcast domain

---

## Q5
Sarah is manually reviewing a packet capture of TCP traffic and finds that a system is setting the RST flag in the TCP packets it sends repeatedly during a short period of time. What does this flag mean in the TCP packet header?

A. RST flags mean "Rest." The server needs traffic to briefly pause.
B. RST flags mean "Relay-set." The packets will be forwarded to the address set in the packet.
C. RST flags mean "Resume Standard." Communications will resume in their normal format.
D. RST means "Reset." The TCP session will be disconnected.

---

## Q6
Gary is deploying a wireless network and wants to deploy the fastest possible wireless technology. Due to technical constraints, he is limited to using a 2.4 GHz option. Which one of the following wireless networking standards should he use?

A. 802.11a
B. 802.11g
C. 802.11n
D. 802.11ac

---

## Q7
Match each of the numbered TCP ports listed with the associated lettered protocol provided:

**TCP ports**

1. 23
2. 25
3. 143
4. 515

**Protocols**

A. SMTP
B. LPD
C. IMAP
D. Telnet

---

## Q8
Chris is configuring an IDS to monitor for unencrypted FTP traffic. What ports should Chris use in his configuration?

A. TCP 20 and 21
B. TCP 21 only
C. UDP port 69
D. TCP port 21 and UDP port 21

---

## Q9
FHSS, DSSS, and OFDM all use what wireless communication method that occurs over multiple frequencies simultaneously?

A. WiFi
B. Spread Spectrum
C. Multiplexing
D. Orthogonal modulation

---

## Q10
Brian is selecting an authentication protocol for a PPP connection. He would like to select an option that encrypts both usernames and passwords and protects against replay using a challenge/response dialog. He would also like to reauthenticate remote systems periodically. Which protocol should he use?

A. PAP
B. CHAP
C. EAP
D. LEAP

---

## Q11
Which one of the following protocols is commonly used to provide backend authentication services for a VPN?

A. HTTPS
B. RADIUS
C. ESP
D. AH

---

## Q12 [SKIPPED - requires image: network topology diagram showing computers connected in a circular arrangement]

---

## Q13 [SKIPPED - requires image: layered network security diagram with firewall, router, switch, web server, and VPN concentrator]

---

## Q14 [SKIPPED - requires image: layered network security diagram with firewall, router, switch, web server, and VPN concentrator]

---

**Scenario for Q13-15:** Chris is designing layered network security for his organization. In the accompanying diagram, the Internet connects down to a Firewall at a link labelled A. From the firewall, a link labelled B runs across to a Web Server. Below the firewall sits a Router, from which a link labelled C runs across to a VPN Concentrator. Below the router is a Switch, which connects down to five user workstations.

---

## Q15
(Chris's layered network diagram scenario) If Chris wants to stop cross-site scripting attacks against the web server, what is the best device for this purpose, and where should he put it?

A. A firewall, location A
B. An IDS, location A
C. An IPS, location B
D. A WAF, location C

---

## Q16
Susan is deploying a routing protocol that maintains a list of destination networks with metrics that include the distance in hops to them and the direction traffic should be sent to them. What type of protocol is she using?

A. A link-state protocol
B. A link-distance protocol
C. A destination metric protocol
D. A distance-vector protocol

---

## Q17
Ben has configured his network to not broadcast an SSID. Why might Ben disable SSID broadcast, and how could his SSID be discovered?

A. Disabling SSID broadcast prevents attackers from discovering the encryption key. The SSID can be recovered from decrypted packets.
B. Disabling SSID broadcast hides networks from unauthorized personnel. The SSID can be discovered using a wireless sniffer.
C. Disabling SSID broadcast prevents issues with beacon frames. The SSID can be recovered by reconstructing the BSSID.
D. Disabling SSID broadcast helps avoid SSID conflicts. The SSID can be discovered by attempting to connect to the network.

---

## Q18
What network tool can be used to protect the identity of clients while providing Internet access by accepting client requests, altering the source addresses of the requests, mapping requests to clients, and sending the modified requests out to their destination?

A. A gateway
B. A proxy
C. A router
D. A firewall

---

## Q19
During troubleshooting, Chris uses the nslookup command to check the IP address of a host he is attempting to connect to. The IP he sees in the response is not the IP that should resolve when the lookup is done. What type of attack has likely been conducted?

A. DNS spoofing
B. DNS poisoning
C. ARP spoofing
D. A Cain attack

---

## Q20
A remote access tool that copies what is displayed on a desktop PC to a remote computer is an example of what type of technology?

A. Remote node operation
B. Screen scraping
C. Remote control
D. RDP

---

## Q21
Which email security solution provides two major usage modes: (1) signed messages that provide integrity, sender authentication, and nonrepudiation; and (2) an enveloped message mode that provides integrity, sender authentication, and confidentiality?

A. S/MIME
B. MOSS
C. PEM
D. DKIM

---

## Q22
During a security assessment, Jim discovers that the organization he is working with uses a multilayer protocol to handle SCADA systems and recently connected the SCADA network to the rest of the organization's production network. What concern should he raise about serial data transfers carried via TCP/IP?

A. SCADA devices that are now connected to the network can now be attacked over the network.
B. Serial data over TCP/IP cannot be encrypted.
C. Serial data cannot be carried in TCP packets.
D. TCP/IP's throughput can allow for easy denial of service attacks against serial devices.

---

## Q23
What type of key does WEP use to encrypt wireless communications?

A. An asymmetric key
B. Unique key sets for each host
C. A predefined shared static key
D. Unique asymmetric keys for each host

---

## Q24
Arnold is receiving reports from end users that their internet connections are extremely slow. He looks at the firewall and determines that there are thousands of unexpected inbound connections per second arriving from all over the world. What type of attack is most likely occurring?

A. A worm
B. A denial of service attack
C. A virus
D. A smurf attack

---

## Q25
What speed and frequency range is used by 802.11n?

A. 54 Mbps, 5 GHz
B. 200+ Mbps, 5GHz
C. 200+ Mbps, 2.4 and 5 GHz
D. 1 Gbps, 5 GHz

---

## Q26
The Address Resolution Protocol (ARP) and the Reverse Address Resolution Protocol (RARP) operate at what layer of the OSI model?

A. Layer 1
B. Layer 2
C. Layer 3
D. Layer 4

---

## Q27
Which of the following is a converged protocol that allows storage mounts over TCP, and which is frequently used as a lower-cost alternative to Fibre Channel?

A. MPLS
B. SDN
C. VoIP
D. iSCSI

---

## Q28
Chris is building an Ethernet network and knows that he needs to span a distance of more than 150 meters with his 1000BaseT network. What network technology should he use to help with this?

A. Install a repeater or a concentrator before 100 meters.
B. Use Category 7 cable, which has better shielding for higher speeds.
C. Install a gateway to handle the distance.
D. Use STP cable to handle the longer distance at high speeds.

---

**Scenario for Q29-31:** Lauren's organization has used a popular messaging service for a number of years. Recently, concerns have been raised about the use of messaging. In the accompanying diagram, internal workstations A and C connect to a Switch, which connects up through a Router and then a Firewall at a link labelled A to the Internet; an external system B sits beyond the Internet. Messaging traffic from workstation A travels via TCP 80 up through the switch and out across the Internet to system B, also labelled as messaging traffic via TCP 80.

---

## Q29
(Lauren's messaging diagram scenario) What protocol is the messaging traffic most likely to use based on the diagram?

A. SLACK
B. HTTP
C. SMTP
D. HTTPS

---

## Q30
(Lauren's messaging diagram scenario) What security concern does sending internal communications from A to B raise?

A. The firewall does not protect system B.
B. System C can see the broadcast traffic from system A to B.
C. It is traveling via an unencrypted protocol.
D. Messaging does not provide nonrepudation.

---

## Q31
(Lauren's messaging diagram scenario) How could Lauren's company best address a desire for secure messaging for users of internal systems A and C?

A. Use a third-party messaging service.
B. Implement and use a locally hosted service.
C. Use HTTPS.
D. Discontinue use of messaging and instead use email, which is more secure.

---

## Q32
Which of the following drawbacks is a concern when multilayer protocols are allowed?

A. A range of protocols may be used at higher layers.
B. Covert channels are allowed.
C. Filters cannot be bypassed.
D. Encryption can't be incorporated at multiple layers.

---

## Q33
What network topology is shown in the following image? The diagram shows five workstations, three on the left and two on the right, each connected by its own short horizontal drop cable to a single shared vertical backbone line running down the middle, with no central device and no closed loop.

A. A ring
B. A star
C. A bus
D. A mesh

---

## Q34
Chris uses a cellular hot spot (modem) to provide internet access when he is traveling. If he leaves the hot spot connected to his PC while his PC is on his organization's corporate network, what security issue might he cause?

A. Traffic may not be routed properly, exposing sensitive data.
B. His system may act as a bridge from the internet to the local network.
C. His system may be a portal for a reflected DDoS attack.
D. Security administrators may not be able to determine his IP address if a security issue occurs.

---

## Q35
In her role as an information security professional, Susan has been asked to identify areas where her organization's wireless network may be accessible even though it isn't intended to be. What should Susan do to determine where her organization's wireless network is accessible?

A. A site survey
B. Warwalking
C. Wardriving
D. A design map

---

## Q36
The DARPA TCP/IP model's Application layer matches up to what three OSI model layers?

A. Application, Presentation, and Transport.
B. Presentation, Session, and Transport.
C. Application, Presentation, and Session.
D. There is not a direct match. The TCP model was created before the OSI model.

---

## Q37
One of Susan's attacks during a penetration test involves inserting false ARP data into a system's ARP cache. When the system attempts to send traffic to the address it believes belongs to a legitimate system, it will instead send that traffic to a system she controls. What is this attack called?

A. RARP flooding
B. ARP cache poisoning
C. A denial of ARP attack
D. ARP buffer blasting

---

## Q38
Sue modifies her MAC address to one that is allowed on a network that uses MAC filtering to provide security. What is the technique Sue used, and what nonsecurity issue could her actions cause?

A. Broadcast domain exploit, address conflict
B. Spoofing, token loss
C. Spoofing, address conflict
D. Sham EUI creation, token loss

---

## Q39
Jim's audit of a large organization's traditional PBX showed that Direct Inward System Access (DISA) was being abused by third parties. What issue is most likely to lead to this problem?

A. The PBX was not fully patched.
B. The dial-in modem lines use unpublished numbers.
C. DISA is set up to only allow local calls.
D. One or more users' access codes have been compromised.

---

## Q40
SMTP, HTTP, and SNMP all occur at what layer of the OSI model?

A. Layer 4
B. Layer 5
C. Layer 6
D. Layer 7

---

## Q41
Lauren uses the ping utility to check whether a remote system is up as part of a penetration testing exercise. If she does not want to see her own ping packets, what protocol should she filter out from her packet sniffer's logs?

A. UDP
B. TCP
C. IP
D. ICMP

---

## Q42
Lauren wants to provide port-based authentication on her network to ensure that clients must authenticate before using the network. What technology is an appropriate solution for this requirement?

A. 802.11a
B. 802.3
C. 802.15.1
D. 802.1x

---

## Q43
Ben has deployed a 1000BaseT 1 gigabit network and needs to run a cable to another building. If Ben is running his link directly from a switch to another switch in that building, what is the maximum distance Ben can cover according to the 1000BaseT specification?

A. 2 kilometers
B. 500 meters
C. 185 meters
D. 100 meters

---

## Q44
Jim is building the network for a remote site that only has ISDN as an option for connectivity. What type of ISDN should he look for to get the maximum speed possible?

A. BRI
B. BPRI
C. PRI
D. D channel

---

## Q45
SPIT attacks target what technology?

A. Virtualization platforms
B. Web services
C. VoIP systems
D. Secure Process Internal Transfers

---

## Q46
What does a bluesnarfing attack target?

A. Data on IBM systems
B. An outbound phone call via Bluetooth
C. 802.11b networks
D. Data from a Bluetooth-enabled device

---

## Q47
Which of the following options includes standards or protocols that exist in layer 6 of the OSI model?

A. NFS, SQL, and RPC
B. TCP, UDP, and TLS
C. JPEG, ASCII, and MIDI
D. HTTP, FTP, and SMTP

---

## Q48
What network topology is shown here? The diagram shows four workstations arranged at the corners of a square, with links along all four sides plus both diagonals, so that every workstation is directly connected to every other workstation.

A. A ring
B. A bus
C. A star
D. A mesh

---

## Q49
There are four common VPN protocols. Which group listed contains all of the common VPN protocols?

A. PPTP, LTP, L2TP, IPsec
B. PPP, L2TP, IPsec, VNC
C. PPTP, L2F, L2TP, IPsec
D. PPTP, L2TP, IPsec, SPAP

---

## Q50
What network technology is best described as a token-passing network that uses a pair of rings with traffic flowing in opposite directions?

A. A ring topology
B. Token Ring
C. FDDI
D. SONET

---

## Q51
Which OSI layer includes electrical specifications, protocols, and interface standards?

A. The Transport layer
B. The Device layer
C. The Physical layer
D. The Data Link layer

---

## Q52
Ben is designing a Wi-Fi network and has been asked to choose the most secure option for the network. Which wireless security standard should he choose?

A. WPA2
B. WPA
C. WEP
D. AES

---

## Q53
If your organization needs to allow attachments in email to support critical business processes, what are the two best options for helping to avoid security problems caused by attachments?

A. Train your users and use antimalware tools.
B. Encrypt your email and use antimalware tools.
C. Train your users and require S/MIME for all email.
D. Use S/MIME by default and remove all ZIP (.zip) file attachments.

---

## Q54
Segmentation, sequencing, and error checking all occur at what layer of the OSI model that is associated with SSL, TLS, and UDP?

A. The Transport layer
B. The Network layer
C. The Session layer
D. The Presentation layer

---

## Q55
The Windows ipconfig command displays the following information: BC-5F-F4-7B-4B-7D. What term describes this, and what information can usually be gathered from it?

A. The IP address, the network location of the system
B. The MAC address, the network interface card's manufacturer
C. The MAC address, the media type in use
D. The IPv6 client ID, the network interface card's manufacturer

---

## Q56
Chris has been asked to choose between implementing PEAP and LEAP for wireless authentication. What should he choose, and why?

A. LEAP, because it fixes problems with TKIP, resulting in stronger security
B. PEAP, because it implements CCMP for security
C. LEAP, because it implements EAP-TLS for end-to-end session encryption
D. PEAP, because it can provide a TLS tunnel that encapsulates EAP methods, protecting the entire session

---

## Q57
Ben is troubleshooting a network and discovers that the NAT router he is connected to has the 192.168.x.x subnet as its internal network and that its external IP is 192.168.1.40. What problem is he encountering?

A. 192.168.x.x is a nonroutable network and will not be carried to the Internet.
B. 192.168.1.40 is not a valid address because it is reserved by RFC 1918.
C. Double NATing is not possible using the same IP range.
D. The upstream system is unable to de-encapsulate his packets and he needs to use PAT instead.

---

## Q58
What is the default subnet mask for a Class B network?

A. 255.0.0.0
B. 255.255.0.0
C. 255.254.0.0
D. 255.255.255.0

---

## Q59
Jim's organization uses a traditional PBX for voice communication. What is the most common security issue that its internal communications are likely to face, and what should he recommend to prevent it?

A. Eavesdropping, encryption
B. Man-in-the-middle attacks, end-to-end encryption
C. Eavesdropping, physical security
D. Wardialing, deploy an IPS

---

## Q60
What common security issue is often overlooked with cordless phones?

A. Their signal is rarely encrypted and thus can be easily monitored.
B. They use unlicensed frequencies.
C. They can allow attackers access to wireless networks.
D. They are rarely patched and are vulnerable to malware.

---

## Q61
Lauren's organization has deployed VoIP phones on the same switches that the desktop PCs are on. What security issue could this create, and what solution would help?

A. VLAN hopping; use physically separate switches.
B. VLAN hopping; use encryption.
C. Caller ID spoofing; MAC filtering.
D. Denial of service attacks; use a firewall between networks.

---

**Scenario for Q62-65:** For these questions, refer to a stateful inspection firewall running the rulebase shown here. The source ports have been omitted from the figure, but you may assume that they are specified correctly. Rule 1: ALLOW, source IP ANY, destination IP 10.1.0.50, destination port 80. Rule 2: DENY, source IP 15.246.10.1, destination IP 10.1.0.50, destination port 80. Rule 3: ALLOW, source IP ANY, destination IP 10.1.0.26, destination port 25. Rule 4: ALLOW, source IP ANY, destination IP 10.1.0.26, destination port 465.

---

## Q62
(Firewall rulebase scenario) Which one of the following rules is not shown in the rulebase but will be enforced by the firewall?

A. Stealth
B. Implicit deny
C. Connection proxy
D. Egress filter

---

## Q63
(Firewall rulebase scenario) What type of server is running at IP address 10.1.0.26?

A. Email
B. Web
C. FTP
D. Database

---

## Q64
(Firewall rulebase scenario) The system at 15.246.10.1 attempts HTTP and HTTPS connections to the web server running at 10.1.0.50. Which one of the following statements is true about that connection?

A. Both connections will be allowed.
B. Both connections will be blocked.
C. The HTTP connection will be allowed, and the HTTPS connection will be blocked.
D. The HTTP connection will be blocked, and the HTTPS connection will be allowed.

---

## Q65
(Firewall rulebase scenario) What value should be used to fill in the source port for rule #3?

A. 25
B. 465
C. 80
D. Any

---

## Q66
Data streams occur at what three layers of the OSI model?

A. Application, Presentation, and Session
B. Presentation, Session, and Transport
C. Physical, Data Link, and Network
D. Data Link, Network, and Transport

---

## Q67
Chris needs to design a firewall architecture that can support a DMZ, a database, and a private internal network in a secure manner that separates each function. What type of design should he use, and how many firewalls does he need?

A. A four-tier firewall design with two firewalls
B. A two-tier firewall design with three firewalls
C. A three-tier firewall design with at least one firewall
D. A single-tier firewall design with three firewalls

---

## Q68
Lauren's networking team has been asked to identify a technology that will allow them to dynamically change the organization's network by treating the network like code. What type of architecture should she recommend?

A. A network that follows the 5-4-3 rule
B. A converged network
C. A software-defined network
D. A hypervisor-based network

---

## Q69
Cable modems, ISDN, and DSL are all examples of what type of technology?

A. Baseband
B. Broadband
C. Digital
D. Broadcast

---

## Q70
What type of firewall design is shown in the following image? The diagram shows the Internet connecting to a Router, the router connecting to a single Firewall, and that firewall connecting directly to the Private Network, with no separate DMZ or additional protected segments hanging off it.

A. Single tier
B. Two tier
C. Three tier
D. Next generation

---

## Q71
During a review of her organization's network, Angela discovered that it was suffering from broadcast storms and that contractors, guests, and organizational administrative staff were on the same network segment. What design change should Angela recommend?

A. Require encryption for all users.
B. Install a firewall at the network border.
C. Enable spanning tree loop detection.
D. Segment the network based on functional requirements.

---

## Q72
ICMP, RIP, and network address translation all occur at what layer of the OSI model?

A. Layer 1
B. Layer 2
C. Layer 3
D. Layer 4

---

**Scenario for Q73-75:** Ben is an information security professional at an organization that is replacing its physical servers with virtual machines. As the organization builds its virtual environment, it is decreasing the number of physical servers it uses while purchasing more powerful servers to act as the virtualization platforms.

---

## Q73
(Ben's virtualization scenario) The IDS Ben is responsible for is used to monitor communications in the data center using a mirrored port on the data center switch. What traffic will Ben see once the majority of servers in the data center have been virtualized?

A. The same traffic he currently sees
B. All inter-VM traffic
C. Only traffic sent outside the VM environment
D. All inter-hypervisor traffic

---

## Q74
(Ben's virtualization scenario) The VM administrators recommend enabling cut and paste between virtual machines. What security concern should Ben raise about this practice?

A. It can cause a denial of service condition.
B. It can serve as a covert channel.
C. It can allow viruses to spread.
D. It can bypass authentication controls.

---

## Q75
(Ben's virtualization scenario) Ben is concerned about exploits that allow VM escape. What option should Ben suggest to help limit the impact of VM escape exploits?

A. Separate virtual machines onto separate physical hardware based on task or data types.
B. Use VM escape detection tools on the underlying hypervisor.
C. Restore machines to their original snapshots on a regular basis.
D. Use a utility like Tripwire to look for changes in the virtual machines.

---

## Q76
WPA2's Counter Mode Cipher Block Chaining Message Authentication Mode Protocol (CCMP) is based on which common encryption scheme?

A. DES
B. 3DES
C. AES
D. TLS

---

## Q77
When a host on an Ethernet network detects a collision and transmits a jam signal, what happens next?

A. The host that transmitted the jam signal is allowed to retransmit while all other hosts pause until that transmission is received successfully.
B. All hosts stop transmitting, and each host waits a random period of time before attempting to transmit again.
C. All hosts stop transmitting, and each host waits a period of time based on how recently it successfully transmitted.
D. Hosts wait for the token to be passed and then resume transmitting data as they pass the token.

---

## Q78
What is the speed of a T3 line?

A. 128 kbps
B. 1.544 Mbps
C. 44.736 Mbps
D. 155 Mbps

---

## Q79
What type of firewall design does the following image show? The diagram shows the Internet connecting to a Router, the router connecting to a single Firewall, and that firewall having two separate protected legs coming off it: one to the Private Network and a second one to a DMZ.

A. A single-tier firewall
B. A two-tier firewall
C. A three-tier firewall
D. A fully protected DMZ firewall

---

## Q80
What challenge is most common for endpoint security system deployments?

A. Compromises
B. The volume of data
C. Monitoring encrypted traffic on the network
D. Handling non-TCP protocols

---

## Q81
What type of address is 127.0.0.1?

A. A public IP address
B. An RFC 1918 address
C. An APIPA address
D. A loopback address

---

## Q82
Susan is writing a best practices statement for her organizational users who need to use Bluetooth. She knows that there are many potential security issues with Bluetooth and wants to provide the best advice she can. Which of the following sets of guidance should Susan include?

A. Use Bluetooth's built-in strong encryption, change the default PIN on your device, turn off discovery mode, and turn off Bluetooth when it's not in active use.
B. Use Bluetooth only for those activities that are not confidential, change the default PIN on your device, turn off discovery mode, and turn off Bluetooth when it's not in active use.
C. Use Bluetooth's built-in strong encryption, use extended (8 digit or longer) Bluetooth PINs, turn off discovery mode, and turn off Bluetooth when it's not in active use.
D. Use Bluetooth only for those activities that are not confidential, use extended (8 digit or longer) Bluetooth PINs, turn off discovery mode, and turn off Bluetooth when it's not in active use.

---

## Q83
What type of networking device is most commonly used to assign endpoint systems to VLANs?

A. Firewall
B. Router
C. Switch
D. Hub

---

## Q84
Steve has been tasked with implementing a network storage protocol over an IP network. What storage-centric converged protocol is he likely to use in his implementation?

A. MPLS
B. FCoE
C. SDN
D. VoIP

---

## Q85
What type of network device modulates between an analog carrier signal and digital information for computer communications?

A. A bridge
B. A router
C. A brouter
D. A modem

---

## Q86
Place the layers of the OSI model shown here in the appropriate order, from layer 1 to layer 7.

A. Application
B. Data Link
C. Network
D. Physical
E. Presentation
F. Session
G. Transport

---

## Q87
A denial of service (DoS) attack that sends fragmented TCP packets is known as what kind of attack?

A. Christmas tree
B. Teardrop
C. Stack killer
D. Frag grenade

---

## Q88
Phillip maintains a modem bank in support of several legacy services used by his organization. Which one of the following protocols is most appropriate for this purpose?

A. SLIP
B. SLAP
C. PPTP
D. PPP

---

## Q89
One of the findings that Jim made when performing a security audit was the use of non-IP protocols in a private network. What issue should Jim point out that may result from the use of these non-IP protocols?

A. They are outdated and cannot be used on modern PCs.
B. They may not be able to be filtered by firewall devices.
C. They may allow Christmas tree attacks.
D. IPX extends on the IP protocol and may not be supported by all TCP stacks.

---

## Q90
Angela needs to choose between EAP, PEAP, and LEAP for secure authentication. Which authentication protocol should she choose and why?

A. EAP, because it provides strong encryption by default
B. LEAP, because it provides frequent reauthentication and changing of WEP keys
C. PEAP, because it provides encryption and doesn't suffer from the same vulnerabilities that LEAP does
D. None of these options can provide secure authentication, and an alternate solution should be chosen.

---

## Q91
Lauren has been asked to replace her organization's PPTP implementation with an L2TP implementation for security reasons. What is the primary security reason that L2TP would replace PPTP?

A. L2TP can use IPsec.
B. L2TP creates a point-to-point tunnel, avoiding multipoint issues.
C. PPTP doesn't support EAP.
D. PPTP doesn't properly encapsulate PPP packets.

---

## Q92
Jim is building a research computing system that benefits from being part of a full mesh topology between systems. In a five-node full mesh topology design, how many connections will an individual node have?

A. Two
B. Three
C. Four
D. Five

---

## Q93
What topology correctly describes Ethernet?

A. A ring
B. A star
C. A mesh
D. A bus

---

## Q94
What type of attack is most likely to occur after a successful ARP spoofing attempt?

A. A DoS attack
B. A Trojan
C. A replay attack
D. A man-in-the-middle attack

---

## Q95
What speed is Category 3 UTP cable rated for?

A. 5 Mbps
B. 10 Mbps
C. 100 Mbps
D. 1000 Mbps

---

## Q96
What issue occurs when data transmitted over one set of wires is picked up by another set of wires?

A. Magnetic interference
B. Crosstalk
C. Transmission absorption
D. Amplitude modulation

---

## Q97
What two key issues with the implementation of RC4 make Wired Equivalent Privacy (WEP) even weaker than it might otherwise be?

A. Its use of a static common key and client-set encryption algorithms
B. Its use of a static common key and a limited number of initialization vectors
C. Its use of weak asymmetric keys and a limited number of initialization vectors
D. Its use of a weak asymmetric key and client-set encryption algorithms

---

## Q98
Chris is setting up a hotel network and needs to ensure that systems in each room or suite can connect to each other, but systems in other suites or rooms cannot. At the same time, he needs to ensure that all systems in the hotel can reach the internet. What solution should he recommend as the most effective business solution?

A. Per-room VPNs
B. VLANs
C. Port security
D. Firewalls

---

## Q99
During a forensic investigation, Charles is able to determine the Media Access Control address of a system that was connected to a compromised network. Charles knows that MAC addresses are tied back to a manufacturer or vendor and are part of the fingerprint of the system. To which OSI layer does a MAC address belong?

A. The Application layer
B. The Session layer
C. The Physical layer
D. The Data Link layer

---

## Q100
Ben knows that his organization wants to be able to validate the identity of other organizations based on their domain name when receiving and sending email. What tool should Ben recommend?

A. PEM
B. S/MIME
C. DKIM
D. MOSS

---
