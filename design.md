# Implementation notes

[Overview](README.md) · [Test plan](verification.md)

The topology screenshots and activity indicators come from my original Packet Tracer sessions. The IOS files are a later reconstruction based on the diagrams, activity instructions and public guides. I checked their internal consistency offline. They have not been replayed in Packet Tracer.

## Lab conventions

| Setting | Value in this implementation |
|---|---|
| Routing | OSPF process 1, area 0 · EIGRP AS 100 |
| User networks | 192.168.x.0/24 where x is the VLAN ID |
| DHCP | Gateway .1, addresses .1 through .10 excluded |
| Transit links | /30 per link, lower usable address on the left side of each table |
| Access and NAT | Per-lab policies and mappings are documented alongside the device files |

Use an isolated lab copy. Match port assignments to the installed modules and apply clock rates on serial DCE ends only. Configure server applications and wireless credentials locally in Packet Tracer.

## Offline checks

Run from the repository root.

```bash
python3 verify.py
```

The script checks addressing, transit endpoints, routing statements, local DHCP gateways, EtherChannel modes and internal links.

## Sources


AgunaCourse supplied the original activities. Public supplemental sources include a [Lab 01 walkthrough](https://gantengjanuar.github.io/posts/2025/02/cisco-superlab-1/), [Lab 02 notes](https://www.scribd.com/document/987257422/Superlab-Ccna-Cisco-200-301-Session-2) and [Lab 03 guide](https://www.scribd.com/document/978733199/SUPERLAB). Lab 04 draws on the captured diagram and visible activity instructions.
