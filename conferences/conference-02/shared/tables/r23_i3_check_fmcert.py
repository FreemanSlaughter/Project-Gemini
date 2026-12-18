# Standalone replay (stdlib only) of fmcert_n*_M*.json: recompute the discretised (6.2) rows,
# the residual r = c - A^T y, and the bound b.y + M*sum_{i != prime} min(r_i,0); compare with a claimed V.
import sys, json
from fractions import Fraction as Fr
from math import factorial
from collections import Counter
d=json.load(open(sys.argv[1])); claim=Fr(sys.argv[2])
n=d["n"]; M=Fr(d["M"]); h=n//2
def parts(t,mx):
    if t==0: yield (); return
    for p in range(min(t,mx),0,-1):
        for r in parts(t-p,p): yield (p,)+r
L=list(parts(n,n)); Li={l:i for i,l in enumerate(L)}
pref=[tuple(b) for b in d["prefixes"]]
assert pref==[b for sm in range(d["prefix_max_sum"]+1) for b in parts(sm,sm if sm else 1)]
y=[Fr(v) for v in d["y"]]
r=[Fr(0)]*len(L)
for u in range(1,h+1): r[Li[(n-u,u)]]=Fr(1,n-u)
by=Fr(0)
for b,yb in zip(pref,y):
    if not yb: continue
    for C in parts(n-sum(b),n):
        w=Fr(1)
        for c,k in Counter(C).items(): w/=(c**k)*factorial(k)
        r[Li[tuple(sorted(b+C,reverse=True))]]-=yb*w; by+=yb*w
P=Li[(n,)]
bound=by+M*sum(min(r[j],0) for j in range(len(L)) if j!=P)
L2=Fr(6931471808,10**10)
assert bound==Fr(d["lower_bound_log2_times_V"])
print("n=%d M=%s bound/log2 >= %.7f ; claim %s holds: %s"%(n,M,float(bound/L2),claim,bound>claim*L2))
