"""Independent class audit. Optionally compare to the source SQL dump."""
from selectrows import Path,ps,P,start,excluded,distance,csv,priorclasses
from math import gcd
import sys,re

def audit():
    prior=list(map(int,Path('excluded.txt').read_text().split()))
    assert len(prior)==396
    if len(sys.argv)>1:
        path=sys.argv[1]
        assert prior==excluded(path)
        explicit=[]
        with Path(path).open() as f:
            for row in csv.reader((s[24:].strip()[:-2] for s in f if s.startswith('INSERT INTO gaps VALUES(')),quotechar="'"):
                if not re.search(r'(?<!\d)331#',row[9]):continue
                m=re.fullmatch(r'(\d+)\*331#/(\d+)-(\d+)',row[9].replace(' ',''))
                assert m,row
                D=int(m[2])
                assert P%D==0
                explicit.append((int(m[1])*(P//D)-int(m[3]))%P)
        print('Additional check against all',len(explicit),'explicit 331# expressions')
        prior+=explicit
    print('Frozen starting residues',396)
    rows=Path('cover/custom.12000.331').read_text().splitlines()
    assert len(rows)==8
    seen=[]
    for j,line in enumerate(rows):
        c,*r=map(int,line.split())
        assert len(r)==len(ps) and all(0<=a<q for a,q in zip(r,ps))
        B=start(r)
        assert all((B+a)%q==0 for a,q in zip(r,ps))
        assert c==sum(gcd(B+i,P)==1 for i in range(12000))
        assert c<=1200
        center=max(range(5041,6960),key=lambda x:sum(x%q==a for q,a in zip(ps,r)))
        diff=[q for q,a in zip(ps,r) if center%q!=a]
        assert diff[:4]==[2,3,5,7] and len(diff) in [5,6]
        sep=min(distance(B,v) for v in prior+priorclasses()+seen)
        assert sep>10**6
        seen.append(B)
        print('Row',j+1,'survivors',c,'nominal center',center,'extra primes',diff[4:])
    print('Minimum separation from catalogue starts',min(distance(B,v) for B in seen for v in prior))
    print("Minimum separation from earlier runs",min(distance(B,v) for B in seen for v in priorclasses()))
    print('Minimum separation within new classes',min(distance(B,v) for j,B in enumerate(seen) for v in seen[:j]))
if __name__=='__main__':
    audit()
