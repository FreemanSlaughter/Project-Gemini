import itertools
def zF(A,q,e): return max(1 if e==A else 0,(e-max(A-q,min(e,A-e))+1)//2)
def pL(A,q,f,e): return max(q+1-f-A+e-2*zF(A,q,e),0)
def cL(A,f): return 70+35*(A%2) if f==0 else 70*(2-f)
def xB(A,q,f,e):
    z=zF(A,q,e);p=pL(A,q,f,e);rho=(q+e-p)%2;u=max(p,rho);ind=1 if p>0 else 0
    return cL(A,f)-140*e-140*z+max(70*(u-q-z)-35*ind,max(-70*q,-35*q-140*p-140*z))
def parts(A):
    for e in itertools.product(range(A+1),repeat=3):
        e4=A-sum(e)
        if e4>=0: yield e+(e4,)
worst={}
bad=[]
for A in range(1,15):
  for q in range(1,15):
    for f in range(0,q+2):
      if A==1 and f!=0: continue
      m=max(sum(xB(A,q,f,e) for e in P) for P in parts(A))
      if m> -35*A: bad.append((A,q,f,m))
      worst[(A,q,f)]=m
print(len(bad),bad[:15])
print(worst[(1,1,0)],worst[(2,1,0)],worst[(3,1,0)])
