"""Reconstruct every logged 1277# candidate and count survivors without a combined sieve."""
from decimal import Decimal as D, getcontext
from math import prod, isqrt
from pathlib import Path

getcontext().prec=60
primes=[k for k in range(2,16385) if all(k%i for i in range(2,isqrt(k)+1))]
P=prod(q for q in primes if q<=1277)
D0=2310
g,r=divmod(P,D0)
assert r==0 and 2003*g%D0==643
first=63119791
total=128*16384
last=P*(first+total)+2003*g
G=int(D('42.541')*D(last).ln())+1
H=(G+1)//2
assert G==52806 and H==26403
best=0
rows=Path('pilot.txt').read_text().splitlines()
for line in rows:
    merit,*fields=line.split()
    gap,m,count,left,right,lo,hi=map(int,fields)
    assert first<=m<first+total
    center=P*m+g*2003
    assert center+left==lo<center<=hi==center+right and hi-lo==gap
    score=D(gap)/D(lo).ln()
    assert abs(score-D(merit))<D('1e-11')
    ok=bytearray([1])*(2*H)
    for q in primes:
        a=(H-center)%q
        ok[a::q]=bytes(len(range(a,2*H,q)))
    assert sum(ok)==count
    assert score>best or score>25
    best=max(best,score)
    print('Multiplier',m,'survivors',count,'gap',gap,'merit',f'{score:.15f}')
progress=Path('pilot.log').read_text().splitlines()[1:]
assert len(progress)==16
for i,line in enumerate(progress,1):
    words=line.split()
    assert int(words[1])==i*8*16384 and int(words[3])==i*8
assert abs(D(words[7])-best)<D('1e-7')
print('Positions and survivor counts match for',len(rows),'reported pairs')
