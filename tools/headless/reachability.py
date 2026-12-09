import sys
lines=open(sys.argv[1],encoding='utf-8',errors='replace').read().split('\n')
idx=[i for i,l in enumerate(lines) if '[RD]count' in l]
s0=idx[-2] if len(idx)>1 else 0
recs=[]
for l in lines[s0+1:idx[-1]]:
    if '[RD]|' not in l: continue
    p=l.split('[RD]|',1)[1].split('|')
    if len(p)<5: continue
    ins=[a.split('/') for a in p[3].split(';') if a and a!='EMPTY']
    recs.append((p[0],p[1],[o for o in p[2].split(',') if o],ins))
W='worldforge:'
base=set(open(sys.argv[2] if len(sys.argv) > 2 else 'reach_sources.txt').read().split())
reach=set(base); changed=True
while changed:
    changed=False
    for typ,rid,outs,ins in recs:
        if all(any(a in reach for a in alt) for alt in ins):
            for o in outs:
                if o not in reach: reach.add(o); changed=True
targets=open(sys.argv[3] if len(sys.argv) > 3 else 'reach_targets.txt').read().split()
miss=[t for t in targets if t not in reach]
print('UNREACHABLE:', len(miss))
for t in miss:
    rs=[(rid,[alt[:2] for alt in ins if not any(a in reach for a in alt)]) for typ,rid,outs,ins in recs if t in outs]
    print(' ',t, rs[:2])
open('reachable.txt','w').write('\n'.join(sorted(reach)))
