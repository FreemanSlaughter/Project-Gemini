"""Finite checks for the two branches of the translated-pair argument in Paper 03."""
from fractions import Fraction as F
import json
import sys

word = [7,0,1,13,1,10,12,10,6,3,3,6]
assert len(set(x%3 for x in word))==2 and len(set(x%5 for x in word))==4
R = F(220,3)
d = F(1,6)
assert R-55*d == 77*(1-d)
cross = [1,2,4,5,7]
rows = {}
for j, x in enumerate(word,1):
    a = [0]*8
    for z in word[:j-1]:
        t = abs(x-z)
        a[min(t,15-t)] += 1+(t==0)
    rows[j] = a
    assert max(a)<=2
    assert R-11*d*sum(2-a[i] for i in cross)<=66
reuse=[]
for r in range(2,13):
    J = [9,11,11,12] if r<=7 else [2,2,5,7]
    assert r not in J
    V = sum(j-1-int(j>r) for j in J)
    A = [sum(rows[j][i] for j in J) for i in range(8)]
    b = max(A)
    penalty = sum(b-A[i] for i in cross)
    bound = b*R-22*d*penalty
    assert bound < 12*V
    reuse.append([r,J,V,A,penalty,dict(num=bound.numerator,den=bound.denominator)])
def rational(f):
    return dict(num=f.numerator,den=f.denominator)
def gate(x):
    return max(F(),(x-66)/44)<=min(F(1),(77-x)/22)
assert gate(R) and not gate(F(74))
if '--red' in sys.argv:
    if not gate(F(74)):
        sys.exit('RED: 74 would require d >= 2/11 and d <= 3/22')
print(json.dumps(dict(tier='Elementary finite inequalities',framework='Paper 03 translated-pair extension and twelve-tuple hitting property',
                      rationals={k:rational(x) for k,x in dict(T=R,delta=d,slope=R/2310,red=F(74)).items()},
                      word=word,rows=rows,reuse=reuse),indent=1))
