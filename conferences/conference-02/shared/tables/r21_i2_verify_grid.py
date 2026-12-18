"""Independent aggregate checker for odd all-rows half-level grid duals. Python standard library."""
from math import comb
from collections import Counter
from fractions import Fraction as F
import sys,json
assert __debug__
obj=json.load(open(sys.argv[1]))
n=obj['n']
assert type(n)==int and n>=3 and n%2
h=n//2
c=Counter()
pos=F(0)
for row in obj['rows']:
    p=row['list'];kind=row['kind'];y=F(row['y'])
    assert p and all(type(j)==int and 1<=j<=h for j in p)
    assert (kind=='U' and sum(p)<=h) or (kind=='B' and sum(p)==n)
    pos+=max(0,y)
    table={():1}
    for j,b in sorted(Counter(p).items()):
        table={q+(j,)*m:w*comb(b,m) for q,w in table.items() for m in range(min(b,(h-sum(q))//j)+1)}
    for q,w in table.items():
        if q:c[q]+=w*y
total=F(0)
for j in range(1,h+1):
    w=F(4,n-j)
    c[j,]-=w;total+=w
assert not any(c.values())
mass=total-pos
assert total==F(obj['tot']) and mass==F(obj['mass_lower']) and mass>0
L=sum(F(2,j*3**j) for j in range(1,41,2))+F(9,4*41*3**41)
floor=mass/(2*L)
print('n',n,'rows',len(obj['rows']),'types',len(c),'lower in billionths',int(floor*10**9))
