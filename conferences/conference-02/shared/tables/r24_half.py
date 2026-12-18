"""Integer interval recurrence and exact grid comparison. Run beside r24_half.json and r23_caustic_c7_certs.json."""
from fractions import Fraction as F
from math import factorial,prod
from collections import Counter
from pathlib import Path
import json,sys

def c(k): return (2**(k-1)-2-2*(k%2))//3 + int(k==1)
def q(x): return dict(num=x.numerator,den=x.denominator)
def continuous():
    h=20000
    scale=10**14
    points=[6*h,7*h,8*h,8686*h//1000,8687*h//1000,9*h]
    end=max(points)
    rows={j:dict(t=q(F(j,h)),bounds=[]) for j in points}
    lo=[scale]*(end+1)
    hi=lo[:]
    for k in range(2,10):
        L=[0]*(end+1)
        U=L[:]
        for j in range(k*h+1,end+1):
            # Integrate b_(k-1)(u)/u over [(j-h-1)/h,(j-h)/h].
            i=j-h
            L[j]=L[j-1]+lo[i-1]//i
            U[j]=U[j-1]+(hi[i]+i-2)//(i-1)
        for j in points:
            rows[j]['bounds'].append([k,c(k),L[j],U[j]])
        lo,hi=L,U
    for j,row in rows.items():
        row['floor_lo']=scale-sum(w*u for k,w,l,u in row['bounds'])
        row['floor_hi']=scale-sum(w*l for k,w,l,u in row['bounds'])
        print(j, row['floor_lo'],row['floor_hi'])
    assert rows[6*h]['floor_lo']>846*scale//1000 and rows[8*h]['floor_lo']>288*scale//1000
    assert rows[points[3]]['floor_lo']>0>rows[points[4]]['floor_hi']
    return dict(mesh=h,scale=scale,rows=list(rows.values()))

def partitions(n,top):
    if n==0: yield ()
    for i in range(4,min(n,top)+1):
        for p in partitions(n-i,i): yield (i,)+p
def grid():
    data=json.loads(Path(__file__).with_name('r23_caustic_c7_certs.json').read_text())
    f={tuple(L):F(*a) for L,a in zip(data['c7a_nonprime_parts'],data['c7a_f'])}
    f[(24,)]=F(-1)
    assert set(f)==set(partitions(24,24))
    totals=Counter()
    delta=Counter()
    odd=F()
    for p,x in f.items():
        w=F(24,prod(d**r*factorial(r) for d,r in Counter(p).items()))
        k=len(p)
        totals[k]+=w
        assert x>=-1
        odd+=w*x*(k%2)
        for mask in range(1<<k):
            prefix=tuple(d for i,d in enumerate(p) if (mask>>i)&1)
            if sum(prefix)<=12: delta[prefix]+=w*x
    assert len(delta)==20 and all(v==0 for v in delta.values())
    floor=1-sum(c(k)*v for k,v in totals.items())
    assert floor>0 and floor+F(2,3)*odd<=0
    print('grid',floor,float(floor),'odd discrepancy',float(odd))
    return dict(n=24,min_part=4,prime_units_by_length=[q(totals[k]) for k in range(1,7)],
                floor=q(floor),red_c7a_odd_delta=q(odd),red_c7a_adjusted_floor=q(floor+F(2,3)*odd))
r=dict(coefficients=[c(k) for k in range(1,10)],continuum=continuous(),grid=grid())
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv: path.write_text(json.dumps(r,indent=2)+'\n')
assert json.loads(path.read_text())==r
