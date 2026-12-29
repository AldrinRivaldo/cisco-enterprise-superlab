# Cisco Enterprise Superlab

**Aldrin Rivaldo Kumakauw** · Telecommunication Engineering, Telkom University

I worked through four Cisco Packet Tracer activities from AgunaCourse. The screenshots show my original sessions. The IOS examples were reconstructed later with AI assistance from the diagrams, visible task instructions and public walkthroughs. The completion scores belong to the original sessions only.

| Lab | Topology | IOS reference | Original completion |
| --- | --- | --- | --- |
| 01 | [Inter-VLAN routing](topologies/01.webp) | [9 devices](configs/01/README.md) | [100%](evidence/01-progress.png) |
| 02 | [OSPF and EIGRP redistribution](topologies/02.webp) | [13 devices](configs/02/README.md) | [100%](evidence/02-progress.png) |
| 03 | [Wireless access and NAT](topologies/03.webp) | [11 devices including ISP](configs/03/README.md) | [99%](evidence/03-progress.png) |
| 04 | [EtherChannel and routed core](topologies/04.webp) | [13 devices](configs/04/README.md) | [98%](evidence/04-progress.png) |

## Lab 04 · From the access switches to the server network

![Packet Tracer view showing two groups of parallel links, OSPF, EIGRP and the server network](topologies/04.webp)

The two switch pairs let me compare LACP and PAgP. Beyond the access layer, a packet crossing the routing boundary needs a return path to the originating VLAN. The [verification plan](verification.md) separates link aggregation, route learning and application access.

## Reconstruction notes

- These files target a clean, isolated lab copy. They have not been run in Packet Tracer. Preserve the original activities. Each lab directory lists its transit links, endpoint settings and assumptions.
- The examples use OSPF process 1 in area 0, EIGRP AS 100, gateway .1 and DHCP reservations for .1 through .10. VLAN numbers select the third octet of the 192.168.x.0/24 networks. Actual process IDs, port order, ACLs and timers may differ. Some port labels overlap. Check the device model, installed modules, DCE ends and VLAN assignments before applying commands.
- On a serial cable use clock rate only at the DCE end. A switch model with fixed 802.1Q encapsulation may omit the trunk encapsulation command. Use the device CLI help if the simulated IOS differs.
- Device passwords, private wireless keys, activity files and course instructions are omitted. Configure client DHCP, server services and wireless settings in the Packet Tracer GUI.
- Run `python3 verify.py` for an offline check of addressing, link endpoints, selected configuration rules and local links. Runtime connectivity and assessment scores require Packet Tracer.

## References

AgunaCourse supplied the original activities. Public supplemental sources include a [Lab 01 walkthrough](https://gantengjanuar.github.io/posts/2025/02/cisco-superlab-1/), [Lab 02 notes](https://www.scribd.com/document/987257422/Superlab-Ccna-Cisco-200-301-Session-2) and [Lab 03 guide](https://www.scribd.com/document/978733199/SUPERLAB). Lab 04 draws on the captured diagram and visible activity instructions.
