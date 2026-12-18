import sys,types,numpy as np,scipy.sparse as sp
from scipy.sparse.linalg import lsqr
n=int(sys.argv[1]); tol=float(sys.argv[2])
sys.argv=['primal_ub_v2.py']
m=types.ModuleType('m'); m.__file__='primal_ub_v2.py'
exec(compile(open('primal_ub_v2.py').read(),'primal_ub_v2.py','exec'),m.__dict__)
h,L,Li,B,rows,rhs,c=m.system(n); M=8; P=Li[(n,)]
R=[];C=[];V=[]
for i,d in enumerate(rows):
    for j,v in d.items(): R.append(i);C.append(j);V.append(float(v))
A=sp.csc_matrix((V,(R,C)),shape=(len(B),len(L))); b=np.array([float(v) for v in rhs])
cc=np.zeros(len(L))
for j,v in c.items(): cc[j]=float(v)
xt=np.load(f'xt{n}.npy')
xs=xt.copy(); xs[xs<tol]=0; xs[xs>M-tol]=M; xs[P]=0
F=np.where((xs>0)&(xs<M))[0]; print("free",len(F),"rows",len(B))
r=b-A@xs; print("resid before",abs(r).max())
for it in range(3):
    d=lsqr(A[:,F],r,atol=1e-15,btol=1e-15,iter_lim=20000)[0]
    xs[F]+=d; r=b-A@xs; print("it",it,"resid",abs(r).max(),"free range",xs[F].min(),xs[F].max())
np.save(f'xp{n}.npy',xs); print("V float",cc@xs/0.6931471805599453)
