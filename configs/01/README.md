# Lab 01 · Reconstructed IOS

[Full topology](../../topologies/01.webp) · [Assumptions shared across labs](../../README.md#reconstruction-notes)

[Core-RTR1](Core-RTR1.cfg) · [Core-RTR2](Core-RTR2.cfg) · [Core-RTR3](Core-RTR3.cfg) · [Core-SW1](Core-SW1.cfg) · [Core-SW2](Core-SW2.cfg) · [SW1](SW1.cfg) · [SW2](SW2.cfg) · [SW3](SW3.cfg) · [SW4](SW4.cfg)

## Transit links

Numeric ports are FastEthernet. The left endpoint uses the first usable address and the right endpoint the second.

| Device | Port | Device | Port | Network | Protocol |
|---|---|---|---|---|---|
| Core-RTR1 | 0 | Core-RTR2 | 1/0 | 10.10.10.0/30 | OSPF |
| Core-RTR1 | 1 | Core-RTR3 | 0 | 10.10.10.4/30 | OSPF |
| Core-RTR2 | 1 | Core-SW2 | 1 | 10.10.10.8/30 | OSPF |
| Core-RTR2 | 0 | Core-SW1 | 1 | 10.10.10.12/30 | OSPF |

## Services and checks

Set SVR-1 to 192.168.90.2 for DNS and SVR-2 to 192.168.90.3 for HTTP. Use gateway 192.168.90.1. Add a DNS A record for web.lab.test pointing to SVR-2.

The reference ACL blocks all IP traffic from VLANs 10 and 60 to SVR-2. Test DNS from both VLANs, then compare HTTP with VLAN 20 as a permitted control. This policy follows the public walkthrough. The previous activity score does not validate these commands.
