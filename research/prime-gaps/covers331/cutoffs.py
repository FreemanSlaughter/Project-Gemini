"""Exact moments and normal approximation for survivor counts."""
from math import prod,isqrt,sqrt,erfc
from statistics import NormalDist
from selectrows import ps,Path
qset=[q for q in range(337,16385) if all(q%d for d in range(2,isqrt(q)+1))]
s=prod(1-1/q for q in qset)
base=prod(1-1/(q-1)**2 for q in qset)
correction=[1.]*13900
for q in qset:
    for j in range(q,13900,q):
        correction[j]*=(q-1)/(q-2)
cov=[s*s*(base*f-1) for f in correction]
cov[0]=s*(1-s)
print("row count mean sd cutoff002 selection002 cutoff005 selection005")
for row,l in enumerate(Path("cover/custom.13900.331").read_text().splitlines(),1):
    c,*r=map(int,l.split())
    y=[i for i in range(13900) if all(i%p!=x for p,x in zip(ps,r))]
    assert c==len(y)
    variance=c*cov[0]+2*sum(cov[j-i] for k,i in enumerate(y) for j in y[k+1:])
    sd=sqrt(variance);mu=c*s
    d=NormalDist(mu,sd)
    a,b=(round(d.inv_cdf(t)-.5) for t in (.002,.005))
    print(row,c,round(mu,4),round(sd,4),a,round(d.cdf(a+.5),7),b,round(d.cdf(b+.5),7))
