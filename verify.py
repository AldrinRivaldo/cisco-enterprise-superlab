"""Offline consistency checks. Run with Python 3 from the repository root."""
from pathlib import Path
from ipaddress import ip_interface
from collections import defaultdict
import re

for doc in Path('.').rglob('*.md'):
    for dest in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
        if not dest.startswith(("https://", "#")):
            assert (doc.parent / dest.split('#')[0]).is_file(), (doc, dest)

for lab, count, links in zip(range(1,5), (9,13,11,13), (4,7,4,7)):
    root = Path(f'configs/0{lab}')
    files = {f.stem:f.read_text() for f in root.glob('*.cfg')}
    assert len(files)==count
    ips = set()
    pairs = defaultdict(list)
    for device, text in files.items():
        assert 'hostname '+device+'\n' in text and text.endswith('end\n')
        assert "enable secret cisco" in text and text in (root/"README.md").read_text()
        for addr, mask in re.findall(r'^ ip address (\S+) (\S+)',text,re.M):
            a=ip_interface(addr+'/'+mask)
            assert a.ip not in ips and a.ip in a.network.hosts(), (device,a)
            ips.add(a.ip)
            if a.network.prefixlen==30:
                pairs[str(a.network)].append(device)
                assert f' network {a.network.network_address} 0.0.0.3' in text
        for gateway in re.findall(r' default-router (\S+)',text):
            assert ' ip address '+gateway+' ' in text
    assert len(pairs)==links
    for subnet, nodes in pairs.items():
        assert len(set(nodes))==2, (subnet,nodes)
        row=next(r for r in (root/'README.md').read_text().splitlines() if '| '+subnet+' |' in r)
        left,x,right,y,_,protocol=[s.strip() for s in row.strip('|').split('|')]
        assert set(nodes)=={left,right}
        for j,(device,p) in enumerate([(left,x),(right,y)],1):
            port=p if p.startswith('Serial') else 'FastEthernet'+p[2:]
            body=files[device].split('interface '+port+'\n',1)[1].split(' exit')[0]
            assert ' ip address '+str(ip_interface(subnet).network[j])+' ' in body
            block=files[device].split('router '+protocol.lower()+' ',1)[1].split(' exit')[0]
            assert ' network '+subnet.split('/')[0]+' ' in block
    if lab==4:
        for i,mode in enumerate(('active','passive','desirable','auto'),1):
            assert files[f'SW{i}'].count(' mode '+mode+'\n')==3
    print(f'Lab {lab}: {count} configurations, {links} transit pairs, {len(ips)} unique interface addresses')
    def check(node,*tokens):
        for token in tokens:
            assert token in files[node],(lab,node,token)
    for name,body in files.items():
        dns=['90.2','100.2','1.2','1.3'][lab-1]
        assert body.count('ip dhcp pool ')==body.count('dns-server 192.168.'+dns)
        for v in re.findall(r'^ip dhcp pool VLAN(\d+)',body,re.M):
            check(name,f'ip dhcp excluded-address 192.168.{v}.1 ',f'default-router 192.168.{v}.1\n')
    if lab==1:
        check('Core-RTR3','ip access-group 101 out',*[f'101 deny ip 192.168.{v}.0 0.0.0.255 192.168.90.0' for v in (10,60)])
    if lab==2:
        for name in ['Core-RTR1','Core-RTR2','Core-RTR3','Core-SW1']:
            check(name,'router eigrp 10\n','no auto-summary')
        check('Core-SW2','deny tcp any host 192.168.100.3 eq 80','ip access-group block_http out')
        check('Core-RTR1','redistribute eigrp 10 subnets','redistribute ospf 1 metric')
        check('SW6','allowed vlan 70,80,90','access vlan 80')
    if lab==3:
        check('Core-RTR1','default-information originate','source list 1 pool CLIENTS','source static 192.168.1.3 103.1.1.3')
        check('Core-RTR2','ip access-group 102 out',*[f'102 deny ip 192.168.2.0 0.0.0.255 host 192.168.1.{i}' for i in (3,4)])
        check('SW4','spanning-tree vlan 8-13 priority 24576')
    if lab==4:
        for device in ('Core-RTR1','Core-SW1'):
            check(device,'redistribute eigrp 1 metric-type 1 subnets','redistribute ospf 10 metric')
        for device in files:
            if device.startswith('Core'):
                check(device,'ntp server 192.168.1.3 key 1','ntp trusted-key 1')
        for i,p in [(2,110),(3,100)]:
            check('Core-RTR'+str(i),'standby 1 ip 192.168.1.254',f'standby 1 priority {p}','ip access-group block_ping out','permit ip any any')
        for v,node in enumerate(('Core-SW1','SW5','SW6'),2):
            check(node,'vtp domain AgunaCourse','vtp mode '+('server' if v==2 else 'client'),f'spanning-tree vlan {v} priority 24576')
        assert files['SW7'].count('violation shutdown')==3
print('Static checks passed. Packet Tracer execution is separate.')
