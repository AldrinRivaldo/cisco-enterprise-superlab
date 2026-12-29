"""Offline consistency checks. Run with Python 3 from the repository root."""
from pathlib import Path
from ipaddress import ip_interface
from collections import defaultdict
import re

for doc in Path('.').rglob('*.md'):
    for dest in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
        if not dest.startswith('https://'):
            assert (doc.parent / dest.split('#')[0]).is_file(), (doc, dest)

for lab, count, links in zip(range(1,5), (9,13,11,13), (4,7,4,7)):
    root = Path(f'configs/0{lab}')
    files = {f.stem:f.read_text() for f in root.glob('*.cfg')}
    assert len(files)==count
    ips = set()
    pairs = defaultdict(list)
    for device, text in files.items():
        assert 'hostname '+device+'\n' in text and text.endswith('end\n')
        assert not re.search(r'(?i)\b(password|secret|key-string)\b', text)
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
            port=p if p.startswith('Serial') else 'FastEthernet'+(p if '/' in p else '0/'+p)
            body=files[device].split('interface '+port+'\n',1)[1].split(' exit')[0]
            assert ' ip address '+str(ip_interface(subnet).network[j])+' ' in body
            block=files[device].split('router '+protocol.lower()+' ',1)[1].split(' exit')[0]
            assert ' network '+subnet.split('/')[0]+' ' in block
    if lab==4:
        for i,mode in enumerate(('active','passive','desirable','auto'),1):
            assert files[f'SW{i}'].count(' mode '+mode+'\n')==3
    print(f'Lab {lab}: {count} configurations, {links} transit pairs, {len(ips)} unique interface addresses')
