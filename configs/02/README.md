# 02 · OSPF and EIGRP redistribution

[All labs](../../README.md) · [Full topology](../../topologies/02.webp) · [Transit links](#transit-links) · [Test plan](../../verification.md)

Core-RTR1 connects two routing domains. A request for the web server in VLAN 100 crosses from EIGRP into OSPF. The reply depends on a route back to the client subnet.

![Lab 02 topology](../../topologies/02.webp)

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
interface Serial1/2
 ip address 10.10.10.1 255.255.255.252
 clock rate 64000
 no shutdown
 exit
!
interface Serial1/1
 ip address 10.10.10.5 255.255.255.252
 clock rate 64000
 no shutdown
 exit
!
interface Serial1/0
 ip address 10.10.10.9 255.255.255.252
 clock rate 64000
 no shutdown
 exit
!
interface Serial1/3
 ip address 10.10.10.13 255.255.255.252
 clock rate 64000
 no shutdown
 exit
!
router eigrp 100
 no auto-summary
 network 10.10.10.0 0.0.0.3
 network 10.10.10.4 0.0.0.3
 redistribute ospf 1 metric 10000 100 255 1 1500
 exit
!
router ospf 1
 network 10.10.10.8 0.0.0.3 area 0
 network 10.10.10.12 0.0.0.3 area 0
 redistribute eigrp 100 subnets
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
interface Serial1/0
 ip address 10.10.10.2 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/0
 no shutdown
 exit
!
interface FastEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.10.1 192.168.10.10
ip dhcp pool VLAN10
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.100.2
 exit
!
interface FastEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.20.1 192.168.20.10
ip dhcp pool VLAN20
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.1
 dns-server 192.168.100.2
 exit
!
interface FastEthernet0/1
 no shutdown
 exit
!
interface FastEthernet0/1.30
 encapsulation dot1Q 30
 ip address 192.168.30.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.30.1 192.168.30.10
ip dhcp pool VLAN30
 network 192.168.30.0 255.255.255.0
 default-router 192.168.30.1
 dns-server 192.168.100.2
 exit
!
interface FastEthernet0/1.40
 encapsulation dot1Q 40
 ip address 192.168.40.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.40.1 192.168.40.10
ip dhcp pool VLAN40
 network 192.168.40.0 255.255.255.0
 default-router 192.168.40.1
 dns-server 192.168.100.2
 exit
!
router eigrp 100
 no auto-summary
 network 10.10.10.0 0.0.0.3
 network 192.168.10.0 0.0.0.255
 passive-interface FastEthernet0/0.10
 network 192.168.20.0 0.0.0.255
 passive-interface FastEthernet0/0.20
 network 192.168.30.0 0.0.0.255
 passive-interface FastEthernet0/1.30
 network 192.168.40.0 0.0.0.255
 passive-interface FastEthernet0/1.40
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
interface Serial1/0
 ip address 10.10.10.6 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/1
 ip address 10.10.10.25 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/0
 no shutdown
 exit
!
interface FastEthernet0/0.50
 encapsulation dot1Q 50
 ip address 192.168.50.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.50.1 192.168.50.10
ip dhcp pool VLAN50
 network 192.168.50.0 255.255.255.0
 default-router 192.168.50.1
 dns-server 192.168.100.2
 exit
!
interface FastEthernet0/0.60
 encapsulation dot1Q 60
 ip address 192.168.60.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.60.1 192.168.60.10
ip dhcp pool VLAN60
 network 192.168.60.0 255.255.255.0
 default-router 192.168.60.1
 dns-server 192.168.100.2
 exit
!
router eigrp 100
 no auto-summary
 network 10.10.10.4 0.0.0.3
 network 10.10.10.24 0.0.0.3
 network 192.168.50.0 0.0.0.255
 passive-interface FastEthernet0/0.50
 network 192.168.60.0 0.0.0.255
 passive-interface FastEthernet0/0.60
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
interface Serial1/0
 ip address 10.10.10.10 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/0
 ip address 10.10.10.17 255.255.255.252
 no shutdown
 exit
!
router ospf 1
 network 10.10.10.8 0.0.0.3 area 0
 network 10.10.10.16 0.0.0.3 area 0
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
interface Serial1/0
 ip address 10.10.10.14 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/0
 ip address 10.10.10.21 255.255.255.252
 no shutdown
 exit
!
router ospf 1
 network 10.10.10.12 0.0.0.3 area 0
 network 10.10.10.20 0.0.0.3 area 0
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
!
interface FastEthernet0/1
 no switchport
 ip address 10.10.10.26 255.255.255.252
 no shutdown
 exit
vlan 70
 name VLAN70
 exit
vlan 80
 name VLAN80
 exit
vlan 90
 name VLAN90
 exit
!
interface Vlan70
 ip address 192.168.70.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.70.1 192.168.70.10
ip dhcp pool VLAN70
 network 192.168.70.0 255.255.255.0
 default-router 192.168.70.1
 dns-server 192.168.100.2
 exit
!
interface Vlan80
 ip address 192.168.80.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.80.1 192.168.80.10
ip dhcp pool VLAN80
 network 192.168.80.0 255.255.255.0
 default-router 192.168.80.1
 dns-server 192.168.100.2
 exit
!
interface Vlan90
 ip address 192.168.90.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.90.1 192.168.90.10
ip dhcp pool VLAN90
 network 192.168.90.0 255.255.255.0
 default-router 192.168.90.1
 dns-server 192.168.100.2
 exit
!
interface FastEthernet0/2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 70,80
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 70,90
 no shutdown
 exit
!
router eigrp 100
 no auto-summary
 network 10.10.10.24 0.0.0.3
 network 192.168.70.0 0.0.0.255
 passive-interface Vlan70
 network 192.168.80.0 0.0.0.255
 passive-interface Vlan80
 network 192.168.90.0 0.0.0.255
 passive-interface Vlan90
 exit
end
```

</details>

<details>
<summary><strong>Core-SW2</strong></summary>

[Open Core-SW2.cfg](Core-SW2.cfg)

```text
enable
configure terminal
hostname Core-SW2
ip routing
!
interface FastEthernet0/1
 no switchport
 ip address 10.10.10.18 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/2
 no switchport
 ip address 10.10.10.22 255.255.255.252
 no shutdown
 exit
vlan 100
 name VLAN100
 exit
!
interface Vlan100
 ip address 192.168.100.1 255.255.255.0
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 100
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 100
 spanning-tree portfast
 no shutdown
 exit
!
router ospf 1
 network 10.10.10.16 0.0.0.3 area 0
 network 10.10.10.20 0.0.0.3 area 0
 network 192.168.100.0 0.0.0.255 area 0
 passive-interface Vlan100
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
vlan 10
 name VLAN10
 exit
vlan 20
 name VLAN20
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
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
vlan 30
 name VLAN30
 exit
vlan 40
 name VLAN40
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 30,40
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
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
vlan 50
 name VLAN50
 exit
vlan 60
 name VLAN60
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 50,60
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 50
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 50
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 60
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 60
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode trunk
 switchport trunk allowed vlan 50,60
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
vlan 50
 name VLAN50
 exit
vlan 60
 name VLAN60
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 50,60
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 50
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 50
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 60
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 60
 spanning-tree portfast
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
vlan 70
 name VLAN70
 exit
vlan 80
 name VLAN80
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 70,80
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 70
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 70
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 80
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 80
 spanning-tree portfast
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
vlan 70
 name VLAN70
 exit
vlan 90
 name VLAN90
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 70,90
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 70
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 70
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 90
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 90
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
| Core-RTR1 | Serial1/2 | Core-RTR2 | Serial1/0 | 10.10.10.0/30 | EIGRP |
| Core-RTR1 | Serial1/1 | Core-RTR3 | Serial1/0 | 10.10.10.4/30 | EIGRP |
| Core-RTR1 | Serial1/0 | Core-RTR4 | Serial1/0 | 10.10.10.8/30 | OSPF |
| Core-RTR1 | Serial1/3 | Core-RTR5 | Serial1/0 | 10.10.10.12/30 | OSPF |
| Core-RTR4 | Fa0/0 | Core-SW2 | Fa0/1 | 10.10.10.16/30 | OSPF |
| Core-RTR5 | Fa0/0 | Core-SW2 | Fa0/2 | 10.10.10.20/30 | OSPF |
| Core-RTR3 | Fa0/1 | Core-SW1 | Fa0/1 | 10.10.10.24/30 | EIGRP |

## Routing boundary

Core-RTR1 redistributes between EIGRP and OSPF. Check the return route on Core-SW2 for 192.168.10.0/24 and the route to 192.168.100.0/24 on Core-RTR2. SW3 Fa0/6 connects to SW4 Fa0/1. Check the labels on the two downstream Core-SW1 trunks.

Use 192.168.100.2 for DNS and .3 for HTTP with gateway .1.
