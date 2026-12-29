# 01 · Inter-VLAN routing and access control

[All labs](../../README.md) · [Full topology](../../topologies/01.webp) · [Transit links](#transit-links) · [Test plan](../../verification.md)

Two multilayer switches route VLANs 10–70. Core-RTR3 connects the remaining users and servers through an 802.1Q trunk. The ACL on the server-facing subinterface lets us test access policy independently of DNS.

![Lab 01 topology](../../topologies/01.webp)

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
interface FastEthernet0/0
 ip address 10.10.10.1 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/1
 ip address 10.10.10.5 255.255.255.252
 no shutdown
 exit
!
router ospf 1
 network 10.10.10.0 0.0.0.3 area 0
 network 10.10.10.4 0.0.0.3 area 0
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
interface FastEthernet1/0
 ip address 10.10.10.2 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/1
 ip address 10.10.10.9 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/0
 ip address 10.10.10.13 255.255.255.252
 no shutdown
 exit
!
router ospf 1
 network 10.10.10.0 0.0.0.3 area 0
 network 10.10.10.8 0.0.0.3 area 0
 network 10.10.10.12 0.0.0.3 area 0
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
interface FastEthernet0/0
 ip address 10.10.10.6 255.255.255.252
 no shutdown
 exit
access-list 101 deny ip 192.168.10.0 0.0.0.255 host 192.168.90.3
access-list 101 deny ip 192.168.60.0 0.0.0.255 host 192.168.90.3
access-list 101 permit ip any any
!
interface FastEthernet0/1
 no shutdown
 exit
!
interface FastEthernet0/1.80
 encapsulation dot1Q 80
 ip address 192.168.80.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.80.1 192.168.80.10
ip dhcp pool VLAN80
 network 192.168.80.0 255.255.255.0
 default-router 192.168.80.1
 dns-server 192.168.90.2
 exit
!
interface FastEthernet0/1.90
 encapsulation dot1Q 90
 ip address 192.168.90.1 255.255.255.0
 ip access-group 101 out
 no shutdown
 exit
!
router ospf 1
 network 10.10.10.4 0.0.0.3 area 0
 network 192.168.80.0 0.0.0.255 area 0
 passive-interface FastEthernet0/1.80
 network 192.168.90.0 0.0.0.255 area 0
 passive-interface FastEthernet0/1.90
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
 ip address 10.10.10.14 255.255.255.252
 no shutdown
 exit
vlan 40
 name VLAN40
 exit
vlan 50
 name VLAN50
 exit
vlan 60
 name VLAN60
 exit
vlan 70
 name VLAN70
 exit
!
interface Vlan40
 ip address 192.168.40.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.40.1 192.168.40.10
ip dhcp pool VLAN40
 network 192.168.40.0 255.255.255.0
 default-router 192.168.40.1
 dns-server 192.168.90.2
 exit
!
interface Vlan50
 ip address 192.168.50.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.50.1 192.168.50.10
ip dhcp pool VLAN50
 network 192.168.50.0 255.255.255.0
 default-router 192.168.50.1
 dns-server 192.168.90.2
 exit
!
interface Vlan60
 ip address 192.168.60.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.60.1 192.168.60.10
ip dhcp pool VLAN60
 network 192.168.60.0 255.255.255.0
 default-router 192.168.60.1
 dns-server 192.168.90.2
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
 dns-server 192.168.90.2
 exit
!
interface FastEthernet0/2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 40,50,60
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 60,70
 no shutdown
 exit
!
router ospf 1
 network 10.10.10.12 0.0.0.3 area 0
 network 192.168.40.0 0.0.0.255 area 0
 passive-interface Vlan40
 network 192.168.50.0 0.0.0.255 area 0
 passive-interface Vlan50
 network 192.168.60.0 0.0.0.255 area 0
 passive-interface Vlan60
 network 192.168.70.0 0.0.0.255 area 0
 passive-interface Vlan70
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
 ip address 10.10.10.10 255.255.255.252
 no shutdown
 exit
vlan 10
 name VLAN10
 exit
vlan 20
 name VLAN20
 exit
vlan 30
 name VLAN30
 exit
!
interface Vlan10
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.10.1 192.168.10.10
ip dhcp pool VLAN10
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.90.2
 exit
!
interface Vlan20
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.20.1 192.168.20.10
ip dhcp pool VLAN20
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.1
 dns-server 192.168.90.2
 exit
!
interface Vlan30
 ip address 192.168.30.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.30.1 192.168.30.10
ip dhcp pool VLAN30
 network 192.168.30.0 255.255.255.0
 default-router 192.168.30.1
 dns-server 192.168.90.2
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
 switchport access vlan 30
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30
 no shutdown
 exit
!
router ospf 1
 network 10.10.10.8 0.0.0.3 area 0
 network 192.168.10.0 0.0.0.255 area 0
 passive-interface Vlan10
 network 192.168.20.0 0.0.0.255 area 0
 passive-interface Vlan20
 network 192.168.30.0 0.0.0.255 area 0
 passive-interface Vlan30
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
vlan 40
 name VLAN40
 exit
vlan 50
 name VLAN50
 exit
vlan 60
 name VLAN60
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 40,50,60
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 40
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
 switchport mode access
 switchport access vlan 50
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode access
 switchport access vlan 50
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
vlan 60
 name VLAN60
 exit
vlan 70
 name VLAN70
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 60,70
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 60
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 60
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 70
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 70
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
vlan 80
 name VLAN80
 exit
vlan 90
 name VLAN90
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 80,90
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 90
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 90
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
!
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 80
 spanning-tree portfast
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
vlan 10
 name VLAN10
 exit
vlan 20
 name VLAN20
 exit
vlan 30
 name VLAN30
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30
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
!
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode access
 switchport access vlan 30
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
| Core-RTR1 | Fa0/0 | Core-RTR2 | Fa1/0 | 10.10.10.0/30 | OSPF |
| Core-RTR1 | Fa0/1 | Core-RTR3 | Fa0/0 | 10.10.10.4/30 | OSPF |
| Core-RTR2 | Fa0/1 | Core-SW2 | Fa0/1 | 10.10.10.8/30 | OSPF |
| Core-RTR2 | Fa0/0 | Core-SW1 | Fa0/1 | 10.10.10.12/30 | OSPF |

## Services and checks

Set SVR-1 to 192.168.90.2 for DNS and SVR-2 to 192.168.90.3 for HTTP. Use gateway 192.168.90.1. Add a DNS A record for web.lab.test pointing to SVR-2.

The reference ACL blocks all IP traffic from VLANs 10 and 60 to SVR-2. Test DNS from both VLANs, then compare HTTP with VLAN 20 as a permitted control.
