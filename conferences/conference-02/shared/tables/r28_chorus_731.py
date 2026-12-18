"""Ten merger duals, rational interval bounds and a .731 tiny-lift test."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json,sys
assert __debug__
root=Path(__file__).resolve().parent
base=root if (root/'r24_middle.py').exists() else root/'../../../shared/tables'
sys.path.insert(0,str(base))
from r24_middle import shapes
def read(q):return Q(q['num'],q['den'])
def rat(q):return dict(num=q.numerator,den=q.denominator)
def load(name):return json.loads((base/(name+'.json')).read_text())
def log(x):
    if x<1:
        l,h=log(1/x)
        return -h,-l
    y=(x-1)/(x+1)
    l=2*sum(y**j/j for j in range(1,50,2))
    return l,l+2*y**51/(51*(1-y*y))
a=Q(231,1000);e=Q(64274,10**6);p=Q(291,1000)
q=Q(85922,10**6);u=Q(461379,10**6);b=e+Q(1,2)
assert e<q<p*(a+e)
slope=2*b/(1+2*u)-2*a/(1-u*u)
L=a*log((1-u)/(1+u))[1]+b*log(1+2*u)[1]+abs(slope)
G=e*log(2*q/e)[0]+(q-e)*log(q/(q-e))[0]+b*log(b/(b-e))[0]-(a+e)*log((a+e)/a)[1]+e*log((b-e)/a)[0]
print('rate millionths',L*10**6//1,G*10**6//1)
assert L<Q(138335,10**6)<Q(138430,10**6)<G
if '--red-rate' in sys.argv:assert q<p*(a+e-Q(1,1000)),'same q fails at .730'
def subsets(S):
    for k in range(len(S)+1):yield from combinations(S,k)
def partitions(n):
    if n==0:
        yield ()
        return
    for h in partitions(n-1):
        v=1<<(n-1)
        yield h+(v,)
        for i in range(len(h)):yield h[:i]+(h[i]+v,)+h[i+1:]
parts=list(partitions(6))
assert len(set(parts))==203 and parts[0]==(1,2,4,8,16,32)
def dual(low,d):
    # The order of disjoint masks is by their least bit.
    V=sorted({S for h in parts for S in subsets(h) if sum(S) in low})
    assert V[0]==()
    terms=[(S,B) for S in V for B in subsets(S)]
    c=read(d['base'])
    def add(h,t,r):
        for S in subsets(h):
            if sum(S) in low:r[S]+=t*(-2)**len(S)
    left=dict.fromkeys(V,Q(0));left[()]=c
    for j,w in d['mergers']:
        t=read(w)
        assert t>=0
        if '--red' in sys.argv:t=Q(0)
        add(parts[j],t*(-1)**(len(parts[j])+1),left)
        c+=t
    A=read(d['a']);B=read(d['b'])
    assert min(A,B)>0
    x=1-2*p
    def R(z):return 1-A*z+B*z**4
    # Lower bound from tangent at a bracketed minimum, upper by convexity.
    l=x;h=Q(1)
    for _ in range(32):
        mid=(l+h)/2
        if 4*B*mid**3<A:l=mid
        else:h=mid
    lo=R(l)+min(Q(0),(4*B*l**3-A)*(h-l))
    hi=max(R(x),R(1))
    # If the minimizer lies outside, the nearest endpoint itself is exact.
    if 4*B<=A:lo=R(1)
    if 4*B*x**3>=A:lo=R(x)
    assert lo<hi
    errors=[]
    for rho,cert in zip((lo,hi),d['atoms'],strict=True):
        r=left.copy()
        add(parts[0],-rho,r)
        for j,w in cert:
            t=read(w)
            assert t>=0
            S,M=terms[j]
            for T in subsets(S):
                if set(M)<=set(T):r[T]-=t*(-1)**(len(T)-len(M))
        errors.append(sum(max(0,-v) for v in r.values()))
    return c+A+B-1+max(errors)
path=Path(__file__).with_suffix('.json')
doc=json.loads(path.read_text())
ref=load('r26_chorus_reference')['rationals']
def units(k):
    f=-10**12*read(ref['six'+k]);assert f.denominator==1
    return int(f)
rem=units('_signs_lo')
caps={};weights={}
for i,(V,_,_) in enumerate(shapes(6,15)):
    def mass(v,j):return sum(x for k,x in enumerate(v) if j>>k&1)
    v=list(map(sum,zip(*V)))
    low={j for j in range(64) if 15*mass(v,j)<7*sum(v)}
    assert len(low)==32
    assert all(15*mass(w,j)<=7*sum(w) for w in V for j in low)
    def K(w):return sum((-1)**j.bit_count()*(2*mass(w,j)-sum(w)) for j in low)
    if min(map(K,V))>=0:continue
    cap=dual(low,doc['cells'][str(i)])
    caps[i]=-((-cap*10**6)//1)
    assert caps[i]>0
    if i not in (8,9):
        assert max(map(K,V))<=0
        weights[i]=units(str(i)+'_lo')
        rem-=units(str(i)+'_hi')
assert set(caps)=={0,1,2,3,4,5,8,9,10,11}
assert rem>0
weights[9]=rem;caps[9]=max(caps[8],caps[9])
tails=load('r26_giant')
assert [next(r[4] for r in load('cb25_centroid')['rows'] if r[0]==k) for k in (8,10)]==[1414,1]
assert [max(row[1] for row in tails['rows'][str(k)]) for k in (8,10)]==[351,2561]
numerator=sum(w*caps[i] for i,w in weights.items())
bound=(numerator+999999)//10**6+498875
margin=read(tails['margin'])
print(caps,weights,numerator,bound,margin)
assert Q(bound,10**12)<margin==Q(737206463,10**12),'fails weighted price'
result=dict(caps_millionths={str(i):v for i,v in caps.items()},weights_trillionths={str(i):v for i,v in weights.items()},
            price=rat(Q(bound,10**12)),rate=list(map(rat,[a,e,p,q,u])))
if '--make' in sys.argv:
    doc['result']=result
    for d in doc['cells'].values():d.pop('ends',None)
    path.write_text(json.dumps(doc,separators=(',',':'))+'\n')
assert result==doc['result']
