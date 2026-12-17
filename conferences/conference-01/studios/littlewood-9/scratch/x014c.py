exec(open('/home/brand/Repos/math/conference/studios/littlewood-9/scratch/x014.py').read().split('worst={}')[0])
from fractions import Fraction
r=None
viol=[]
for A in range(1,19):
  for q in range(1,13):
    for f in range(0,q+2):
      if A==1 and f!=0: continue
      m=max(sum(xB(A,q,f,e) for e in P) for P in parts(A))
      if 3*m > -70*A: viol.append((A,q,f,m))
      v=Fraction(m,A)
      if r is None or v>r[0]: r=(v,A,q,f,m)
print(r, 'violations of -A/3:', viol)
