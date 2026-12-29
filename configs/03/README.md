# Lab 03 · Reconstructed IOS

[Full topology](../../topologies/03.webp) · [Assumptions shared across labs](../../README.md#reconstruction-notes)

[Core-RTR1](Core-RTR1.cfg) · [Core-RTR2](Core-RTR2.cfg) · [Core-RTR3](Core-RTR3.cfg) · [Core-RTR4](Core-RTR4.cfg) · [ISP](ISP.cfg) · [SW1](SW1.cfg) · [SW2](SW2.cfg) · [SW3](SW3.cfg) · [SW4](SW4.cfg) · [SW5](SW5.cfg) · [SW6](SW6.cfg)

## Transit links

Numeric ports are FastEthernet. The left endpoint uses the first usable address and the right endpoint the second.

| Device | Port | Device | Port | Network | Protocol |
|---|---|---|---|---|---|
| Core-RTR1 | Serial1/0 | Core-RTR2 | Serial1/0 | 10.10.10.0/30 | OSPF |
| Core-RTR2 | Serial1/1 | Core-RTR4 | Serial1/0 | 10.10.10.4/30 | OSPF |
| Core-RTR1 | Serial1/1 | Core-RTR3 | Serial1/0 | 10.10.10.8/30 | OSPF |
| Core-RTR4 | Serial1/1 | Core-RTR3 | Serial1/1 | 10.10.10.12/30 | OSPF |

## Edge and endpoint settings

- SW1 uses native VLAN 1. Set DNS, HTTP and mail to 192.168.1.2, .3 and .4 with gateway .1. Point web.lab.test and mail.lab.test to the corresponding addresses.
- Connect the AP to SW2 Fa0/2 on VLAN 2. Set a private WPA2 key locally and join the three phones via DHCP.
- The sample ISP client is 203.0.113.2/24 with gateway 203.0.113.1. Replace this example subnet if the ISP device is locked. The lab-only 103.1.1.0/24 segment follows the screenshot. Keep it isolated.
- For this example, PAT uses 103.1.1.2 and static NAT maps the web server to 103.1.1.3. Check from the public client using HTTP. The sample ACL blocks wireless echo requests to web and mail while allowing HTTP. The public NAT mapping, access rule and client addresses are design choices.
- Check the serial DCE ends before use. The proposed serial ring is R1 S1/0 to R2 S1/0, R2 S1/1 to R4 S1/0, R4 S1/1 to R3 S1/1 and R1 S1/1 to R3 S1/0. SW4 is the chosen spanning-tree root.
