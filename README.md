# Cisco Enterprise Superlab

**Aldrin Rivaldo Kumakauw** · Telecommunication Engineering, Telkom University

I used Cisco Packet Tracer to explore how traffic moves from a user VLAN to a server across multiple routing domains. Four labs cover the path from the access switch to the internet edge.

[Device configurations](#lab-index) · [Test plan](verification.md) · [Implementation notes](design.md)

## Lab index

| Lab | IOS configurations | Topology | Activity score |
|---|---|---|---|
| 01 | [Inter-VLAN routing and access control](configs/01/README.md) | [View network](topologies/01.webp) | [100%](evidence/01-progress.png) |
| 02 | [OSPF and EIGRP redistribution](configs/02/README.md) | [View network](topologies/02.webp) | [100%](evidence/02-progress.png) |
| 03 | [Wireless access and NAT](configs/03/README.md) | [View network](topologies/03.webp) | [99%](evidence/03-progress.png) |
| 04 | [EtherChannel and routed redundancy](configs/04/README.md) | [View network](topologies/04.webp) | [98%](evidence/04-progress.png) |

## Inside Lab 04

[![Lab 04 with access switches, two routing domains and a server network](topologies/04.webp)](topologies/04.webp)

**What happens when one link in a bundle fails?** SW1 and SW2 use LACP, while SW3 and SW4 use PAgP. The first check is whether the remaining ports still forward traffic. If the bundle stays up, the next check is whether the server network still has a route back to the client VLAN.

[Compare the switch configurations](configs/04/README.md) · [Review the failure test](verification.md)

## Working with the labs

Choose a lab, expand a device name and copy its IOS commands. Each device also has a standalone `.cfg` file. The [implementation notes](design.md) describe the reference build, lab addressing and offline checks.

Original activities by AgunaCourse · Cisco CCNA 200-301 Superlab
