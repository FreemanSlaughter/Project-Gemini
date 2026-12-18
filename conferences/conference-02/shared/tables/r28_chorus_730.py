"""Ten merger duals, rational interval bounds and a .730 tiny-lift test."""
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
a=Q(230,1000);e=Q(6482,10**5);p=Q(293585,10**6)
q=Q(865547,10**7);u=Q(463773,10**6);b=e+Q(1,2)
assert e<q<p*(a+e)
slope=2*b/(1+2*u)-2*a/(1-u*u)
L=a*log((1-u)/(1+u))[1]+b*log(1+2*u)[1]+abs(slope)
G=e*log(2*q/e)[0]+(q-e)*log(q/(q-e))[0]+b*log(b/(b-e))[0]-(a+e)*log((a+e)/a)[1]+e*log((b-e)/a)[0]
print('rate billionths',L*10**9//1,G*10**9//1)
assert L<Q(139693,10**6)<Q(1396935,10**7)<G
if '--red-rate' in sys.argv:assert q<p*(a+e-Q(1,1000)),'same q fails at .729'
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
from itertools import permutations
from math import ceil
from bisect import bisect_right
def envelope(low,d):
    V=sorted({S for h in parts for S in subsets(h) if sum(S) in low})
    terms=[(S,B) for S in V for B in subsets(S)]
    group=[]
    for p0 in permutations(range(6)):
        f={s:sum(1<<p0[j] for j in range(6) if s>>j&1) for s in low}
        if set(f.values())==low:group.append(f)
    rep={S:min(tuple(sorted((f[s] for s in S),key=lambda k:k&-k)) for f in group) for S in V}
    assert all(rep[S] in V for S in V)
    left=dict.fromkeys(set(rep.values()),Q(0))
    def add(h,t,R):
        for S in subsets(h):
            if sum(S) in low:R[rep[S]]+=t*(-2)**len(S)
    A=read(d['a']);B=read(d['b'])
    assert 0<=A<=2 and 0<=B<=1
    fixed=A+B-1
    for j,w in d['mergers']:
        t=read(w)
        assert t>=0
        add(parts[j],t*(-1)**(len(parts[j])+1),left)
        fixed+=t
    X=[];Y=[]
    for rho,cert in d['nodes']:
        R=left.copy()
        add(parts[0],-read(rho),R)
        for j,w in cert:
            t=read(w)
            assert t>=0
            S,M=terms[j]
            for U in subsets(S):
                if set(M)<=set(U): R[rep[U]]-=t*(-1)**(len(U)-len(M))
        X.append(read(rho))
        Y.append(fixed-R.pop(())+sum(max(0,-v) for v in R.values()))
    assert X[0]==-1 and X[-1]==1 and all(x<y for x,y in zip(X,X[1:]))
    def price(z):
        r=1-A*z+B*z**4
        j=min(len(X)-2,bisect_right(X,r)-1)
        assert X[j]<=r<=X[j+1]
        return Y[j]+(Y[j+1]-Y[j])*(r-X[j])/(X[j+1]-X[j])
    return price
x=1-2*p
assert x==Q(41283,100000)
lo={};hi={};plain={};curves={}
for i,(V,_,_) in enumerate(shapes(6,15)):
    def mass(v,j):return sum(t for k,t in enumerate(v) if j>>k&1)
    v=list(map(sum,zip(*V)))
    low={j for j in range(64) if 15*mass(v,j)<7*sum(v)}
    assert len(low)==32
    assert all(15*mass(w,j)<=7*sum(w) for w in V for j in low)
    def K(w):return sum((-1)**j.bit_count()*(2*mass(w,j)-sum(w)) for j in low)
    if min(map(K,V))>=0:continue
    if i!=9:plain[i]=dual(low,doc['independent'][str(i)])
    if i!=8:curves[i]=envelope(low,doc['shared'][str(i)])
    if i not in (8,9):
        assert max(map(K,V))<=0
        lo[i]=units(str(i)+'_hi')
        hi[i]=units(str(i)+'_lo')
total=units('_signs_lo')
assert set(lo)==set(hi)==set(plain)-{8}==set(curves)-{9}
assert total>sum(hi.values())
def aggregate(C,j):
    assert C[j]>=0
    return total*C[j]+sum(max(lo[i]*(C[i]-C[j]),hi[i]*(C[i]-C[j])) for i in lo)
plain_cost=ceil(aggregate(plain,8))
N=2048
mesh=0
for j in range(N+1):
    z=x+(1-x)*j/N
    C={i:fn(z) for i,fn in curves.items()}
    mesh=max(mesh,ceil(aggregate(C,9)))
error=ceil(total*12*3**6*((1-x)/N)**2/8)
print(plain_cost,mesh,error)
tails=load('r26_giant')
assert [next(r[4] for r in load('cb25_centroid')['rows'] if r[0]==k) for k in (8,10)]==[1414,1]
assert [max(row[1] for row in tails['rows'][str(k)]) for k in (8,10)]==[351,2561]
assert 1-Q(7,5)*x<Q(423,1000)
tail=ceil(Q(423,1000)*(351*1414+2561)+Q(2,5)*1415)
bound=max(plain_cost,mesh+error)+tail
print('tail',tail,'bound',bound)
assert Q(bound,10**12)<read(tails['margin'])==Q(737206463,10**12)
if '--red-tail' in sys.argv:assert mesh+error+498875<737206463,'old tail misses'
result=dict(plain=plain_cost,mesh=mesh,error=error,tail=tail,price=rat(Q(bound,10**12)),rate=list(map(rat,[a,e,p,q,u])))
if '--make' in sys.argv:
    doc['result']=result
    path.write_text(json.dumps(doc,separators=(',',':'))+'\n')
assert result==doc['result']
