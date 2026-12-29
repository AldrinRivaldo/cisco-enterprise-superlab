# Cisco Enterprise Superlab

**Aldrin Rivaldo Kumakauw** · Telecommunication Engineering, Telkom University

I used Cisco Packet Tracer to configure and troubleshoot four enterprise networks from AgunaCourse’s CCNA 200-301 Superlab series. The course supplied the topologies and tasks. My work covered switching, routing, access policies and network services.

| Lab | Engineering question | Packet Tracer completion |
| --- | --- | --- |
| [01 · Inter-VLAN routing](evidence/01.png) | Can a client reach the web server by name across VLANs? | [100%](evidence/01-progress.png) |
| [02 · Route redistribution](evidence/02.png) | Can clients in the EIGRP domain reach servers in the OSPF domain and receive replies? | [100%](evidence/02-progress.png) |
| [03 · Internet edge](evidence/03.png) | How do internal clients reach the ISP and external clients reach a published service? | [99%](evidence/03-progress.png) |
| [04 · Redundant switching](evidence/04.png) | Which links form an EtherChannel and which paths does spanning tree use? | [98%](evidence/04-progress.png) |

Each percentage is the activity indicator at capture time. The screenshots do not identify the outstanding items in labs 03 and 04.

## Lab 02 · Following the return path

![Packet Tracer topology with EIGRP clients on the left and OSPF servers on the right](evidence/02.png)

The DNS and web servers sit in VLAN 100 on the OSPF side. A client on the EIGRP side needs a route to that subnet. The server gateway also needs a route back to the client subnet. I would check both routes before troubleshooting DNS or changing access lists.

[Open the verification plan for all four labs](verification.md)

## Evidence and scope

The images are excerpts from my Packet Tracer sessions. The right edges of the last two networks extend beyond the captured viewport. I have omitted course activity files, task text and credentials. This repository documents the lab scope and observed completion indicators. Device configuration exports and CLI test logs are still pending.
