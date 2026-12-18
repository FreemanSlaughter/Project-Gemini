"""Checks of nested spherical operators for the weighted cycle score."""
from fractions import Fraction as Q
from itertools import product
from math import prod
import json,sys

def rat(q):return dict(num=q.numerator,den=q.denominator)
def grams(a,b):
    # sphere S^J in J+1 variables, normalized even moments
    c=[x+y for x,y in zip(a,b)]
    return Q(prod(prod(range(1,2*k,2)) for k in c),
             prod(len(a)+1+2*j for j in range(sum(c))))
def image(a,i,wrong=False):
    K=sum(a[i:])
    out={a:2*K*(2*K+len(a)-i-1+int(wrong))}
    for j in range(i,len(a)):
        if not a[j]:continue
        b=list(a)
        b[j]-=1
        s=2*a[j]*(2*a[j]-1)
        out[tuple(b)]=-s
        for h in range(i):
            c=b.copy()
            c[h]+=1
            out[tuple(c)]=s
    return out
def gram_check(J,d,wrong=False):
    A=[a for a in product(*(range(d//k+1) for k in range(1,J+1)))
       if sum(i*k for i,k in enumerate(a,1))<=d]
    A.sort(key=lambda a:sum(i*k for i,k in enumerate(a,1)))
    G={(a,b):grams(a,b) for a in A for b in A}
    for i in range(J):
        cols={a:image(a,i,wrong) for a in A}
        for a in A:
            assert all(b==a or A.index(b)<A.index(a) for b in cols[a])
            for b in A:
                assert sum(x*G[k,b] for k,x in cols[a].items())==sum(x*G[a,k] for k,x in cols[b].items()),'sphere Gram symmetry fails'
    return dict(J=J,d=d,dimension=len(A),checks=J*len(A)**2)
rows=[gram_check(j,9) for j in (2,3,4,5)]
# For 0<=t<=1, sinc(t)<=1-19 t^2 /120.
loss=2*Q(19,120)-Q(19,120)**2
assert loss>Q(1,4)
assert 1-2/Q(8,3)==Q(1,4)
assert Q(36,16)>2
if '--red' in sys.argv:gram_check(2,1,True)
print(json.dumps(dict(tier="Finite rational operator and tail checks only",framework="Weighted cycle polynomial limit",
 rows=rows,sinc_loss=rat(loss),tail_surplus=rat(Q(36,16)-2),red="replace J-i by J-i+1 in the spherical eigenvalues"),indent=2))
