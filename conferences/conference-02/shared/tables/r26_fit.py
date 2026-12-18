"""Ordinary giant energies after a weighted quadratic fit. --red increases the energy."""
from pathlib import Path
from r24_middle import Q,shapes,factorial
import json,sys
if not __debug__:raise RuntimeError
def rat(q):return dict(num=q.numerator,den=q.denominator)
data=json.loads(Path(__file__).with_name("r26_defect.json").read_text())
def get(k):
    x=data[k]
    return Q(x["num"],x["den"])
cells=[]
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
        leverage=1-k+sum(low[j] for j in masks if j.bit_count()==2)
        assert leverage==sum(E[j]*(j.bit_count()-1)*(j.bit_count()-2)//2 for j in masks)
        rank=max(j.bit_count() for j in masks if E[j])
        cells.append([k,index,leverage,rank])
        if k==6 and index==1:
            assert A==[23,25,44,46,47,70] and rank==3 and sum(A)==255
            assert min(A)*15>sum(A)
            assert all(15*sum(x for i,x in enumerate(A) if j>>i&1)<7*sum(A) or
                       15*sum(x for i,x in enumerate(A) if j>>i&1)>8*sum(A) for j in masks)
            assert 2*Q(sum(x*y for x,y in zip(A,K)),sum(A))-g==-Q(142,255)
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
assert len(cells)==18 and min(z for k,i,z,r in cells)==8
maxima={k:max(z for j,i,z,r in cells if k==j) for k in (6,8,10)}
assert maxima=={6:10,8:21,10:36}
root=Path(__file__).parent
c=json.loads((root/"cb25_centroid.json").read_text())
ref=json.loads((root/"r26_chorus_reference.json").read_text())["rationals"]["negative"]
N=Q(ref["num"],ref["den"])
slope=10*N+sum(Q(row[4],10**12)*(maxima[row[0]]-10) for row in c["rows"] if row[0] in (8,10))
cost=sum(x*x for x in C[3:])
cap=Q(3949,100000)
assert cost<cap**2<Q(1,625)
room=get("margin")-get("gap")
assert get("gap")**2>get("energy")*get("N2")
energy=Q(6764 if '--red' in sys.argv else 6763,10**8)
assert cap**2*energy<room**2<cap**2*Q(6764,10**8),'quadratic energy threshold fails'
delta=Q(87 if '--red-drift' in sys.argv else 86,1000)
small=Q(169,10**7)
assert room>delta*slope and (room-delta*slope)**2>cap**2*small>(room-Q(87,1000)*slope)**2,'quadratic drift fails'
print(json.dumps(dict(scope="Half census with o(n) loss, odd permutation grids, prime-free C126 escape. Original balanced energy <=.001740.",
   fields=["k","ordered_cell","slope","highest_nonzero_order"],cells=cells,
   norm_parts=list(map(rat,C[3:7])),squared_norm=rat(cost),norm_upper=rat(cap),
   room=rat(room),energy=rat(energy),slack=rat(room**2-cap**2*energy),
   slope_upper=rat(slope),anchor_energy=rat(small),drift=rat(delta),
   anchor_slack=rat((room-delta*slope)**2-cap**2*small)),indent=2))
