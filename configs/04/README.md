# Lab 04 · Reconstructed IOS

[Full topology](../../topologies/04.webp) · [Assumptions shared across labs](../../README.md#reconstruction-notes)

[Core-RTR1](Core-RTR1.cfg) · [Core-RTR2](Core-RTR2.cfg) · [Core-RTR3](Core-RTR3.cfg) · [Core-RTR4](Core-RTR4.cfg) · [Core-RTR5](Core-RTR5.cfg) · [Core-SW1](Core-SW1.cfg) · [SW1](SW1.cfg) · [SW2](SW2.cfg) · [SW3](SW3.cfg) · [SW4](SW4.cfg) · [SW5](SW5.cfg) · [SW6](SW6.cfg) · [SW7](SW7.cfg)

## Transit links

Numeric ports are FastEthernet. The left endpoint uses the first usable address and the right endpoint the second.

| Device | Port | Device | Port | Network | Protocol |
|---|---|---|---|---|---|
| Core-RTR1 | 1/0 | Core-RTR4 | 0 | 10.10.10.0/30 | OSPF |
| Core-RTR4 | 1 | Core-RTR5 | 0 | 10.10.10.4/30 | OSPF |
| Core-RTR5 | 1 | Core-SW1 | 5 | 10.10.10.8/30 | OSPF |
| Core-RTR1 | 0 | Core-SW1 | 3 | 10.10.10.12/30 | OSPF |
| Core-RTR1 | 1 | Core-RTR2 | 0 | 10.10.10.16/30 | EIGRP |
| Core-RTR2 | 1 | Core-RTR3 | 1/0 | 10.10.10.20/30 | EIGRP |
| Core-RTR3 | 1 | Core-SW1 | 2 | 10.10.10.24/30 | EIGRP |

## Redundancy and services

- SW1 and SW2 use LACP group 1 on Fa0/6–8. SW3 and SW4 use PAgP group 2 on Fa0/6–8. Check bundled members before disconnecting one in a disposable copy.
- SW5 Fa0/5 connects to SW6 Fa0/7. Their Fa0/1 uplinks terminate on Core-SW1 Fa0/1 and Fa0/4 respectively. The reference uses local VLAN creation with transparent VTP, rapid PVST and one sticky MAC on user access ports. These choices need comparison with the activity.
- Core-RTR1 is the sole redistribution point. Core-SW1 participates in both protocols and does not re-inject learned routes. In this candidate design losing Core-RTR1 can interrupt cross-domain reachability. No failover result is claimed.
- SW7 serves VLAN 1. Use 192.168.1.3 for DNS and NTP, .4 for HTTP, .5 for mail and .1 as gateway. Router .2 is a second address, with no assumed virtual IP. Exact application records and filtering policy remain unknown.
