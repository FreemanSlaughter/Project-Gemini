"""Check the residue rows and their circular separation from prior classes."""
from math import prod,isqrt
from pathlib import Path
import csv, re,sys
from choose import residue as project, earlier as priors, distance as dist, ps

def primorial(t):
    return prod(j for j in range(2,t+1) if all(j%d for d in range(2,isqrt(j)+1)))

def decode(t):
    t=t.replace(" ","")
    if t.isdecimal():return int(t)
    m=re.fullmatch(r"(\d+)\*(\d+)#(?:/(\d+))?([+-]\d+)",t)
    if not m:raise ValueError(t)
    n=int(m[1])*primorial(int(m[2]))
    d=int(m[3] or '1')
    assert n%d==0
    return n//d+int(m[4])

def catalogue(filename):
    with Path(filename).open() as f:
        for r in csv.reader((l[24:].strip()[:-2] for l in f if l.startswith("INSERT INTO gaps VALUES(")),quotechar="'"):
            if 53<=int(r[8])<=62:
                yield decode(r[9])
def check(path):
    rows=[]
    for line in Path(path).read_text().splitlines():
        c,*r=map(int,line.split())
        assert len(r)==len(ps)
        assert all(0<=v<q for q,v in zip(ps,r))
        # Standalone CRT reconstruction and direct count via gcd.
        from math import gcd
        P=prod(ps)
        B=-sum(P//q*pow(P//q,-1,q)*v for q,v in zip(ps,r))%P
        assert all((B+v)%q==0 for q,v in zip(ps,r))
        assert c==sum(gcd(B+i,P)==1 for i in range(4400))
        assert B==project(r)
        rows.append(B)
    return rows
def main():
    old=priors()
    new=check('cover/custom.4400.137')
    assert len(new)==8
    print('Former classes projected to 137#',len(old),'new classes',len(new))
    first=15000000*primorial(137)
    last=711320000*primorial(137)+4400
    assert first>2**154 and last<2**205
    print('All windows above 2^154 and below 2^205')
    print('Minimum projected separation from earlier classes',min(dist(a,b) for a in new for b in old))
    print('Minimum projected separation between new classes',min(dist(a,b) for i,a in enumerate(new) for b in new[:i]))
    assert all(dist(a,b)>10**6 for i,a in enumerate(new) for b in old+new[:i])
    if len(sys.argv)>1:
        cat=list(catalogue(sys.argv[1]))
        minimum=min(dist(a,b) for a in new for b in cat)
        print('Catalogue starts with 53 to 62 digits',len(cat),'minimum projected separation',minimum)
        assert minimum>10**6
if __name__=='__main__':main()
