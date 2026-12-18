"""Finite checks for the span 70 selection argument."""
from fractions import Fraction as F
import sys,json
P=[2,3,5,7,11,13,17,19,23,29,31]
def pat(D):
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
def overlaps(D):
    t=pat(D)
    tab={}
    for a in t:
        for b in t:
            for off in a[1:]:
                c=set(a)|{off+x for x in b}
                p=next((p for p in P if len({x%p for x in c})==p),0)
                tab[p]=tab.get(p,0)+1
    return t,tab
def logbr(x):
    s=(x-1)/(x+1)
    v=sum(2*s**j/j for j in range(1,24,2))
    return v,v+2*s**25/(25*(1-s*s))
def rat(x):return dict(num=str(x.numerator),den=str(x.denominator))
l,u=logbr(F(2))
a=F(16,15)*4*u
b=F(17,16)*(4*u+logbr(F(17,16))[1])
eps=F(1,100)
assert a<F(74,25) and b<F(30103,10000)
assert l>F(693,1000)
save=2-F(74,25)*F(307,1000)
normal=(1+eps)*(1+F(74,25))
bad=F(30103,10000)-eps*save
assert normal<4 and bad<3
t,tab=overlaps(70)
assert len(t)==2 and not tab.get(0) and sum(tab.values())==68
r,red=overlaps(72)
assert red[0]==4
if '--red' in sys.argv:assert not red[0],"at span 72 there are overlapping cliques"
print(json.dumps(dict(patterns=t,obstruction_counts=tab,red_overlaps=red[0],
    rational={k:rat(x) for k,x in dict(log2_lower=l,M16_upper=a,M17_upper=b,eps=eps,
    rebate=save,ordinary=normal,adjusted=bad).items()}),indent=2))
