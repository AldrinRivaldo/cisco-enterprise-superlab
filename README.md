# Cisco Enterprise Superlab

**Aldrin Rivaldo Kumakauw** · Telecommunication Engineering, Telkom University

I used four Cisco Packet Tracer labs to trace how traffic crosses VLANs, moves between OSPF and EIGRP, and reaches public services through NAT. The collection includes 46 IOS configuration examples and a verification plan for each network.

[Verification plan](verification.md) · [Addressing and implementation notes](design.md)

## Network topologies

Select a topology to enlarge it or a lab title to open its device configurations.

| [01 · Inter-VLAN routing & ACLs](configs/01/README.md) | [02 · OSPF & EIGRP redistribution](configs/02/README.md) |
|:---:|:---:|
| [![VLANs 10–90 and the OSPF core](topologies/01.webp)](topologies/01.webp) | [![EIGRP clients and OSPF servers](topologies/02.webp)](topologies/02.webp) |
| [9 configurations](configs/01/README.md) · [100% complete](evidence/01-progress.png) | [13 configurations](configs/02/README.md) · [100% complete](evidence/02-progress.png) |
| **[03 · Wireless access & NAT](configs/03/README.md)** | **[04 · EtherChannel & redundancy](configs/04/README.md)** |
| [![Wireless clients and the internet edge](topologies/03.webp)](topologies/03.webp) | [![Parallel switch links and the routed core](topologies/04.webp)](topologies/04.webp) |
| [11 configurations](configs/03/README.md) · [99% complete](evidence/03-progress.png) | [13 configurations](configs/04/README.md) · [98% complete](evidence/04-progress.png) |

## What to test

- **01 · Access control** — Compare web access from VLANs 10 and 20 while checking that both clients can resolve the server name.
- **02 · Return routing** — Trace a request to VLAN 100 and check how the server gateway learns the route back to the client.
- **03 · NAT** — Compare the translation an outbound wireless session creates with the static mapping for inbound web traffic.
- **04 · Link redundancy** — Disconnect one member of each LACP and PAgP bundle and check which ports continue forwarding traffic.

Completion figures come from the original AgunaCourse CCNA 200-301 activities. The [IOS examples](design.md) were reconstructed and checked offline.
