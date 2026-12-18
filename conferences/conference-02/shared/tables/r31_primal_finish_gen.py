import sys,types,json,time,numpy as np
from fractions import Fraction as Fr
from math import ceil
n=int(sys.argv[1]); T0=sys.argv[2]; th=float(sys.argv[3]); out=sys.argv[4]
sys.argv=['primal_ub_v2.py']
m=types.ModuleType('m'); m.__file__='primal_ub_v2.py'
exec(compile(open('primal_ub_v2.py').read(),'primal_ub_v2.py','exec'),m.__dict__)
xt=np.load(f'xt{n}.npy'); x0=np.load(f'x0_{n}_{T0}.npy')
xm=(1-th)*xt+th*x0; xm=np.round(xm*2.0**30)/2.0**30
xh=[float(v).hex() for v in xm]
t=time.time(); eps=Fr(1,10**9)
f,o,lo,hi=m.certify(n,Fr(8),[Fr(float.fromhex(v)) for v in xh],eps)
ub=o/m.LOG2_LO; cl=Fr(ceil(ub*10**7),10**7)
print(f"n={n} T0={T0} theta={th}: exact feasible={f} min={float(lo):.3e} max={float(hi):.6f} c.x={float(o):.12f} V<={float(ub):.8f} claim {float(cl)} ({round(time.time()-t,1)} s)")
assert f
json.dump({"n":n,"M":8,"eps":[1,10**9],"claim_V_upper":[cl.numerator,cl.denominator],"x_hex":xh},open(out,"w"))
