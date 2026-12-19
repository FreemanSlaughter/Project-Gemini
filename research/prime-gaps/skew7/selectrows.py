"""Select physically distinct 359# rows. Verify counts, size and separation."""
import sys
from pathlib import Path
from math import gcd
root=Path(sys.argv[1] if len(sys.argv)>1 else '..')
sys.path.insert(0,str(root/'bigger5'))
from select359 import ps,P,excluded,start,distance
n=13400
file=Path(f'cover/custom.{n}.359')
cat=excluded(root/'records/allgaps.sql')
old=[start(list(map(int,line.split()[1:]))) for folder,width in [('bigger5',15200),('shape6',13600)] for line in (root/f'{folder}/cover/custom.{width}.359').read_text().splitlines()]
assert len(cat)==249 and len(old)==16
larger=[start(list(map(int,line.split()[1:-1]))) for line in (root/'larger7/cover/custom.13800.367').read_text().splitlines()]
assert len(larger)==16
prev=cat+old

def choose():
    raw=Path('build/raw.txt').read_text().splitlines()
    scores=Path('build/scores').read_text().splitlines()[1:]
    assert len(raw)==len(scores)
    chosen,used=[],[]
    with file.open('w') as f:
        print('row count skew phase changes raw cutoff rate')
        for line,s in sorted(zip(raw,scores),key=lambda t:-float(t[1].split()[-1])):
            shift,rawscore,c,*r=line.split()
            i,width,total,mean,sd,rawp,cut,frac,ret,selected,rate=s.split()
            assert c==total and int(width)==n
            r=list(map(int,r))
            a=[(x-int(shift)-n//2)%p for x,p in zip(r,ps,strict=True)]
            phase=next(j for j in range(210) if all(j%p==x for p,x in zip(ps[:4],a)))
            div=tuple((p,x) for p,x in zip(ps,a) if p>7 and x)
            q=tuple(p for p,x in div)
            if q in used:continue
            b=start(r)
            if min(distance(b,z) for z in prev+chosen)<=10**6:continue
            chosen.append(b);used.append(q)
            print(c,*r,file=f)
            print(len(chosen),c,shift,phase,','.join(f'{p}:{x}' for p,x in div) or "-",rawp,cut,rate)
            if len(chosen)==8:break
    assert len(chosen)==8

def audit():
    fresh=[]
    for row in file.read_text().splitlines():
        c,*r=map(int,row.split())
        b=-sum(a*(P//q)*pow(P//q,-1,q) for a,q in zip(r,ps,strict=True))%P
        assert all(0<=a<q and (b+a)%q==0 for q,a in zip(ps,r))
        assert c==sum(gcd(b+i,P)==1 for i in range(n))
        assert (b+12000000000*P+n).bit_length()<=517
        fresh.append(b)
    assert len(fresh)==8
    print('All eight 359# rows validated by direct gcd and residue checks.')
    for label,v in [('catalogue starts',cat),('prior rows',old),('other new rows',fresh)]:
        dist=min(distance(a,b) for i,a in enumerate(fresh) for j,b in enumerate(v) if v is not fresh or i!=j)
        assert dist>10**6
        print('Minimum separation from',len(v),label,dist)

    print('Pairwise offsets modulo 359# within 1,000,000 of zero')
    print('row_359 row_367 orientation offset')
    delta=lambda t: (t+P//2)%P-P//2
    for i,x in enumerate(fresh,1):
        for j,y in enumerate(larger,1):
            for orientation,z in [('direct',x-y),('reflection',x+y)]:
                if abs(delta(z))<=10**6:
                    print(i,j,orientation,delta(z))
                    if orientation=='direct':assert i<=4
    print('Minimum direct separation modulo 359# for rows 5-8 versus all 367# rows',min(abs(delta(x-y)) for x in fresh[4:] for y in larger))
    assert min(abs(delta(x-y)) for x in fresh[4:] for y in larger)>10**6

if __name__=='__main__':
    if '--choose' in sys.argv:choose()
    else:audit()
