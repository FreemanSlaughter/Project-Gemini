"""Giant completion interpolation, free-cell amplifications. Use --red to raise tolerance to .0908."""
import sys,json
from pathlib import Path
if not __debug__:raise RuntimeError
from r24_middle import Q,prod,ceil,det,bisect,shapes,tri,combinations,factorial
def cases(k):
 for index,(V,F,_) in enumerate(shapes(k,15)):
    A=list(map(sum,zip(*V)))
    K=[0]*k
    g=0
    low=[]
    for j in range(k+1):
        for J in combinations(range(k),j):
            if 15*sum(A[i] for i in J)<7*sum(A):
                g+=(-1)**j
                low.append(sum(1<<i for i in J))
                for i in J:K[i]+=(-1)**j
    def B(v):
        return 2*Q(sum(x*y for x,y in zip(v,K)),sum(v))-g
    if min(map(B,V))>=0:continue
    # upper Mobius transform
    E=[0]*(1<<k)
    for i in low:E[i]=1
    for i in range(k):
        for j in range(1<<k):
            if not j>>i&1:E[j]-=E[j|(1<<i)]
    assert sum(E)==1
    yield index,sum(map(abs,E)),max(map(B,V))<=0

def rat(q):return dict(num=q.numerator,den=q.denominator)
root=Path(__file__).parent
def load(f):return json.loads((root/f).read_text())
A=load("r26_chorus_reference.json")["rationals"]
def get(name):
 x=A[name]
 return Q(x['num'],x['den'])
rows={k:list(cases(k)) for k in (6,8,10)}
assert [len(x) for x in rows.values()]==[10,5,3]
xi=35*(-get("six_signs_lo"))
for i,c,negative in rows[6]:
    if c>35:
        assert negative
        xi+=(c-35)*(-get(f"six{i}_lo"))
for k in (8,10):
    mass=next(r[4] for r in load("cb25_centroid.json")["rows"] if r[0]==k)
    xi+=Q(mass,10**12)*max(c for _,c,_ in rows[k])
margin=Q(14,100)-Q(40020915,10**9)-get("positive")-get("negative")
delta=Q(908,10000) if "--red" in sys.argv else Q(9079,100000)
assert xi==Q(8119258550,10**12)
assert xi*delta<margin<xi*Q(908,10000),'giant tolerance fails'
print(json.dumps(dict(scope="nonnegative low parity expansion on odd grids; paired giant discrepancy on low lists",
    fields=["ordered_cell","amplification","nonpositive_throughout"],rows=rows,
    Xi=rat(xi),margin=rat(margin),delta=rat(delta),slack=rat(margin-xi*delta)),indent=2))
