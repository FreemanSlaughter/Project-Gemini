import sys, time, json
src=open('r27_depth_cert.py').read()
exec(src.split('if __name__')[0])
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
n=int(sys.argv[1]); M=int(sys.argv[2]); globals()['DEPTH']=int(sys.argv[3]); iters=int(sys.argv[4]); tl=float(sys.argv[5]); meth=sys.argv[6]
t0=time.time()
h=n//2; TOP=h-1
L=list(parts(n,n)); Li={l:i for i,l in enumerate(L)}; N=len(L)
B=[b for sm in range(TOP+1) for b in parts(sm, sm if sm else 1)]
keys={}
for bb in B: keys.setdefault(label(bb),len(keys))
R=[];Cc=[];V=[]; b=np.zeros(len(keys))
for bb in B:
    r=keys[label(bb)]; wb=float(wf(bb)); d={}
    for C in parts(n-sum(bb),n):
        j=Li[tuple(sorted(bb+C,reverse=True))]; d[j]=d.get(j,0.0)+float(wf(C))
    for j,v in d.items(): R.append(r);Cc.append(j);V.append(wb*v)
    b[r]+=wb*sum(d.values())
A=sp.csr_matrix((V,(R,Cc)),shape=(len(keys),N))
c=np.zeros(N)
for u in range(1,h+1): c[Li[(n-u,u)]]=1/(n-u)
dr=np.ones(A.shape[0]); dc=np.ones(N); Ak=A.copy()
for k in range(iters):
    rm=np.sqrt(abs(Ak).max(axis=1).toarray().ravel()); rm[rm==0]=1
    Ak=sp.diags(1/rm)@Ak; dr/=rm
    cm=np.sqrt(abs(Ak).max(axis=0).toarray().ravel()); cm[cm==0]=1
    Ak=(Ak@sp.diags(1/cm)).tocsr(); dc/=cm
print("rows",A.shape[0],"build+scale",f"{time.time()-t0:.0f}s","entry range",abs(Ak.data).min(),abs(Ak.data).max(),flush=True)
ub=M/dc; ub[Li[(n,)]]=0
t=time.time()
s=linprog(c*dc,A_eq=Ak,b_eq=dr*b,bounds=list(zip(np.zeros(N),ub)),method=meth,options={'time_limit':tl,'disp':bool(int(__import__('os').environ.get('DISP','0'))),'run_crossover':bool(int(__import__('os').environ.get('CROSS','1')))})
print(meth,"status",s.status,f"{time.time()-t:.0f}s","V=",None if s.fun is None else s.fun/0.6931471805599453,flush=True)
if s.status==0:
    y=s.eqlin.marginals*dr; inv={r:k for k,r in keys.items()}
    yh={repr(inv[r]):float(y[r]).hex() for r in range(len(keys))}
    Lb=bound(n,Fr(M),{k:Fr(float.fromhex(v)) for k,v in yh.items()})
    cl=Fr(int(Lb/LOG2_UP*10**6),10**6)
    out=f"r28_depth{DEPTH}_cert_n{n}.json"
    json.dump({"n":n,"M":M,"labels":f"sum,length,{DEPTH} smallest parts","claim_V_lower":[cl.numerator,cl.denominator],"y_hex":yh},open(out,"w"),indent=0)
    print("certified V >=",float(cl),"->",out,flush=True)
