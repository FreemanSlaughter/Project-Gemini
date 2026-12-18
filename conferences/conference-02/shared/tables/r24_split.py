"""Exact least-factor split with two planted errors. Run beside r24_nine.json."""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import json,sys
root=Path(__file__).parent
nine=json.loads((root/'r24_nine.json').read_text())
score=F(sum(l for l,u in nine['terms']),nine['scale'])
def q(x): return dict(num=x.numerator,den=x.denominator)
limit=F(11,2000)
assert (score-limit)/3>F(1,60000) and (score-F(56,10000))/3<0
# Finite identity stress test. Exponents are integer bin labels, not floating logs.
# Here X=7^9. The synthetic divisor ceiling is 10000. Arbitrary signed E(n).
def factor(n):
    p=2
    out=[]
    while p*p<=n:
        while n%p==0:
            out.append(p)
            n//=p
        p+=1
    return out+([n] if n!=1 else [])
def weight(ps):
    w=F(0)
    for k in range(1,5):
        for c in combinations(sorted(set(p for p in ps if p>7)),k):
            d=1
            for p in c: d*=p
            if d>10000: continue
            if k==3:
                z=[F(p.bit_length(),26) for p in c]
                s=sum(z)
                w+=7-18*s-90*sum(max(0,F(1,6)-x)*(s-F(1,3)-2*x/3) for x in z)
            else: w+=1
    return w
def E(n): return (19*n+7)%31-15
lo,hi=2,16000
A=H=R=J=bad=tie=F(0)
for n in range(lo,hi+1):
    ps=factor(n)
    t=E(n)*(2-weight(ps))
    u=E(n)*(-1)**len(ps)
    A+=t
    H+=u
    if ps[0]>7: R+=t-u
for p in [2,3,5,7]:
    for m in range((lo+p-1)//p,hi//p+1):
        ps=factor(m)
        if ps and ps[0]<p: continue
        t=E(p*m)*(2-weight(ps))
        u=E(p*m)*(-1)**len(ps)
        J+=t+u
        bad+=t-u
        if not ps or ps[0]>p: tie+=t+u
assert A-H-J==R and A-H-bad!=R and A-H-tie!=R
r=dict(reference_lower=q(score),allowance=q(limit),pair_lower=q((score-limit)/3),
       red_pair_lower=q((score-F(56,10000))/3),
       finite={k:q(x) for k,x in zip(['A','H','J','R','red_minus_J','red_strict_J'],[A,H,J,R,bad,tie])})
print(r)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv: path.write_text(json.dumps(r,indent=2)+'\n')
assert json.loads(path.read_text())==r
