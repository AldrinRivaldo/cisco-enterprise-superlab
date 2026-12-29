# Cisco Enterprise Superlab

**Aldrin Rivaldo Kumakauw** · Telecommunication Engineering, Telkom University

I used four Cisco Packet Tracer labs to trace how traffic crosses VLANs, moves between OSPF and EIGRP, and reaches public services through NAT. The collection includes 46 IOS configuration examples and a verification plan for each network.

[Verification plan](verification.md) · [Addressing and implementation notes](design.md)

## Network topologies

Each title links to the device configurations. The screenshots show the original Packet Tracer networks.

| [01 · Inter-VLAN routing & ACLs](configs/01/README.md) | [02 · OSPF & EIGRP redistribution](configs/02/README.md) |
|:---:|:---:|
| [![VLANs 10–90 and the OSPF core](topologies/01.webp)](topologies/01.webp) | [![EIGRP clients and OSPF servers](topologies/02.webp)](topologies/02.webp) |
| [9 configurations](configs/01/README.md) · [100% complete](evidence/01-progress.png) | [13 configurations](configs/02/README.md) · [100% complete](evidence/02-progress.png) |
| **[03 · Wireless access & NAT](configs/03/README.md)** | **[04 · EtherChannel & redundancy](configs/04/README.md)** |
| [![Wireless clients and the internet edge](topologies/03.webp)](topologies/03.webp) | [![Parallel switch links and the routed core](topologies/04.webp)](topologies/04.webp) |
| [11 configurations](configs/03/README.md) · [99% complete](evidence/03-progress.png) | [13 configurations](configs/04/README.md) · [98% complete](evidence/04-progress.png) |

## Engineering focus

| Lab | Traffic path | Key distinction |
| --- | --- | --- |
| 01 | Client VLAN to web server | A client may resolve a hostname while an ACL blocks access to the server. |
| 02 | EIGRP client to OSPF server | The server gateway needs a return route to the client subnet. |
| 03 | Wireless client to ISP | Outbound sessions use PAT. Inbound web traffic uses a static mapping. |
| 04 | Access switches to routed core | SW1 and SW2 use LACP. SW3 and SW4 use PAgP. |

The completion indicators belong to the original AgunaCourse CCNA 200-301 activities. The [IOS reference files](design.md) were reconstructed and checked offline.
