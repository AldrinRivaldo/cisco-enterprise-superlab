# Packet Tracer test plan

Run on an isolated copy. Record actual results separately. These are expected outcomes.

## [01 · VLAN gateways and server isolation](configs/01/README.md)

| Check | Expected outcome |
|---|---|
| VLAN 20 → 192.168.90.3 | HTTP loads and DNS resolves through .2 |
| VLAN 10 and 60 → .2 and .3 | Both hosts blocked. ACL 101 counters rise |
| VLAN 10 → VLAN 80 PC | Routed ping succeeds |

## [02 · OSPF and EIGRP redistribution](configs/02/README.md)

| Check | Expected outcome |
|---|---|
| Core-RTR2 / Core-SW2 | D EX for 192.168.100.0/24 and O E2 for 192.168.10.0/24 respectively |
| Client → 192.168.100.3 | HTTPS works, HTTP fails, DNS still resolves |

## [03 · Wireless access and NAT](configs/03/README.md)

| Check | Expected outcome |
|---|---|
| VLAN 2 → DNS, web and mail | DNS resolves, direct connections to .3 and .4 fail |
| PC1 ↔ PC2 | Mail delivered in both directions |
| Client → simulated Google | Dynamic mapping appears in show ip nat translations |
| Public client → 103.1.1.3 | Internal web page loads |
| SW4 and Core-RTR4 | SW4 is root for VLANs 8–13. Core-RTR4 learns an OSPF default |

## [04 · EtherChannel and gateway resilience](configs/04/README.md)

| Check | Expected outcome |
|---|---|
| SW1 and SW3 | Three bundled members per group. Remove one member in a copy and retest traffic |
| SW5 and SW6 | VTP clients learn VLANs 2–4 and root IDs match the plan |
| Core-RTR4 and Core-RTR2 | Check O E1 server subnet and D EX client routes respectively |
| PC18 → servers | Echo fails, DNS and web work, mail reaches PC19 |
| Disconnect active server-facing port in a copy | Core-RTR3 becomes active. Reconnect and check preemption and HTTP |
| SW7 and all core devices | One sticky MAC per server port and authenticated time sync on supported models |
