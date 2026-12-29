# Lab 02 · Reconstructed IOS

[Full topology](../../topologies/02.webp) · [Assumptions shared across labs](../../README.md#reconstruction-notes)

[Core-RTR1](Core-RTR1.cfg) · [Core-RTR2](Core-RTR2.cfg) · [Core-RTR3](Core-RTR3.cfg) · [Core-RTR4](Core-RTR4.cfg) · [Core-RTR5](Core-RTR5.cfg) · [Core-SW1](Core-SW1.cfg) · [Core-SW2](Core-SW2.cfg) · [SW1](SW1.cfg) · [SW2](SW2.cfg) · [SW3](SW3.cfg) · [SW4](SW4.cfg) · [SW5](SW5.cfg) · [SW6](SW6.cfg)

## Transit links

Numeric ports are FastEthernet. The left endpoint uses the first usable address and the right endpoint the second.

| Device | Port | Device | Port | Network | Protocol |
|---|---|---|---|---|---|
| Core-RTR1 | Serial1/2 | Core-RTR2 | Serial1/0 | 10.10.10.0/30 | EIGRP |
| Core-RTR1 | Serial1/1 | Core-RTR3 | Serial1/0 | 10.10.10.4/30 | EIGRP |
| Core-RTR1 | Serial1/0 | Core-RTR4 | Serial1/0 | 10.10.10.8/30 | OSPF |
| Core-RTR1 | Serial1/3 | Core-RTR5 | Serial1/0 | 10.10.10.12/30 | OSPF |
| Core-RTR4 | 0 | Core-SW2 | 1 | 10.10.10.16/30 | OSPF |
| Core-RTR5 | 0 | Core-SW2 | 2 | 10.10.10.20/30 | OSPF |
| Core-RTR3 | 1 | Core-SW1 | 1 | 10.10.10.24/30 | EIGRP |

## Routing boundary

Core-RTR1 redistributes between EIGRP and OSPF. Check the return route on Core-SW2 for 192.168.10.0/24 and the route to 192.168.100.0/24 on Core-RTR2. SW3 Fa0/6 connects to SW4 Fa0/1 in this reconstruction. Check the labels on the two downstream Core-SW1 trunks.

Use 192.168.100.2 for DNS and .3 for HTTP with gateway .1. The exact ACL matrix was unavailable, so no filtering rule is claimed here.
