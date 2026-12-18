"""Cap six by seven-part averaging. Exact arithmetic only."""
from fractions import Fraction as Q
from math import factorial,prod
from itertools import combinations
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
path=Path(__file__).resolve()
sys.path.insert(0,str(path.parent))
from r30_chorus_seven import build,masses,score,read
def rat(x):
    x=Q(x)
    return dict(num=x.numerator,den=x.denominator)
def typ(S):return tuple(sorted(i.bit_count() for i in S))
v=[1]*7
parts,V,rows=build(v)
U=sorted(set(map(typ,V)))
assert U==[(),(1,),(1,1),(1,1,1),(1,2),(2,),(3,)]
T={}
for h,row in zip(parts,rows):
    a=tuple(sum(q for k,q in row.items() if typ(k)==u) for u in U)
    assert T.setdefault(typ(h),a)==a
assert len(T)==15
q=(1,Q(1),Q(29,64),Q(11,128),Q(5,64),Q(5,32),Q(1,16))
values={k:sum(a*b for a,b in zip(row,q)) for k,row in T.items()}
assert min(values.values())>=0
target=(1,1,1,1,1,2)
assert values[target]==Q(9,2)
co={(1,)*7:11,(1,1,1,1,3):28,(1,1,1,2,2):63,(1,1,2,3):28,(1,2,2,2):14,(1,6):28}
if '--red-dual' in sys.argv:co[(1,)*7]-=1
assert [56*x+sum(a*T[k][j] for k,a in co.items()) for j,x in enumerate(T[target])]==[252]+[0]*6,'merger identity'
rays=[(1,1,1,1,1,1,1),(2,2,2,2,2,2,3),(3,7,7,7,7,7,7),(4,4,4,4,4,5,5),
      (5,5,7,7,7,7,7),(6,6,6,6,7,7,7),(17,17,17,21,21,21,21)]
def det(A):
    if len(A)==1:return A[0][0]
    return sum((-1)**i*a*det([r[:i]+r[i+1:] for r in A[1:]]) for i,a in enumerate(A[0]))
assert abs(det(rays))==32
V=Q(32,720*prod(map(sum,rays)))
assert V==Q(1,871895390625)
def W(f):return 3125*(4-12*f)/(f*(1-f)**5*(Q(2,15)-f/5))
prices=[]
for r in rays:
    s=sum(r)
    assert list(r)==sorted(r) and 15*r[0]>=s and 15*sum(r[-3:])<=7*s
    wt=[]
    for i,j in combinations(range(7),2):
        m=r[i]+r[j]
        y=[v for t,v in enumerate(r) if t not in (i,j)]+[m]
        assert m>max(y[:-1]) and score(y)==12*m-4*s
        f=Q(m,s)
        assert Q(2,9)<=f<=Q(1,3)
        wt.append(W(f))
    prices.append(sorted(wt)[:5])
floors=[sum(L)//5 for L in prices]
assert sum(floors)>7*250000
# Coefficients of (9(1+t))^5 P((2+3t)/(9(1+t))) for the second derivative.
def mul(x,y):
    z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):z[i+j]+=a*b
    return z
def power(x,n):
    t=[1]
    for i in range(n):t=mul(t,x)
    return t
def add(*terms):
    z=[0]*max(len(t) for t in terms)
    for t in terms:
        for i,a in enumerate(t):z[i]+=a
    return z
def scale(c,x):return [c*t for t in x]
def diff(x):return [i*x[i] for i in range(1,len(x))]
a=[187500,-562500]
b=mul([0,1],mul(power([1,-1],5),[2,-3]))
def wronsk(a,b):return add(mul(diff(a),b),scale(-1,mul(a,diff(b))))
p=[-4,46,-237,729,-1071,567]
lhs=wronsk(wronsk(a,b),power(b,2))
rhs=scale(-375000,mul(p,mul(power([1,-1],13),[0,1,0])))
# W'' denominator b^4, reduce by x (1-x)^13 (2-3x).
rhs=mul(rhs,[2,-3])
def trim(x):
    while x[-1]==0:x.pop()
    return x
assert trim(lhs)==trim(rhs)
poly=add(*(scale(c,mul(power([2,3],i),power([9,9],5-i))) for i,c in enumerate(p)))
assert min(poly)>0
# Prior prices in units 10^-12.
def load(name):return json.loads(path.with_name(name+'.json').read_text())
six=-10**12*read(load('r26_chorus_reference')['rationals']['six_signs_lo'])
tail=read(load('r28_chorus_oneway')['prices_in_trillionths']['tail'])
assert (six,tail)==(188103549,811778)
def run(z,clip):
    C=1+1/z
    assert 21*(C-Q(9,2))>=5*C
    base=(C-2)*six+tail
    gain=42*V*250000*(C-Q(9,2))*10**12
    if clip:gain*=(C-2)/C
    limit=base-gain
    print('z',z,'clip',clip,'upper',limit,'ceiling',-(-limit//1))
    assert limit<737206463,'insufficient integrated saving'
    return {k:rat(x) for k,x in zip(('z','cap','base','gain','upper'),(z,C,base,gain,limit))}
doc=dict(scope='Nonnegative shared projection. Units 10^-12.',signed=run(Q(199 if '--red' in sys.argv else 200,1000),False),
         clipped=run(Q(200 if '--red-clip' in sys.argv else 201,1000),True),volume=rat(V),floor=floors,
         rows=[dict(shape=list(k),row=list(t),value=rat(values[k]),weight=co.get(k,0)) for k,t in sorted(T.items())],
         vertex_weights=[[rat(x) for x in l]for l in prices],polynomial=poly)
out=path.with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(out.read_text())==doc
print('PASS',floors,poly)
