"""Assemble the 1425-cell witness from Qcert and direct pair trace dyadics.
Args: directory containing r23_overlap.json and r22_walk.json,
wide_endpoint.json, wide_pair_endpoint.json, [output.json].
"""
from pathlib import Path
import json,sys,hashlib
from fractions import Fraction as F
from math import isqrt
from bisect import bisect_left
assert __debug__
def rat(v):return F(int(v['num']),int(v['den']))
def load(p):return json.loads(Path(p).read_text())
def window(where):
    spec=load(where/'r23_overlap.json')
    k=110070
    ps=[p for p in range(2,k+1) if all(p%i for i in range(2,isqrt(p)+1))]
    residues=dict(zip(ps,load(where/'r22_walk.json')['residues'],strict=True))
    residues.update(spec['changes'])
    lo,hi=spec['lo'],spec['hi']
    keep=bytearray([1])*(hi-lo+1)
    for p in ps:
        first=(residues[p]-lo)%p
        keep[first::p]=bytes(len(keep[first::p]))
    t=[j+lo for j,v in enumerate(keep) if v]
    assert len(t)==k and hashlib.sha256(''.join(f'{x}\n' for x in t).encode()).hexdigest()==spec['tuple_sha256']
    return t

def verify(t,z,R):
    D=rat(z['Dlo'])
    Q=rat(z['Qlo'])
    assert F('.00001')<D<F('.00002') and 0<R<F('1e-12')
    q=Q-F('1e-20')/D
    p=(R+F('3e-31'))/(D-F('1e-51'))
    rho=F(9457552011682609,2**55)
    raw=(rho*q-3)/p
    print('before rounding',float(Q),float(D),float(R),float(p),float(raw))
    b=int(raw)
    diffs=sorted((v-u for u in t[:300] for v in t[-300:]),reverse=True)
    d=diffs[b]
    assert max(t[-1]-t[300],t[-301]-t[0])<=d-2
    n,red=[sum(bisect_left(t,y-cut) for y in t) for cut in (d,d-2)]
    for digits in range(10,16):
        u=10**digits
        q0=F(q*u//1,u);p0=F(-(-p*(u*10**6)//1),u*10**6)
        if n<=b<(rho*q0-3)/p0<=raw<b+1<=red:break
    else:raise ArithmeticError
    print('q, p',q0,p0,'budget, span, pairs, red',b,d,n,red)
    print('surplus, red',float(rho*q0-3-n*p0),float(rho*q0-3-red*p0))
    return dict(Q=Q,D=D,R=R,rho=rho,q=q0,p=p0,budget=F(b),span=F(d),pairs=F(n),red_pairs=F(red),
      margin=rho*q0-3-n*p0,red_margin=rho*q0-3-red*p0,gate_margin=rho*q-3-4800*p)
if __name__=='__main__':
    vals=verify(window(Path(sys.argv[1])),load(sys.argv[2]),rat(load(sys.argv[3])))
    out=dict(tier='Arb and exact rationals on preprint inputs',framework='Kapila preprint hypotheses on wide m3 profile. Positive gate margin required for acceptance.',
             rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in vals.items()})
    if len(sys.argv)>4:Path(sys.argv[4]).write_text(json.dumps(out,indent=2)+'\n')
