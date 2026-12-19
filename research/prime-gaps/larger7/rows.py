"""Select and audit the new 367# search rows."""
from pathlib import Path
from math import prod,isqrt,gcd
import csv
import re
import sys
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
width=13800
blocks=2152
def primes(limit):
    return [i for i in range(2,limit+1) if all(i%q for q in range(2,isqrt(i)+1))]
ps=primes(367)
A=prod(ps)
def distance(a,b,modulus):
    return min((a-b)%modulus,(b-a)%modulus,(a+b)%modulus,(-a-b)%modulus)
def start(r,qs):
    a=prod(qs)
    return -sum(t*(a//p)*pow(a//p,-1,p) for t,p in zip(r,qs,strict=True))%a
def exclusions():
    prior=[]
    with (root/'records/allgaps.sql').open() as f:
        for line in f:
            if not line.startswith("INSERT INTO gaps VALUES("):continue
            row=next(csv.reader([line[24:].strip()[:-2]],quotechar="'"))
            if not 148<=int(row[8])<=157:continue
            m=re.fullmatch(r'(\d+)\*(\d+)#/(\d+)-(\d+)',row[9].replace(' ',''))
            assert m,row
            q,r=divmod(int(m[1])*prod(primes(int(m[2]))),int(m[3]))
            assert r==0
            prior.append(q-int(m[4]))
    old=[]
    for f in ['bigger5/cover/custom.15200.359','shape6/cover/custom.13600.359']:
        for line in (root/f).read_text().splitlines():
            old.append(start(map(int,line.split()[1:]),ps[:-1]))
    return prior,old
cat,old=exclusions()
def separations(b):
    return (min(distance(b,z,A) for z in cat),
            min(distance(b,z,A//367) for z in old))
cover=Path('cover/custom.13800.367')
def choose():
    scores=Path('build/scores.txt').read_text().splitlines()[1:]
    raw=Path('build/raw.txt').read_text().splitlines()
    assert len(scores)==len(raw)==768
    ordered=sorted(zip(scores,raw),key=lambda t:-float(t[0].split()[-1]))
    seen=[]
    changed=set()
    print('row origin changed_primes offsets cutoff fraction predicted rate')
    with cover.open('w') as output:
        for score,src in ordered:
            _,n,c,mean,sd,rawp,cut,frac,keep,sel,rate=score.split()
            origin,_,_,_,count,*values=src.split()
            assert count==c and int(n)==width
            vals=list(map(int,values))
            perturb=tuple(p for p,r in zip(ps,vals,strict=True) if p>7 and int(origin)%p!=r)
            assert 1<=len(perturb)<=2
            if perturb in changed:continue
            b=start(vals,ps)
            if min(separations(b))<=10**6 or any(distance(b,z,A)<=10**6 for z in seen):continue
            seen.append(b)
            changed.add(perturb)
            print(count,*vals,file=output)
            print(len(seen),origin,'+'.join(map(str,perturb)),count,cut,frac,sel,rate)
            if len(seen)==16:break
    assert len(seen)==16

def audit():
    seen=[]
    minimum=[A,A,A]
    for line in cover.read_text().splitlines():
        c,*vals=map(int,line.split())
        b=start(vals,ps)
        assert all(0<=r<p and (b+r)%p==0 for p,r in zip(ps,vals,strict=True))
        assert c==sum(gcd(b+j,A)==1 for j in range(width))
        assert (b+(blocks*16384+1)*A+width).bit_length()<=517
        assert (b+((blocks+1)*16384+1)*A+width).bit_length()>517
        d=[*separations(b),min((distance(b,z,A) for z in seen),default=A)]
        assert min(d)>10**6
        minimum=list(map(min,minimum,d))
        seen.append(b)
    assert len(seen)==16
    print('Prime bound, bits and floor((2^517-1)/primorial)')
    for p in [359,367,373,379,383]:
        a=prod(primes(p))
        print(p,a.bit_length(),(2**517-1)//a)
    print('Checked rows',len(seen),'interval width',width,'inclusive multipliers',1,blocks*16384)
    sys.path.insert(0,str(root/'target42'))
    from threshold import cutoff
    print('Minimum winning gap limits',cutoff(A+min(seen)-16384)[0],cutoff(A*blocks*16384+max(seen)+width)[0])
    for n,k,d in zip([len(cat),len(old),len(seen)],['catalogue entries','359# covers','367# covers'],minimum):
        print('Minimum separation from',n,k,d)
if __name__=='__main__':
    if '--choose' in sys.argv:choose()
    else:audit()
