exec(open('/home/brand/Repos/math/conference/studios/littlewood-9/scratch/x014.py').read().split('worst={}')[0])
def b1(A,q,f,e):
    z=zF(A,q,e);p=pL(A,q,f,e);rho=(q+e-p)%2;u=max(p,rho);ind=1 if p>0 else 0
    return cL(A,f)-140*e-140*z+70*(u-q-z)-35*ind
viol=[];best=None
for A in range(1,19):
  for q in range(1,13):
    for f in range(0,q+2):
      if A==1 and f!=0: continue
      m=max(sum(b1(A,q,f,e) for e in P) for P in parts(A))
      if m>-35*A: viol.append((A,q,f,m))
      if m==-35*A and best is None: best=(A,q,f)
print(viol, best)
