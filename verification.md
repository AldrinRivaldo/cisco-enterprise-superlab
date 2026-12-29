# Verification plan

[Project overview](README.md)

These are proposed checks for a repeat session in Packet Tracer. Record the device, source, destination, expected behavior and actual output for each test. Use commands supported by the simulated device.

## 01 · Client to web server

[Topology](topologies/01.webp) · [Activity indicator](evidence/01-progress.png)

1. On a VLAN 20 client, use `ipconfig /all` to check the DHCP address, gateway and DNS server.
2. Check `show vlan brief` and `show interfaces trunk` on the switches. Follow the VLAN to its gateway and inspect the SVI or router subinterface with `show ip interface brief`.
3. Check `show ip ospf neighbor` and `show ip route` on the routed path to VLAN 90.
4. Compare web access by IP and hostname. If only the hostname fails, check DNS. Repeat from VLAN 10. DNS should still resolve, while ACL 101 should block access to the web server. Inspect `show access-lists`.

## 02 · EIGRP and OSPF

[Topology](topologies/02.webp) · [Activity indicator](evidence/02-progress.png)

1. Identify the boundary router with `show ip protocols`. Inspect `show ip eigrp neighbors` and `show ip ospf neighbor`.
2. On the client gateway, look up the VLAN 100 network in `show ip route`. On the server gateway, look up the client network. Record each route source and next hop.
3. From the client, run `tracert` to the web server IP and open the site. If a route is missing, review redistribution in the direction that should supply that prefix.

## 03 · Wireless access and NAT

[Topology](topologies/03.webp) · [Activity indicator](evidence/03-progress.png)

1. Confirm wireless association, DHCP settings and gateway reachability. Check the allowed VLANs along the access path and inspect `show spanning-tree`.
2. Check the internal default route and the edge router's path to the ISP. Generate outbound traffic from an inside client and inspect `show ip nat translations` while the flow is active.
3. From the public client, test the published service using its mapped address. Compare the static mapping and ACL policy with the outbound dynamic translation. Record the outcome of each direction separately.

## 04 · Bundled links and forwarding

[Topology](topologies/04.webp) · [Activity indicator](evidence/04-progress.png)

1. Run `show etherchannel summary` at both ends of each bundle. Record the protocol, port-channel state and participating members.
2. Check `show interfaces trunk` and `show spanning-tree` for the target VLAN. Identify the forwarding path and any alternate path.
3. In a disposable lab copy, run a continuous connectivity check, disconnect one bundled member and inspect the remaining members. Restore the link and record packet loss and recovery.
4. Check the OSPF and EIGRP neighbor tables and compare routing before and after the test. Note any changes separately from Layer 2 events.

## Capturing results

For labs 03 and 04, inspect the activity assessment if available before attributing missing points to a feature. Remove passwords, keys and personal identifiers from any output before publication.
