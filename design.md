# Deployment notes

[Lab index](README.md) · [Test matrix](verification.md)

1. Use an isolated Packet Tracer copy. Lab passwords, simulated public IPs and DNS names belong only in this environment. The enable secret is `cisco` as required by the exercises.
2. Match physical links against the diagram. Where labels overlap, the per-lab transit table and port assignments document the chosen mapping. Use clock rate only on the DCE side. Fixed 802.1Q switches may omit the encapsulation command.
3. Configure VLANs, trunks and access ports first. The lab 04 VTP server must advertise the VLANs before client access assignments. Keep VLAN 1 at its default name.
4. Check gateway reachability and DHCP leases. Pools reserve .1 through .10. Check routing adjacencies and both directions of each path before testing access policy. To reproduce the unrestricted baseline, defer the ip access-group lines until that step.
5. Configure endpoint services in the GUI. Apply the ACL bindings, repeat the same tests and capture counters. Save with `copy running-config startup-config` and save a separate activity copy.

## Interpretation limits

The CLI examples assume area 0 and the displayed interface families. Feature support varies across simulator images, especially authenticated NTP and multilayer switch ACLs. Record rejected commands and model details. The test matrix describes expected behavior only.
