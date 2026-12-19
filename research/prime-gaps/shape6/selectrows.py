"""Select distinct new 359# rows, filter prior work and check counts by direct gcd."""
import sys
from pathlib import Path
from math import gcd
root=Path(sys.argv[1] if len(sys.argv)>1 else '..')
sys.path.insert(0,str(root/'bigger5'))
from select359 import ps, P, excluded, start, distance
n=13600
rows=Path(f'cover/custom.{n}.359')

def choose(prior):
    raw=Path('build/raw.txt').read_text().splitlines()
    estimate=Path('build/scores.txt').read_text().splitlines()[1:]
    assert len(raw)==len(estimate)==720
    candidates=[]
    for original,s in zip(raw,estimate):
        origin,_,_,_,_,*r=original.split()
        origin=int(origin)
        r=[(int(a)+n//2-6500)%q for a,q in zip(r,ps,strict=True)]
        exceptional=tuple(q for a,q in zip(r,ps) if q>7 and (a-int(origin)-n//2+6500)%q!=0)
        assert 1<=len(exceptional)<=2
        i,width,c,_,_,rawp,cut,frac,keep,sel,rate=s.split()
        candidates.append((float(rate),int(c),r,exceptional,origin,rawp,cut,frac,keep,sel))
    top=[]
    # Keep six best overall and reserve two places for double perturbations.
    with rows.open('w') as f:
        for rate,c,r,changed,origin,rawp,cut,frac,keep,sel in sorted(candidates,reverse=True):
            if changed in top or (len(top)>=6 and len(changed)<2):continue
            B=start(r)
            if min(distance(B,z) for z in prior)<=10**6:continue
            prior.append(B)
            print(c,*r,file=f)
            top.append(changed)
            print(len(top),c,'+'.join(map(str,changed)),origin+n//2-6500,cut,frac,keep,rawp,sel,'%.10g'%rate)
            if len(top)==8:break
    assert len(top)==8

def audit(cat,old):
    assert len(cat)==249 and len(old)==8
    new=[]
    for line in rows.read_text().splitlines():
        c,*r=map(int,line.split())
        B=-sum(a*(P//q)*pow(P//q,-1,q) for a,q in zip(r,ps,strict=True))%P
        assert all(0<=a<q and (B+a)%q==0 for a,q in zip(r,ps))
        assert c==sum(gcd(B+i,P)==1 for i in range(n))
        assert (B+12000000000*P+n).bit_length()<=517
        new.append(B)
    assert len(new)==8
    print('Validated eight 359# rows by direct gcd and residue checks')
    for name,others in [('catalogue starts',cat),('prior rows',old),('new rows',new)]:
        minimum=min(distance(a,b) for i,a in enumerate(new) for j,b in enumerate(others) if new is not others or i!=j)
        assert minimum>10**6
        print('Minimum separation from',len(others),name,minimum)

if __name__=='__main__':
    cat=excluded(root/'records/allgaps.sql')
    old=[start(list(map(int,row.split()[1:]))) for row in (root/'bigger5/cover/custom.15200.359').read_text().splitlines()]
    if '--choose' in sys.argv:choose(cat+old)
    else:audit(cat,old)
