"""Squared operator bound in ordinary giant measure. Use --red to overstate energy."""
from pathlib import Path
from r24_middle import Q,shapes,factorial
import json,sys
if not __debug__:raise RuntimeError
def rat(q):return dict(num=q.numerator,den=q.denominator)
data=json.loads(Path(__file__).with_name("r26_defect.json").read_text())
def get(k):
    x=data[k]
    return Q(x["num"],x["den"])
def rows(k):
    for index,(V,F,_) in enumerate(shapes(k,15)):
        A=list(map(sum,zip(*V)))
        masks=range(1<<k)
        E=[int(15*sum(x for i,x in enumerate(A) if j>>i&1)<7*sum(A)) for j in masks]
        g=sum((-1)**j.bit_count()*E[j] for j in masks)
        K=[sum((-1)**j.bit_count()*E[j] for j in masks if j>>i&1) for i in range(k)]
        if min(2*Q(sum(x*y for x,y in zip(v,K)),sum(v))-g for v in V)>=0: continue
        assert all(15*max(v)<=6*sum(v) for v in V)
        low=E.copy()
        for i in range(k):
            for j in masks:
                if not j>>i&1:E[j]-=E[j|(1<<i)]
        assert E[0]==0 and sum(E)==1
        assert all(sum(E[j] for j in masks if j&m==m)==low[m] for m in masks if m.bit_count()<=2)
        yield index,[sum(E[j]**2 for j in masks if j.bit_count()==t) for t in range(k+1)]
L=Q(9,5)
assert sum(L**j/factorial(j) for j in range(7))>6
table={}
for k in (6,8,10):
    mass=dict(data['rows'][str(k)])
    coeff=dict(rows(k))
    assert mass.keys()==coeff.keys()
    table[k]=[Q(sum(mass[i]*coeff[i][t] for i in mass),10**12) for t in range(k+1)]
def contribution(t,k):
    return L**(k-t-1)/factorial(k-t-1)*table[k][t] if k>t else Q(0)
def upper_root(q):
    from math import isqrt
    if q==0:return Q(0)
    return Q(1+isqrt(q.numerator*10**18//q.denominator),10**9)
C=[sum(upper_root(contribution(t,k)) for k in table) for t in range(10)]
cost=sum(x*x for x in C[2:])
cap=Q(7373,100000)
assert cost<cap**2<Q(1,100)
gap=get("margin")-get("gap")
assert get('gap')**2>get("energy")*get("N2")
energy=Q(1941 if '--red' in sys.argv else 1940,10**8)
assert cap**2*energy<gap**2<cap**2*Q(1941,10**8),'native giant energy gate fails'
print(json.dumps(dict(scope="Ordinary giant L2, singleton fitted, no padding, exact half prefix up to o(n), prime-free escape at C126",
    log6_upper=rat(L),squared_cell_weights={k:list(map(rat,v)) for k,v in table.items()},
    norm_parts=list(map(rat,C)),squared_norm_bound=rat(cost),norm_upper=rat(cap),
    residual_price=rat(get("N2")),residual_energy=rat(get("energy")),
    giant_allowance=rat(gap),giant_energy=rat(energy),
    slack=rat(gap**2-cap**2*energy),red_slack=rat(gap**2-cap**2*Q(1941,10**8))),indent=2))
