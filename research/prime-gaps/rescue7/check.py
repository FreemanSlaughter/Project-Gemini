"""Independently replay the 12 leading contributions in each released row."""
import csv
from math import prod,isqrt,sqrt,log,erfc,isclose
from bisect import bisect_left
from pathlib import Path

pooled=Path('ranking.txt').read_text().splitlines()
primes=[q for q in range(2,7001) if all(q%i for i in range(2,isqrt(q)+1))]
for p,n,span in [(97,2820,3700),(137,3880,5000)]:
    wheel=[q for q in primes if q<=p]
    tail=[q for q in primes if q>p]
    A=prod(wheel)
    assert (513000001*A+n).bit_length()<=(154 if p==97 else 205)
    u=prod(q/(q-1) for q in wheel)
    chance=[u/log(A*(1000000+(2*i+1)*8000000)) for i in range(32)]
    v=prod((q-1)/q for q in tail)
    slope=-log(1-sum(chance)/32/v)
    cv=[prod(1-(1 if d%q==0 else 2)/q for q in tail)-v*v for d in range(2*span+1)]
    scores=[s.split() for s in pooled if s.startswith(f'Selection {p} ')]
    with Path(f'weak.{p}.tsv').open() as handle:
        table=list(csv.DictReader(handle,delimiter='\t'))
    counts=dict(tuple(map(int,s.split())) for s in Path(f'targets.{p}').read_text().splitlines())
    rows=Path(f'cover/custom.{n}.{p}').read_text().splitlines()
    assert len(scores)==len(rows)==8 and len(table)==96
    tested=0
    for i,(line,t) in enumerate(zip(rows,scores,strict=True),1):
        c,*residues=map(int,line.split())
        rank,full,sel,frac,sd=map(float,t[3:8])
        cut,k,total=map(int,t[8:])
        top=[r for r in table if int(r['row'])==i]
        assert len(top)==12
        xs=[x for x in range(-span,span+1) if all((x+n//2-r)%q for q,r in zip(wheel,residues,strict=True))]
        mid=bisect_left(xs,0)
        left,right=bisect_left(xs,-n//2),bisect_left(xs,n//2)
        assert right-left==c==total
        rho=[sum(cv[abs(x-y)] for y in xs[left:right]) for x in xs]
        sigma=sqrt(sum(rho[left:right]))
        assert isclose(sd,sigma,rel_tol=1e-7)
        z=(cut+.5-c*v)/sigma
        assert isclose(frac,.5*erfc(-z/sqrt(2)),rel_tol=1e-7)
        for row in top:
            g=int(row['gap'])
            assert int(row['eligible_strata'])==counts[g]
            placements=0
            value=0.
            for a in range(mid-round(k/v)):
                y=xs[a]+g
                b=bisect_left(xs,y)
                if b>=len(xs) or xs[b]!=y or b<mid+round(k/v):continue
                placements+=1
                shift=(slope*sum(rho[a+1:b])-(rho[a]+rho[b])/v)/sigma
                retain=.5*erfc(-(z+round(shift,2))/sqrt(2))
                value+=retain*sum(w*w*(1-w)**(b-a-1) for w in chance[:counts[g]])/32
            assert placements==int(row['placements'])
            assert isclose(value,float(row['mass']),rel_tol=1e-5)
            assert isclose(value/sel,float(row['share']),rel_tol=1e-5)
            tested+=placements
    print(p,'eight rows, 96 target scores and',tested,'endpoint placements verified')
