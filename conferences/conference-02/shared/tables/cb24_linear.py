"""Linear mark on the middle fifteenth. Run with r24_middle.py on the module path."""
from r24_middle import *
import json,sys
def coefficients(V,k):
    A=list(map(sum,zip(*V)));K=[0]*k;g=0
    for r in range(k+1):
        for J in combinations(range(k),r):
            low=15*sum(A[i] for i in J)<7*sum(A)
            for v in V:
                n=15*sum(v[i] for i in J)
                assert n<=7*sum(v) if low else n>=8*sum(v)
            if low:
                g+=(-1)**r
                for i in J: K[i]+=(-1)**r
    assert g==0
    return K
def upper(S,K):
    h=[Q(2*sum(a*b for a,b in zip(v,K)),sum(v)) for v in S]
    return max(0,max(h),-3*min(h))*price(S,15,-1,1)
cost={}
for k in range(4,15,2):
    cost[k]=Q(0)
    for V,F,_ in shapes(k,15):
        K=coefficients(V,k)
        if k==4:print('cell',V,K,file=sys.stderr)
        for T in tri(V,F,k):
            cost[k]+=sum(upper(S,K) for S in bisect(T,8 if k==4 else 3 if k==6 else 0))
    print(k,float(cost[k]),file=sys.stderr)
gap=1-sum(cost.values())
print(float(gap),file=sys.stderr)
assert gap>Q(88181,100000) and gap<Q(88182,100000)
# Verify the odd complement and least-small-factor identities on integer grids.
def parts(n,b):
    if not n:yield ();return
    for j in range(1,min(b,n)+1):
        for v in parts(n-j,j):yield v+(j,)
def terms(x):
    n=sum(x)
    for mask in range(1<<len(x)):
        y=[z for i,z in enumerate(x) if mask>>i&1]
        s=sum(y)
        v=(-1)**len(y)*(2*sum(z for z in y if 15*z>=n)-n)
        yield mask,s,v
cnt=odd=tiny=0
for n in range(6,27):
    for x in parts(n,n):
        if len(x)>8:continue
        cnt+=1
        rows=list(terms(x))
        K=sum(v for mask,s,v in rows if 15*s<7*n)
        if min(x)*15<n:
            tiny+=1
            assert K==sum(v for mask,s,v in rows if not mask&1 and 15*s<7*n<=15*(s+x[0]))
        elif len(x)>=3 and len(x)%2:
            odd+=1
            assert 2*K==-sum(v for mask,s,v in rows if 7*n<=15*s<=8*n)
# A strict lower endpoint in the short strip loses the tie at 7/15.
red=(1,8,8,13)
r=list(terms(red))
a=sum(v for m,s,v in r if 15*s<7*sum(red))
b=sum(v for m,s,v in r if not m&1 and 15*s<7*sum(red)<15*(s+red[0]))
assert a!=b
data=dict(cost={str(k):rat(v) for k,v in cost.items()},gap=rat(gap),outward_billionths={str(k):ceil(10**9*v) for k,v in cost.items()},tested=cnt,odd=odd,tiny=tiny,red=red,correct=a,strict=b)
print(data['outward_billionths'],a,b,cnt,odd,tiny,file=sys.stderr)
print(json.dumps(data,indent=1))
