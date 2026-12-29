# 03 · Wireless access and NAT

[All labs](../../README.md) · [Full topology](../../topologies/03.webp) · [Transit links](#transit-links) · [Test plan](../../verification.md)

A wireless client reaches the ISP through PAT. A public client reaches the internal web server through a static mapping. Each direction exercises a different translation on Core-RTR1.

![Lab 03 topology](../../topologies/03.webp)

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
interface Serial1/0
 ip address 10.10.10.1 255.255.255.252
 clock rate 64000
 no shutdown
 exit
!
interface Serial1/1
 ip address 10.10.10.9 255.255.255.252
 clock rate 64000
 no shutdown
 exit
!
interface FastEthernet0/0
 ip address 103.1.1.2 255.255.255.0
 ip nat outside
 no shutdown
 exit
interface Serial1/0
 ip nat inside
 exit
interface Serial1/1
 ip nat inside
 exit
ip route 0.0.0.0 0.0.0.0 103.1.1.1
access-list 1 permit 192.168.0.0 0.0.255.255
ip nat inside source list 1 interface FastEthernet0/0 overload
ip nat inside source static 192.168.1.3 103.1.1.3
!
router ospf 1
 network 10.10.10.0 0.0.0.3 area 0
 network 10.10.10.8 0.0.0.3 area 0
 default-information originate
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
interface Serial1/1
 ip address 10.10.10.5 255.255.255.252
 clock rate 64000
 no shutdown
 exit
!
interface FastEthernet0/0
 no shutdown
 exit
!
interface FastEthernet0/0.1
 encapsulation dot1Q 1 native
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
!
router ospf 1
 network 10.10.10.0 0.0.0.3 area 0
 network 10.10.10.4 0.0.0.3 area 0
 network 192.168.1.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.1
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
 ip address 10.10.10.10 255.255.255.252
 no shutdown
 exit
!
interface Serial1/1
 ip address 10.10.10.14 255.255.255.252
 no shutdown
 exit
!
interface FastEthernet0/0
 no shutdown
 exit
!
interface FastEthernet0/0.8
 encapsulation dot1Q 8
 ip address 192.168.8.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.8.1 192.168.8.10
ip dhcp pool VLAN8
 network 192.168.8.0 255.255.255.0
 default-router 192.168.8.1
 dns-server 192.168.1.2
 exit
!
interface FastEthernet0/0.9
 encapsulation dot1Q 9
 ip address 192.168.9.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.9.1 192.168.9.10
ip dhcp pool VLAN9
 network 192.168.9.0 255.255.255.0
 default-router 192.168.9.1
 dns-server 192.168.1.2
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
 dns-server 192.168.1.2
 exit
!
interface FastEthernet0/0.11
 encapsulation dot1Q 11
 ip address 192.168.11.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.11.1 192.168.11.10
ip dhcp pool VLAN11
 network 192.168.11.0 255.255.255.0
 default-router 192.168.11.1
 dns-server 192.168.1.2
 exit
!
interface FastEthernet0/0.12
 encapsulation dot1Q 12
 ip address 192.168.12.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.12.1 192.168.12.10
ip dhcp pool VLAN12
 network 192.168.12.0 255.255.255.0
 default-router 192.168.12.1
 dns-server 192.168.1.2
 exit
!
interface FastEthernet0/0.13
 encapsulation dot1Q 13
 ip address 192.168.13.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.13.1 192.168.13.10
ip dhcp pool VLAN13
 network 192.168.13.0 255.255.255.0
 default-router 192.168.13.1
 dns-server 192.168.1.2
 exit
!
router ospf 1
 network 10.10.10.8 0.0.0.3 area 0
 network 10.10.10.12 0.0.0.3 area 0
 network 192.168.8.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.8
 network 192.168.9.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.9
 network 192.168.10.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.10
 network 192.168.11.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.11
 network 192.168.12.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.12
 network 192.168.13.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.13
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
 ip address 10.10.10.6 255.255.255.252
 no shutdown
 exit
!
interface Serial1/1
 ip address 10.10.10.13 255.255.255.252
 clock rate 64000
 no shutdown
 exit
access-list 110 deny icmp 192.168.2.0 0.0.0.255 host 192.168.1.3 echo
access-list 110 deny icmp 192.168.2.0 0.0.0.255 host 192.168.1.4 echo
access-list 110 permit ip any any
!
interface FastEthernet0/0
 no shutdown
 exit
!
interface FastEthernet0/0.2
 encapsulation dot1Q 2
 ip address 192.168.2.1 255.255.255.0
 ip access-group 110 in
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.2.1 192.168.2.10
ip dhcp pool VLAN2
 network 192.168.2.0 255.255.255.0
 default-router 192.168.2.1
 dns-server 192.168.1.2
 exit
!
interface FastEthernet0/0.3
 encapsulation dot1Q 3
 ip address 192.168.3.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.3.1 192.168.3.10
ip dhcp pool VLAN3
 network 192.168.3.0 255.255.255.0
 default-router 192.168.3.1
 dns-server 192.168.1.2
 exit
!
interface FastEthernet0/0.4
 encapsulation dot1Q 4
 ip address 192.168.4.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.4.1 192.168.4.10
ip dhcp pool VLAN4
 network 192.168.4.0 255.255.255.0
 default-router 192.168.4.1
 dns-server 192.168.1.2
 exit
!
interface FastEthernet0/1
 no shutdown
 exit
!
interface FastEthernet0/1.5
 encapsulation dot1Q 5
 ip address 192.168.5.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.5.1 192.168.5.10
ip dhcp pool VLAN5
 network 192.168.5.0 255.255.255.0
 default-router 192.168.5.1
 dns-server 192.168.1.2
 exit
!
interface FastEthernet0/1.6
 encapsulation dot1Q 6
 ip address 192.168.6.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.6.1 192.168.6.10
ip dhcp pool VLAN6
 network 192.168.6.0 255.255.255.0
 default-router 192.168.6.1
 dns-server 192.168.1.2
 exit
!
interface FastEthernet0/1.7
 encapsulation dot1Q 7
 ip address 192.168.7.1 255.255.255.0
 no shutdown
 exit
!
ip dhcp excluded-address 192.168.7.1 192.168.7.10
ip dhcp pool VLAN7
 network 192.168.7.0 255.255.255.0
 default-router 192.168.7.1
 dns-server 192.168.1.2
 exit
!
router ospf 1
 network 10.10.10.4 0.0.0.3 area 0
 network 10.10.10.12 0.0.0.3 area 0
 network 192.168.2.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.2
 network 192.168.3.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.3
 network 192.168.4.0 0.0.0.255 area 0
 passive-interface FastEthernet0/0.4
 network 192.168.5.0 0.0.0.255 area 0
 passive-interface FastEthernet0/1.5
 network 192.168.6.0 0.0.0.255 area 0
 passive-interface FastEthernet0/1.6
 network 192.168.7.0 0.0.0.255 area 0
 passive-interface FastEthernet0/1.7
 exit
end
```

</details>

<details>
<summary><strong>ISP</strong></summary>

[Open ISP.cfg](ISP.cfg)

```text
enable
configure terminal
hostname ISP
!
interface FastEthernet0/0
 ip address 103.1.1.1 255.255.255.0
 no shutdown
 exit
!
interface FastEthernet1/0
 ip address 203.0.113.1 255.255.255.0
 no shutdown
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
vlan 1
 name VLAN1
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 1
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
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 4
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 4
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
spanning-tree mode rapid-pvst
vlan 5
 name VLAN5
 exit
vlan 6
 name VLAN6
 exit
vlan 7
 name VLAN7
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 5,6,7
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 5
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 6
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 6
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 7
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode access
 switchport access vlan 7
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
spanning-tree mode rapid-pvst
vlan 8
 name VLAN8
 exit
vlan 9
 name VLAN9
 exit
vlan 10
 name VLAN10
 exit
vlan 11
 name VLAN11
 exit
vlan 12
 name VLAN12
 exit
vlan 13
 name VLAN13
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 8,9,10,11,12,13
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode trunk
 switchport trunk allowed vlan 8,9,10,11,12,13
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode trunk
 switchport trunk allowed vlan 8,9,10,11,12,13
 no shutdown
 exit
spanning-tree vlan 8-13 priority 24576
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
vlan 8
 name VLAN8
 exit
vlan 9
 name VLAN9
 exit
vlan 10
 name VLAN10
 exit
vlan 11
 name VLAN11
 exit
vlan 12
 name VLAN12
 exit
vlan 13
 name VLAN13
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 8,9,10,11,12,13
 no shutdown
 exit
!
interface FastEthernet0/8
 switchport mode trunk
 switchport trunk allowed vlan 8,9,10,11,12,13
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 11
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 11
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 12
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 12
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 13
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode access
 switchport access vlan 13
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
spanning-tree mode rapid-pvst
vlan 8
 name VLAN8
 exit
vlan 9
 name VLAN9
 exit
vlan 10
 name VLAN10
 exit
vlan 11
 name VLAN11
 exit
vlan 12
 name VLAN12
 exit
vlan 13
 name VLAN13
 exit
!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 8,9,10,11,12,13
 no shutdown
 exit
!
interface FastEthernet0/10
 switchport mode trunk
 switchport trunk allowed vlan 8,9,10,11,12,13
 no shutdown
 exit
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 11
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 11
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/5
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 8
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/7
 switchport mode access
 switchport access vlan 8
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/8
 switchport mode access
 switchport access vlan 9
 spanning-tree portfast
 no shutdown
 exit
!
interface FastEthernet0/9
 switchport mode access
 switchport access vlan 9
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
| Core-RTR1 | Serial1/0 | Core-RTR2 | Serial1/0 | 10.10.10.0/30 | OSPF |
| Core-RTR2 | Serial1/1 | Core-RTR4 | Serial1/0 | 10.10.10.4/30 | OSPF |
| Core-RTR1 | Serial1/1 | Core-RTR3 | Serial1/0 | 10.10.10.8/30 | OSPF |
| Core-RTR4 | Serial1/1 | Core-RTR3 | Serial1/1 | 10.10.10.12/30 | OSPF |

## Edge and endpoint settings

- SW1 uses native VLAN 1. Set DNS, HTTP and mail to 192.168.1.2, .3 and .4 with gateway .1. Point web.lab.test and mail.lab.test to the corresponding addresses.
- Connect the AP to SW2 Fa0/2 on VLAN 2. Set a private WPA2 key locally and join the three phones via DHCP.
- The sample ISP client is 203.0.113.2/24 with gateway 203.0.113.1. Replace this example subnet if the ISP device is locked. The lab-only 103.1.1.0/24 segment follows the screenshot. Keep it isolated.
- For this example, PAT uses 103.1.1.2 and static NAT maps the web server to 103.1.1.3. Check from the public client using HTTP. The sample ACL blocks wireless echo requests to web and mail while allowing HTTP.
- Check the serial DCE ends before use. The serial ring is R1 S1/0 to R2 S1/0, R2 S1/1 to R4 S1/0, R4 S1/1 to R3 S1/1 and R1 S1/1 to R3 S1/0. SW4 is the chosen spanning-tree root.
