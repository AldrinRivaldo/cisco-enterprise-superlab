# 04 · EtherChannel and gateway resilience

[All labs](../../README.md) · [Topology](../../topologies/04.webp) · [Device files](#device-files) · [Tests](#tests) · [Original progress](../../evidence/04-progress.png)

Two routing boundaries connect the campus to a shared server segment. HSRP protects the default gateway while EtherChannel protects access uplinks.

![Packet Tracer topology for lab 04](../../topologies/04.webp)

## Deployment

1. Bundle Fa0/6–8 between SW1 and SW2 using LACP group 1 (active/passive). Bundle the same ports between SW3 and SW4 using PAgP group 2 (desirable/auto). Core-RTR4 serves VLANs 7–9 and Core-RTR5 serves 5–6.
2. Start with fresh VTP databases. Configure Core-SW1 first as server in `AgunaCourse` with lab password `123`. Connect its Fa0/1 and Fa0/4 to SW5 and SW6 Fa0/1 respectively. Link SW5 Fa0/5 to SW6 Fa0/7. Verify client VLAN learning before applying access port and root settings. The roots for VLANs 2, 3 and 4 are Core-SW1, SW5 and SW6 respectively.
3. Core-RTR1 and Core-SW1 redistribute EIGRP AS 1 into OSPF 10 as E1 and seed EIGRP with an explicit metric in the reverse direction. Check external routes on both sides after a link change. Dual redistribution can feed routes back. Production use requires a separate filtering design.
4. Connect Core-RTR2 and Core-RTR3 to SW7 Fa0/1–2. Fa0/3–5 learn one sticky server MAC each and shut down on violation. Both gateways filter client echo requests to the three servers with `block_ping`. Other IP traffic passes.
5. Use HSRP group 1. Core-RTR2 has priority 110, Core-RTR3 has 100 and both preempt. Change the initial .1 server gateway to .254 after HSRP forms. The worksheet lists .2 for one DHCP section but assigns .2 to Core-RTR3. All clients use the actual DNS host .3. The repeated VLAN 2 entry uses a single SVI.
6. Enable NTP authentication on the DNS server with key ID 1 and training value `123`. Check synchronization on all five routers and Core-SW1. Set up PC18 and PC19 in VLAN 9 for mail.

## Server settings

Use static /24 addresses with gateway **192.168.1.254**. Set the DNS resolver to **192.168.1.3**.

| Service | Address | Packet Tracer settings |
|---|---|---|
| DNS | 192.168.1.3 | A `agunacourse.com` → 192.168.1.4 and CNAME `www.agunacourse.com` → `agunacourse.com` |
| Web | 192.168.1.4 | Set index.html to `Welcome to AgunaCourse.com` |
| Email | 192.168.1.5 | A `mail.agunacourse.com` → 192.168.1.5. Enable SMTP and POP3 for `agunacourse.com` |

Use `user1` and `user2` respectively on PC18 and PC19. Use the activity password `123` for both. Enter each full email address, the short username and `mail.agunacourse.com` for both servers.

## Tests

| Check | Expected outcome |
|---|---|
| SW1 and SW3 | Three bundled members per group. Remove one member in a copy and retest traffic |
| SW5 and SW6 | VTP clients learn VLANs 2–4 and root IDs match the plan |
| Core-RTR4 and Core-RTR2 | Check O E1 server subnet and D EX client routes respectively |
| PC18 → servers | Echo fails, DNS and web work, mail reaches PC19 |
| Disconnect active server-facing port in a copy | Core-RTR3 becomes active. Reconnect and check preemption and HTTP |
| SW7 and all core devices | One sticky MAC per server port and authenticated time sync on supported models |

Run on the relevant devices.

```text
show ip route
show ip ospf neighbor
show access-lists
show interfaces trunk
show ip dhcp binding
show ip eigrp neighbors
show standby brief
show etherchannel summary
show vtp status
show spanning-tree vlan 3
show port-security interface fa0/3
show ntp associations
```

## Transit links

Each row shows one point-to-point connection.

| Device | Port | Device | Port | Network | Protocol |
|---|---|---|---|---|---|
| Core-RTR1 | Fa1/0 | Core-RTR4 | Fa0/0 | 10.10.10.0/30 | OSPF |
| Core-RTR4 | Fa0/1 | Core-RTR5 | Fa0/0 | 10.10.10.4/30 | OSPF |
| Core-RTR5 | Fa0/1 | Core-SW1 | Fa0/5 | 10.10.10.8/30 | OSPF |
| Core-RTR1 | Fa0/0 | Core-SW1 | Fa0/3 | 10.10.10.12/30 | OSPF |
| Core-RTR1 | Fa0/1 | Core-RTR2 | Fa0/0 | 10.10.10.16/30 | EIGRP |
| Core-RTR2 | Fa0/1 | Core-RTR3 | Fa1/0 | 10.10.10.20/30 | EIGRP |
| Core-RTR3 | Fa0/1 | Core-SW1 | Fa0/2 | 10.10.10.24/30 | EIGRP |

## Device files

Use a clean activity copy. Expand a device for CLI commands or open the linked file. See [deployment notes](../../design.md) first.

<details>
<summary><strong>Core-RTR1</strong></summary>

[Open Core-RTR1.cfg](Core-RTR1.cfg)

```text
enable
configure terminal
hostname Core-RTR1
! Training value for isolated Packet Tracer activities only
enable secret cisco
!
interface FastEthernet1/0
 ip address 10.10.10.1 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/0
 ip address 10.10.10.13 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/1
 ip address 10.10.10.17 255.255.255.252
 no shutdown
 exit
!
router ospf 10
 network 10.10.10.0 0.0.0.3 area 0
 network 10.10.10.12 0.0.0.3 area 0
 redistribute eigrp 1 metric-type 1 subnets
 exit
!
router eigrp 1
 no auto-summary
 network 10.10.10.16 0.0.0.3
 redistribute ospf 10 metric 10000 100 255 1 1500
 exit
ntp authentication-key 1 md5 123
ntp authenticate
ntp trusted-key 1
ntp server 192.168.1.3 key 1
end
```

</details>

<details>
<summary><strong>Core-RTR2</strong></summary>

[Open Core-RTR2.cfg](Core-RTR2.cfg)

```text
enable
configure terminal
hostname Core-RTR2
! Training value for isolated Packet Tracer activities only
enable secret cisco
ip access-list extended block_ping
 deny icmp 192.168.2.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.2.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.2.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.3.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.3.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.3.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.4.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.4.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.4.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.5.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.5.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.5.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.6.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.6.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.6.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.7.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.7.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.7.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.8.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.8.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.8.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.9.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.9.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.9.0 0.0.0.255 host 192.168.1.5 echo
 permit ip any any
 exit
!
interface FastEthernet0/0
 ip address 10.10.10.18 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/1
 ip address 10.10.10.21 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet1/0
 ip address 192.168.1.1 255.255.255.0
 standby 1 ip 192.168.1.254
 standby 1 priority 110
 standby 1 preempt
 ip access-group block_ping out
 no shutdown
 exit
!
router eigrp 1
 no auto-summary
 network 10.10.10.16 0.0.0.3
 network 10.10.10.20 0.0.0.3
 network 192.168.1.0 0.0.0.255
 passive-interface FastEthernet1/0
 exit
ntp authentication-key 1 md5 123
ntp authenticate
ntp trusted-key 1
ntp server 192.168.1.3 key 1
end
```

</details>

<details>
<summary><strong>Core-RTR3</strong></summary>

[Open Core-RTR3.cfg](Core-RTR3.cfg)

```text
enable
configure terminal
hostname Core-RTR3
! Training value for isolated Packet Tracer activities only
enable secret cisco
ip access-list extended block_ping
 deny icmp 192.168.2.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.2.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.2.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.3.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.3.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.3.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.4.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.4.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.4.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.5.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.5.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.5.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.6.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.6.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.6.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.7.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.7.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.7.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.8.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.8.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.8.0 0.0.0.255 host 192.168.1.5 echo
 deny icmp 192.168.9.0 0.0.0.255 host 192.168.1.3 echo
 deny icmp 192.168.9.0 0.0.0.255 host 192.168.1.4 echo
 deny icmp 192.168.9.0 0.0.0.255 host 192.168.1.5 echo
 permit ip any any
 exit
!
interface FastEthernet1/0
 ip address 10.10.10.22 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/1
 ip address 10.10.10.25 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/0
 ip address 192.168.1.2 255.255.255.0
 standby 1 ip 192.168.1.254
 standby 1 priority 100
 standby 1 preempt
 ip access-group block_ping out
 no shutdown
 exit
!
router eigrp 1
 no auto-summary
 network 10.10.10.20 0.0.0.3
 network 10.10.10.24 0.0.0.3
 network 192.168.1.0 0.0.0.255
 passive-interface FastEthernet0/0
 exit
ntp authentication-key 1 md5 123
ntp authenticate
ntp trusted-key 1
ntp server 192.168.1.3 key 1
end
```

</details>

<details>
<summary><strong>Core-RTR4</strong></summary>

[Open Core-RTR4.cfg](Core-RTR4.cfg)

```text
enable
configure terminal
hostname Core-RTR4
! Training value for isolated Packet Tracer activities only
enable secret cisco
!
interface FastEthernet0/0
 ip address 10.10.10.2 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/1
 ip address 10.10.10.5 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet1/0
 no shutdown
 exit
!
interface FastEthernet1/0.7
 encapsulation dot1Q 7
 ip address 192.168.7.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.7.1 192.168.7.10
ip dhcp pool VLAN7
 network 192.168.7.0 255.255.255.0
 default-router 192.168.7.1
 dns-server 192.168.1.3
 exit
!
interface FastEthernet1/0.8
 encapsulation dot1Q 8
 ip address 192.168.8.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.8.1 192.168.8.10
ip dhcp pool VLAN8
 network 192.168.8.0 255.255.255.0
 default-router 192.168.8.1
 dns-server 192.168.1.3
 exit
!
interface FastEthernet1/0.9
 encapsulation dot1Q 9
 ip address 192.168.9.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.9.1 192.168.9.10
ip dhcp pool VLAN9
 network 192.168.9.0 255.255.255.0
 default-router 192.168.9.1
 dns-server 192.168.1.3
 exit
!
router ospf 10
 network 10.10.10.0 0.0.0.3 area 0
 network 10.10.10.4 0.0.0.3 area 0
 network 192.168.7.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.7
 network 192.168.8.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.8
 network 192.168.9.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.9
 exit
ntp authentication-key 1 md5 123
ntp authenticate
ntp trusted-key 1
ntp server 192.168.1.3 key 1
end
```

</details>

<details>
<summary><strong>Core-RTR5</strong></summary>

[Open Core-RTR5.cfg](Core-RTR5.cfg)

```text
enable
configure terminal
hostname Core-RTR5
! Training value for isolated Packet Tracer activities only
enable secret cisco
!
interface FastEthernet0/0
 ip address 10.10.10.6 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/1
 ip address 10.10.10.9 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet1/0
 no shutdown
 exit
!
interface FastEthernet1/0.5
 encapsulation dot1Q 5
 ip address 192.168.5.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.5.1 192.168.5.10
ip dhcp pool VLAN5
 network 192.168.5.0 255.255.255.0
 default-router 192.168.5.1
 dns-server 192.168.1.3
 exit
!
interface FastEthernet1/0.6
 encapsulation dot1Q 6
 ip address 192.168.6.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.6.1 192.168.6.10
ip dhcp pool VLAN6
 network 192.168.6.0 255.255.255.0
 default-router 192.168.6.1
 dns-server 192.168.1.3
 exit
!
router ospf 10
 network 10.10.10.4 0.0.0.3 area 0
 network 10.10.10.8 0.0.0.3 area 0
 network 192.168.5.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.5
 network 192.168.6.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.6
 exit
ntp authentication-key 1 md5 123
ntp authenticate
ntp trusted-key 1
ntp server 192.168.1.3 key 1
end
```

</details>

<details>
<summary><strong>Core-SW1</strong></summary>

[Open Core-SW1.cfg](Core-SW1.cfg)

```text
enable
configure terminal
hostname Core-SW1
! Training value for isolated Packet Tracer activities only
enable secret cisco
vtp domain AgunaCourse
vtp password 123
vtp mode server
ip routing
spanning-tree mode rapid-pvst
!
interface FastEthernet0/5
 no switchport
 ip address 10.10.10.10 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/3
 no switchport
 ip address 10.10.10.14 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/2
 no switchport
 ip address 10.10.10.26 255.255.255.252
 no shutdown
 exit
vlan 2
 name VLAN2
 exit
vlan 3
 name VLAN3
 exit
vlan 4
 name VLAN4
 exit
!
interface Vlan2
 ip address 192.168.2.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.2.1 192.168.2.10
ip dhcp pool VLAN2
 network 192.168.2.0 255.255.255.0
 default-router 192.168.2.1
 dns-server 192.168.1.3
 exit
!
interface Vlan3
 ip address 192.168.3.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.3.1 192.168.3.10
ip dhcp pool VLAN3
 network 192.168.3.0 255.255.255.0
 default-router 192.168.3.1
 dns-server 192.168.1.3
 exit
!
interface Vlan4
 ip address 192.168.4.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.4.1 192.168.4.10
ip dhcp pool VLAN4
 network 192.168.4.0 255.255.255.0
 default-router 192.168.4.1
 dns-server 192.168.1.3
 exit
!
interface FastEthernet0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 2,3,4
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 2,3,4
 no shutdown
 exit
!
router ospf 10
 network 10.10.10.8 0.0.0.3 area 0
 network 10.10.10.12 0.0.0.3 area 0
 network 192.168.2.0 0.0.0.255 area 0
 passive-interface Vlan2
 network 192.168.3.0 0.0.0.255 area 0
 passive-interface Vlan3
 network 192.168.4.0 0.0.0.255 area 0
 passive-interface Vlan4
 redistribute eigrp 1 metric-type 1 subnets
 exit
!
router eigrp 1
 no auto-summary
 network 10.10.10.24 0.0.0.3
 redistribute ospf 10 metric 10000 100 255 1 1500
 exit
spanning-tree vlan 2 priority 24576
ntp authentication-key 1 md5 123
ntp authenticate
ntp trusted-key 1
ntp server 192.168.1.3 key 1
end
```

</details>

<details>
<summary><strong>SW1</strong></summary>

[Open SW1.cfg](SW1.cfg)

```text
enable
configure terminal
hostname SW1
! Training value for isolated Packet Tracer activities only
enable secret cisco
spanning-tree mode rapid-pvst
vlan 7
 name VLAN7
 exit
vlan 8
 name VLAN8
 exit
vlan 9
 name VLAN9
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 7,8,9
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 8
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 9
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 9
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 8
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode trunk
 switchport trunk allowed vlan 7,8,9
 channel-group 1 mode active
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode trunk
 switchport trunk allowed vlan 7,8,9
 channel-group 1 mode active
 no shutdown
 exit
!
interface FastEthernet0/8
 switchport mode trunk
 switchport trunk allowed vlan 7,8,9
 channel-group 1 mode active
 no shutdown
 exit
!
interface Port-channel1
 switchport mode trunk
 switchport trunk allowed vlan 7,8,9
 no shutdown
 exit
end
```

</details>

<details>
<summary><strong>SW2</strong></summary>

[Open SW2.cfg](SW2.cfg)

```text
enable
configure terminal
hostname SW2
! Training value for isolated Packet Tracer activities only
enable secret cisco
spanning-tree mode rapid-pvst
vlan 7
 name VLAN7
 exit
vlan 8
 name VLAN8
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 8
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 8
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 7
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 7
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode trunk
 switchport trunk allowed vlan 7,8,9
 channel-group 1 mode passive
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode trunk
 switchport trunk allowed vlan 7,8,9
 channel-group 1 mode passive
 no shutdown
 exit
!
interface FastEthernet0/8
 switchport mode trunk
 switchport trunk allowed vlan 7,8,9
 channel-group 1 mode passive
 no shutdown
 exit
vlan 9
 name VLAN9
 exit
!
interface Port-channel1
 switchport mode trunk
 switchport trunk allowed vlan 7,8,9
 no shutdown
 exit
end
```

</details>

<details>
<summary><strong>SW3</strong></summary>

[Open SW3.cfg](SW3.cfg)

```text
enable
configure terminal
hostname SW3
! Training value for isolated Packet Tracer activities only
enable secret cisco
spanning-tree mode rapid-pvst
vlan 5
 name VLAN5
 exit
vlan 6
 name VLAN6
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 5,6
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 6
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 6
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode trunk
 switchport trunk allowed vlan 5,6
 channel-group 2 mode desirable
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode trunk
 switchport trunk allowed vlan 5,6
 channel-group 2 mode desirable
 no shutdown
 exit
!
interface FastEthernet0/8
 switchport mode trunk
 switchport trunk allowed vlan 5,6
 channel-group 2 mode desirable
 no shutdown
 exit
!
interface Port-channel2
 switchport mode trunk
 switchport trunk allowed vlan 5,6
 no shutdown
 exit
end
```

</details>

<details>
<summary><strong>SW4</strong></summary>

[Open SW4.cfg](SW4.cfg)

```text
enable
configure terminal
hostname SW4
! Training value for isolated Packet Tracer activities only
enable secret cisco
spanning-tree mode rapid-pvst
vlan 5
 name VLAN5
 exit
vlan 6
 name VLAN6
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 6
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 6
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode trunk
 switchport trunk allowed vlan 5,6
 channel-group 2 mode auto
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode trunk
 switchport trunk allowed vlan 5,6
 channel-group 2 mode auto
 no shutdown
 exit
!
interface FastEthernet0/8
 switchport mode trunk
 switchport trunk allowed vlan 5,6
 channel-group 2 mode auto
 no shutdown
 exit
!
interface Port-channel2
 switchport mode trunk
 switchport trunk allowed vlan 5,6
 no shutdown
 exit
end
```

</details>

<details>
<summary><strong>SW5</strong></summary>

[Open SW5.cfg](SW5.cfg)

```text
enable
configure terminal
hostname SW5
! Training value for isolated Packet Tracer activities only
enable secret cisco
vtp domain AgunaCourse
vtp password 123
vtp mode client
spanning-tree mode rapid-pvst
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 2,3,4
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode trunk
 switchport trunk allowed vlan 2,3,4
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 2
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 3
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 3
 spanning-tree portfast
 no shutdown
 exit
spanning-tree vlan 3 priority 24576
end
```

</details>

<details>
<summary><strong>SW6</strong></summary>

[Open SW6.cfg](SW6.cfg)

```text
enable
configure terminal
hostname SW6
! Training value for isolated Packet Tracer activities only
enable secret cisco
vtp domain AgunaCourse
vtp password 123
vtp mode client
spanning-tree mode rapid-pvst
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 2,3,4
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode trunk
 switchport trunk allowed vlan 2,3,4
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 2
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 4
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 4
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 2
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 3
 spanning-tree portfast
 no shutdown
 exit
spanning-tree vlan 4 priority 24576
end
```

</details>

<details>
<summary><strong>SW7</strong></summary>

[Open SW7.cfg](SW7.cfg)

```text
enable
configure terminal
hostname SW7
! Training value for isolated Packet Tracer activities only
enable secret cisco
spanning-tree mode rapid-pvst
!
interface FastEthernet0/1
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport port-security
 switchport port-security maximum 1
 switchport port-security mac-address sticky
 switchport port-security violation shutdown
 switchport access vlan 1
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport port-security
 switchport port-security maximum 1
 switchport port-security mac-address sticky
 switchport port-security violation shutdown
 switchport access vlan 1
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport port-security
 switchport port-security maximum 1
 switchport port-security mac-address sticky
 switchport port-security violation shutdown
 switchport access vlan 1
 spanning-tree portfast
 no shutdown
 exit
end
```

</details>
