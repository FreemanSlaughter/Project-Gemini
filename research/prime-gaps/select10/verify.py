"""Check coordinates and thresholds for the held-out sample, replay its proofs and optionally compare GMP blocks."""
from plan import *
from search import limits,check
from summary import load,arms
import argparse
from decimal import Decimal as D

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--generate',action='store_true')
p.add_argument('--blocks',nargs=2,type=Path,metavar=('FUSED','REFERENCE'))
args=p.parse_args()
sys.path[1:1]=[str(ROOT/'accelerated10'),str(ROOT/'staged9'),str(ROOT/'aim')]
from checks import independent
from audit_runs import prior_starts,cover,cutoff,expand,replay,check_prefix
cat=prior_starts()
experiment=load()
leaders=set()
for _,ids in arms(experiment):
    leaders.add(max((float(experiment[i][1]['merit']),i) for i in ids)[1])
seen=set()
proofs=[]
for i,(cfg,r) in experiment.items():
    a,b=cover(409,15200,i,TRAIN)
    assert (a*(START+N)+b+15200).bit_length()<=621
    path=HERE/'logs'/f'{i}.txt'
    best=(0.,0,0)
    for line in path.read_text().splitlines():
        val,*nums=line.split()
        g,lo,hi,k,m,x,y=map(int,nums)
        origin=a*m+b
        merit=D(g)/D(lo).ln()
        assert lo not in seen and i==k and START<=m<START+N
        assert origin+x==lo and origin+y==hi and hi-lo==g>0 and x<7600<=y
        assert abs(merit-D(val))<D('1e-9')
        seen.add(lo)
        best=max(best,(float(val),g,m))
        old=expand(cat[g])
        if (i in leaders and m==int(r['multiplier'])) or merit>=24 or lo<old:
            counts=independent(origin,15200)
            assert all(u<=v for u,v in zip(counts,limits(cfg),strict=True))
            assert counts[0]==check_prefix(origin,15200,409,56)
            proofs.append((merit,'r'+str(i),m,x,y,counts[0],g,lo,hi,old,D(g)/D(old).ln(),cutoff(lo)[0]))
            if args.blocks:
                raw=check(*args.blocks,cfg,START+(m-START)//16384*16384)
                assert line in raw.splitlines()
    assert best==(float(r['merit']),int(r['gap']),int(r['multiplier']))
assert leaders<={int(r[1][1:]) for r in proofs}
print('Distinct reports',len(seen),'distinct leaders',len(leaders),'at least 24',sum(t[0]>=24 for t in proofs),'improved',sum(t[7]<t[9] for t in proofs))
for row in sorted(proofs,reverse=True):
    replay(row,args.generate,HERE)
    print(row[1],row[2],row[7],row[8])
