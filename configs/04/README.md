# 04 · EtherChannel and routed redundancy

[All labs](../../README.md) · [Full topology](../../topologies/04.webp) · [Transit links](#transit-links) · [Test plan](../../verification.md)

Two access pairs negotiate bundles using different protocols. The routed core connects those VLANs to the server network through OSPF and EIGRP. A link failure inside a bundle and a routing failure require separate tests.

![Lab 04 topology](../../topologies/04.webp)

## Device configurations

Expand a device to copy its command block from user EXEC mode.

<details>
<summary><strong>Core-RTR1</strong></summary>

[Open Core-RTR1.cfg](Core-RTR1.cfg)

```text
enable
configure terminal
hostname Core-RTR1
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
router ospf 1
 network 10.10.10.0 0.0.0.3 area 0
 network 10.10.10.12 0.0.0.3 area 0
 redistribute eigrp 100 subnets
 exit
!
router eigrp 100
 no auto-summary
 network 10.10.10.16 0.0.0.3
 redistribute ospf 1 metric 10000 100 255 1 1500
 exit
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
 no shutdown
 exit
ntp server 192.168.1.3
!
router eigrp 100
 no auto-summary
 network 10.10.10.16 0.0.0.3
 network 10.10.10.20 0.0.0.3
 network 192.168.1.0 0.0.0.255
 passive-interface FastEthernet1/0
 exit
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
 no shutdown
 exit
ntp server 192.168.1.3
!
router eigrp 100
 no auto-summary
 network 10.10.10.20 0.0.0.3
 network 10.10.10.24 0.0.0.3
 network 192.168.1.0 0.0.0.255
 passive-interface FastEthernet0/0
 exit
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
router ospf 1
 network 10.10.10.0 0.0.0.3 area 0
 network 10.10.10.4 0.0.0.3 area 0
 network 192.168.7.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.7
 network 192.168.8.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.8
 network 192.168.9.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.9
 exit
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
router ospf 1
 network 10.10.10.4 0.0.0.3 area 0
 network 10.10.10.8 0.0.0.3 area 0
 network 192.168.5.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.5
 network 192.168.6.0 0.0.0.255 area 0
 passive-interface FastEthernet1/0.6
 exit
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
vtp domain LAB4
vtp mode transparent
spanning-tree vlan 2-4 priority 24576
!
router ospf 1
 network 10.10.10.8 0.0.0.3 area 0
 network 10.10.10.12 0.0.0.3 area 0
 network 192.168.2.0 0.0.0.255 area 0
 passive-interface Vlan2
 network 192.168.3.0 0.0.0.255 area 0
 passive-interface Vlan3
 network 192.168.4.0 0.0.0.255 area 0
 passive-interface Vlan4
 exit
!
router eigrp 100
 no auto-summary
 network 10.10.10.24 0.0.0.3
 exit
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
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 9
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 9
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 8
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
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
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 8
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 7
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 7
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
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
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 6
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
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
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 6
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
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
spanning-tree mode rapid-pvst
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
vtp domain LAB4
vtp mode transparent
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 2
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 3
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 3
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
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
spanning-tree mode rapid-pvst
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
vtp domain LAB4
vtp mode transparent
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 2
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 4
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 4
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 2
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 3
 spanning-tree portfast
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 switchport port-security mac-address sticky
 no shutdown
 exit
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
spanning-tree mode rapid-pvst
vlan 1
 name VLAN1
 exit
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
 switchport access vlan 1
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast
 no shutdown
 exit
end
```

</details>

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

## Redundancy and services

- SW1 and SW2 use LACP group 1 on Fa0/6–8. SW3 and SW4 use PAgP group 2 on Fa0/6–8. Check bundled members before disconnecting one in a disposable copy.
- SW5 Fa0/5 connects to SW6 Fa0/7. Their Fa0/1 uplinks terminate on Core-SW1 Fa0/1 and Fa0/4 respectively. The reference uses local VLAN creation with transparent VTP, rapid PVST and one sticky MAC on user access ports.
- Core-RTR1 is the sole redistribution point. Core-SW1 participates in both protocols and does not re-inject learned routes. Losing Core-RTR1 can interrupt cross-domain reachability.
- SW7 serves VLAN 1. Use 192.168.1.3 for DNS and NTP, .4 for HTTP, .5 for mail and .1 as gateway. Core-RTR3 uses 192.168.1.2.
