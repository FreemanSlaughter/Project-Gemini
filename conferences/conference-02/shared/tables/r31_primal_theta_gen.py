import sys,types,numpy as np
n=int(sys.argv[1]); xtf=sys.argv[2]; x0f=sys.argv[3]
sys.argv=['primal_ub_v2.py']
m=types.ModuleType('m'); m.__file__='primal_ub_v2.py'
exec(compile(open('primal_ub_v2.py').read(),'primal_ub_v2.py','exec'),m.__dict__)
h,L,Li,B,rows,rhs,c=m.system(n); M=8; P=Li[(n,)]
cc=np.zeros(len(L))
for j,v in c.items(): cc[j]=float(v)
basis=[Li[(n-h,h)] if bb==() else Li[tuple(sorted(bb+(n-sum(bb),),reverse=True))] for bb in B]
order=sorted(range(len(B)),key=lambda i:-sum(B[i]))
frows=[{j:float(v) for j,v in d.items()} for d in rows]; frhs=[float(v) for v in rhs]
def proj(x):
    y=np.clip(x,1e-9,M-1e-9); y[P]=0
    for i in order:
        piv=basis[i]; y[piv]=(frhs[i]-sum(v*y[j] for j,v in frows[i].items() if j!=piv))/frows[i][piv]
    return y
xt=np.load(xtf); x0=np.load(x0f); pt=proj(xt); p0=proj(x0); bi=basis
th=max([(1e-12-pt[k])/(p0[k]-pt[k]) for k in bi if pt[k]<1e-12]+[(pt[k]-(M-1e-12))/(pt[k]-p0[k]) for k in bi if pt[k]>M-1e-12]+[0])
th=1.2*th+1e-9; pm=(1-th)*pt+th*p0
print(f"worst pivot {min(pt[k] for k in bi):.3e}; theta={th:.4e}; predicted V<= {cc@pm/0.6931471:.7f}")
open(f"theta_p{n}.txt","w").write(repr(th))
