import sys,types,time,json,numpy as np,scipy.sparse as sp
from scipy.optimize import linprog
from fractions import Fraction as Fr
n=int(sys.argv[1]); T0s=[float(t) for t in sys.argv[2].split(',')]; opt=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
sys.argv=['primal_ub_v2.py']
m=types.ModuleType('m'); m.__file__='primal_ub_v2.py'
exec(compile(open('primal_ub_v2.py').read(),'primal_ub_v2.py','exec'),m.__dict__)
h,L,Li,B,rows,rhs,c=m.system(n); M=8; P=Li[(n,)]
R=[];C=[];V=[]
for i,d in enumerate(rows):
    for j,v in d.items(): R.append(i);C.append(j);V.append(float(v))
A=sp.csr_matrix((V,(R,C)),shape=(len(B),len(L))); b=np.array([float(v) for v in rhs])
cc=np.zeros(len(L))
for j,v in c.items(): cc[j]=float(v)
dr=np.ones(len(B)); dc=np.ones(len(L)); Ak=A.copy()
for _ in range(15):
    rm=np.sqrt(abs(Ak).max(axis=1).toarray().ravel()); rm[rm==0]=1; Ak=sp.diags(1/rm)@Ak; dr/=rm
    cm=np.sqrt(abs(Ak).max(axis=0).toarray().ravel()); cm[cm==0]=1; Ak=(Ak@sp.diags(1/cm)).tocsr(); dc/=cm
o={'run_crossover':False}; o.update(opt)
ub=M/dc; ub[P]=0
t=time.time(); s=linprog(cc*dc,A_eq=Ak,b_eq=dr*b,bounds=list(zip(np.zeros(len(L)),ub)),method='highs-ipm',options=o)
xt=s.x*dc; print("main",s.status,round(time.time()-t,1),"Vfloat",s.fun/0.6931471805599453,flush=True)
basis=[Li[(n-h,h)] if bb==() else Li[tuple(sorted(bb+(n-sum(bb),),reverse=True))] for bb in B]
bset=set(basis); order=sorted(range(len(B)),key=lambda i:-sum(B[i]))
frows=[{j:float(v) for j,v in d.items()} for d in rows]; frhs=[float(v) for v in rhs]
eps=1e-9
def proj(x):
    y=np.clip(x,eps,M-eps); y[P]=0
    for i in order:
        piv=basis[i]; sacc=frhs[i]-sum(v*y[j] for j,v in frows[i].items() if j!=piv); y[piv]=sacc/frows[i][piv]
    return y
pt=proj(xt); bi=np.array(basis)
print("worst basis pivot of x~:",pt[bi].min(), " max:",pt[bi].max(), "c.p~/log2", cc@pt/0.6931471805599453,flush=True)
np.save(f'xt{n}.npy',xt)
for T0 in T0s:
    lb0=T0/dc; ub0=(M-T0)/dc; lb0[P]=0; ub0[P]=0
    s0=linprog(cc*dc,A_eq=Ak,b_eq=dr*b,bounds=list(zip(lb0,ub0)),method='highs-ipm',options={'run_crossover':False})
    x0=s0.x*dc; p0=proj(x0)
    neg=pt[bi]<1e-12; 
    th=max([(1e-12-pt[k])/(p0[k]-pt[k]) for k in bi if pt[k]<1e-12]+[(pt[k]-(M-1e-12))/(pt[k]-p0[k]) for k in bi if pt[k]>M-1e-12]+[0])
    th=1.2*th+1e-9
    pm=(1-th)*pt+th*p0
    open(f"theta_{n}_{T0}.txt","w").write(repr(th)); print(f"T0={T0}: p0 basis min {p0[bi].min():.3g}; theta={th:.3e}; predicted V<= {cc@pm/0.6931471:.7f}",flush=True)
    np.save(f'x0_{n}_{T0}.npy',x0)
