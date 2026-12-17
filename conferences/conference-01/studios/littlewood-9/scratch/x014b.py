exec(open('/home/brand/Repos/math/conference/studios/littlewood-9/scratch/x014.py').read().split('worst={}')[0])
A,q,f=3,1,0
for P in parts(A):
    print(P,[xB(A,q,f,e) for e in P],sum(xB(A,q,f,e) for e in P))
from fractions import Fraction
r=None
for A in range(1,15):
  for q in range(1,15):
    for f in range(0,q+2):
      if A==1 and f!=0: continue
      m=max(sum(xB(A,q,f,e) for e in P) for P in parts(A))
      v=Fraction(m,A)
      if r is None or v>r[0]: r=(v,A,q,f,m)
print(r)
