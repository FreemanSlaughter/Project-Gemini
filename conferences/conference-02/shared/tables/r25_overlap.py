"""Reproduce the two-window certificate in Paper 02 using integer arithmetic."""
from fractions import Fraction as F
import sys, json
if not __debug__: raise RuntimeError("enable assertions")

def rat(x): return dict(num=str(x.numerator), den=str(x.denominator))

# d times the row integral on a unit triangle. Endpoints carry half weight.
d,n,Q=17,384,10**16
w=[(Q*d+2*(2*n+(d-2)*j)-1)//(2*(2*n+(d-2)*j)) for j in range(n+1)]
def rows(f):
    diff=[0]+[f[i]-f[i+1] for i in reversed(range(n))]+[0]
    for i,x in enumerate(f):
        edge=Q*max(diff[i],diff[i+1])
        v=sum((x+f[j])*w[i+j] for j in range(n-i+1))*2
        v-=(x+f[0])*w[i]+(x+f[n-i])*w[n]
        yield 8*n*v+edge

f=[Q]*(n+1)
for _ in range(95):
    z=list(rows(f))
    f=[(Q*y+z[0]//2)//z[0] for y in z]
assert f[-1]>0 and all(a>b for a,b in zip(f,f[1:]))
mx=max(F(y,8*n*Q*x) for x,y in zip(f,rows(f)))
B=F(30077,10000)
assert mx<B

def logbr(x):
    s=(x-1)/(x+1)
    lo=sum(2*s**j/j for j in range(1,24,2))
    return lo,lo+2*s**25/(25*(1-s*s))
l,u=logbr(F(2))
C=F(2281,1000)
log23=4*u+logbr(F(23,16))[1]
assert 16*log23/22<C and 7*log23/22<1
assert 3*l>F(2079,1000) and 16*4*u/15<F(296,100)
rebate=14-C*(7-F(2079,1000))
assert rebate>F(277,100)
a,b=F(28,10000),F(7,1000)
one=(1+B)-a*F(277,100)
two=(1+a)*(1+B)-b*F(277,100)
normal=F(101,100)*F(396,100)
assert max(one,two,normal)<4 and a+b<F(1,100)

P=[2,3,5,7,11,13,17,19,23,29,31,37]
def admissible(c):
    return all(len({x%p for x in c})<p for p in P if p<=len(c))
def windows(D):
    got=set()
    def visit(t,j):
        if len(t)<18:return
        if j==len(P) or P[j]>len(t):
            assert len(t)==18
            got.add(tuple(t))
            return
        p=P[j]
        if len({x%p for x in t})<p:visit(t,j+1)
        else:
            for r in range(1,p):
                visit([x for x in t if x%p!=r],j+1)
    visit(list(range(D+1)),0)
    return sorted(got)
def check(D):
    pats=windows(D)
    pairs=[]
    for t in pats:
        for u in pats:
            for k,off in enumerate(t[1:],1):
                c=sorted(set(t)|{off+x for x in u})
                if admissible(c):
                    pairs.append((k,off,c))
    return pats,pairs
patterns,pairs=check(72)
assert len(patterns)==14 and len(pairs)==4
assert all(k==1 and off in (4,6) for k,off,c in pairs)
# Hence no chain of three starts. Outer two would also overlap.
red=next(c for k,off,c in check(74)[1] if
         sum(sum(x<=y<=x+74 for y in c)==18 for x in c)>=3)
assert admissible(red)
if '--red' in sys.argv:
    assert sum(sum(x<=y<=x+74 for y in red)==18 for x in red)<3, 'three exceptional starts at span 74'
print(json.dumps(dict(grid=n,scale=Q,nodal=f,patterns=patterns,overlaps=pairs,
    red74=red,rationals={k:rat(x) for k,x in dict(row_max=mx,M17_upper=B,
    log23_upper=log23,C17_upper=C,rebate=rebate,first=a,second=b,
    one=one,two=two,normal=normal).items()}),indent=2))
