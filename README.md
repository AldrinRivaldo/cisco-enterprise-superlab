# Cisco Packet Tracer · Enterprise networking

**Aldrin Rivaldo Kumakauw**  /  Telkom University

Four AgunaCourse CCNA 200-301 Superlab exercises follow traffic from a client VLAN to an application. Each guide pairs the topology with IOS commands, endpoint settings and tests that distinguish a routing problem from an access policy.

| Lab | Focus | Devices | Original activity |
|---|---|---:|---:|
| [01 · VLAN gateways and server isolation](configs/01/README.md) | OSPF · ACL 101 | 9 | [100%](evidence/01-progress.png) |
| [02 · OSPF and EIGRP redistribution](configs/02/README.md) | EIGRP 10 · HTTPS | 13 | [100%](evidence/02-progress.png) |
| [03 · Wireless access and NAT](configs/03/README.md) | Rapid PVST · ACL 102 | 11 | [99%](evidence/03-progress.png) |
| [04 · EtherChannel and gateway resilience](configs/04/README.md) | VTP · HSRP · NTP | 13 | [98%](evidence/04-progress.png) |

[Deployment notes](design.md) · [Test matrix](verification.md) · [Offline checks](verify.py)

## Topology gallery

| [01 · Server isolation](configs/01/README.md) | [02 · Route exchange](configs/02/README.md) |
|---|---|
| [![Campus gateways](topologies/01.webp)](configs/01/README.md) | [![Routing domains](topologies/02.webp)](configs/02/README.md) |
| **[03 · Internet edge](configs/03/README.md)** | **[04 · Gateway redundancy](configs/04/README.md)** |
| [![Wireless and NAT](topologies/03.webp)](configs/03/README.md) | [![Redundant campus](topologies/04.webp)](configs/04/README.md) |

## How to read the evidence

The screenshots show progress in the original activities. The 46 device files are reconstructions based on the diagrams and task sheets. Run `python3 verify.py` for static checks. The revised commands still need a simulator run before claiming new scores.

Training scenarios by AgunaCourse. Configuration examples and documentation by Aldrin Rivaldo Kumakauw.
