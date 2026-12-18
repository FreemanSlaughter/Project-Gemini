# Interval (outward) bounds for the rough-sector Beta(0,1) ratio E_t / C_comp,t, t = 9.
# g(s) = 1.5 T^2 - T^4, T = (1/2 - s)_+ ; g is decreasing on [0,inf), |g'| <= 1, 0 <= g'' <= 3 on s >= 0.
import numpy as np, sys, json, math
np.seterr(all='ignore')
from fractions import Fraction as Fr
t=int(sys.argv[1]) if len(sys.argv)>1 else 9; N=int(sys.argv[2]) if len(sys.argv)>2 else 3000
RED='--red' in sys.argv; CLAIM=6.3 if RED else float(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3]!='--red' else 5.0
a=1.0/t
def g(s): T=np.clip(0.5-s,0,None); return 1.5*T*T-T**4
def gI(lo,hi): return g(hi),g(lo)          # decreasing
g0=5/16
# k=1
E1=g0
# k=2: int_a^{1/2} (g0-g(x))/(x(1-x)) dx, integrand >= 0
M=2_000_000; xs=np.linspace(a,0.5,M+1); x0,x1=xs[:-1],xs[1:]; h=xs[1]-xs[0]
glo,ghi=gI(x0,x1)
P_hi=np.sum((g0-glo)/(x0*(1-x1)))*h; P_lo=np.sum((g0-ghi)/(x1*(1-x0)))*h
# k=3: (1/6) int_{x,y,z>a} Q3/(xyz)
L=1-3*a; hh=L/N; e=a+hh*np.arange(N+1)
X0,Y0=np.meshgrid(e[:-1],e[:-1],indexing='ij'); X1,Y1=X0+hh,Y0+hh
inside=(X1+Y1<=1-a+1e-15); partial=(~inside)&(X0+Y0<1-a)
Z0,Z1=1-X1-Y1,1-X0-Y0
def add(acc,lohi,sign):
    lo,hi=lohi; return (acc[0]+(lo if sign>0 else -hi), acc[1]+(hi if sign>0 else -lo))
Q=(g0-0.0,g0-0.0)
for (lo,hi),sgn in [((X0,X1),-1),((Y0,Y1),-1),((np.maximum(Z0,0),Z1),-1),((X0+Y0,X1+Y1),1),((1-Y1,1-Y0),1),((1-X1,1-X0),1)]:
    Q=add(Q,gI(lo,hi),sgn)
Qlo,Qhi=Q
Zl=np.maximum(Z0,a)
wlo=1/(X1*Y1*Z1); whi=1/(X0*Y0*Zl)
A=hh*hh
def prodI(qlo,qhi,wl,wh):
    c=np.stack([qlo*wl,qlo*wh,qhi*wl,qhi*wh]); return c.min(0),c.max(0)
plo,phi=prodI(Qlo,Qhi,wlo,whi)
ppl,pph=prodI(np.maximum(Qlo,0),np.maximum(Qhi,0),wlo,whi)
C3s_lo=(np.sum(plo[inside])+np.sum(np.minimum(plo[partial],0)))*A/6
C3s_hi=(np.sum(phi[inside])+np.sum(np.maximum(phi[partial],0)))*A/6
C3p_hi=(np.sum(pph[inside])+np.sum(pph[partial]))*A/6
# k=4 exact: Q = -12abcd => -(1/2) vol = -(1/2)(1-4a)^3/6
K4=-(Fr(1,2)*(1-Fr(4,t))**3/6)
# k=5: |Q5| <= 2*2*3*x_(1)*x_(2) (third difference <= 3bc since 0<=g''<=3, on the three largest parts).
# |k5| <= (12/120)*5! * int_{ordered x1<=..<=x5} 1/(x3 x4 x5); integrate x1 exactly: length min(r/2-a, x3-r/2)_+,
# r = 1-x3-x4-x5. Cell upper bounds: length from (r_hi, x3_hi, r_lo), denominator at lower corners.
n5=int(sys.argv[4]) if len(sys.argv)>4 and sys.argv[4]!='--red' else 600
h5=(1-5*a)/n5; u=a+h5*np.arange(n5)
U3,U4=np.meshgrid(u,u,indexing='ij'); I5=0.0
for x5 in u:
    ok=(U3<=U4+h5)&(U4<=x5+h5)
    r_hi=1-U3-U4-x5; r_lo=r_hi-3*h5
    l=np.clip(np.minimum(r_hi/2-a,(U3+h5)-r_lo/2),0,None); ok&=(r_hi>2*a)
    I5+=np.sum((l/(U3*U4*x5))[ok])
I5*=h5**3; K5=12*I5
c=1-2*a
# k=7: |Q7| <= 2^4*3 x1x2; |k7| <= 48/5040 * a^-5 * (2a... ) crude: int (c-s) over {x3..x7>a, s<c} = (c-5a)^6/6!
K7=48/5040*(t**5)*max(c-5*a,0)**6/720
if t*1.0<=8: K7=float('nan')
E_lo=E1+P_lo+C3s_lo+float(K4)-K5-K7
C_hi=C3p_hi+K5+K7
r=E_lo/C_hi*(1-1e-9)
print("t=%d N=%d pair=[%.7f,%.7f] C3signed=[%.7f,%.7f] C3pos<=%.7f k4=%s=%.7f |k5|<=%.6f |k7|<=%.2e"%(t,N,P_lo,P_hi,C3s_lo,C3s_hi,C3p_hi,K4,float(K4),K5,K7))
print("E_lo=%.6f C_hi=%.6f ratio>=%.5f  beats Lichtman 3.36447: %s"%(E_lo,C_hi,r,r>3.36447))

up=lambda v,d=10**7: Fr(math.ceil(v*d),d); dn=lambda v,d=10**7: Fr(math.floor(v*d),d)
# exact-rational assembly from the outward-rounded pieces
Pq,C3q,C3pq,K5q,K7q=dn(P_lo),dn(C3s_lo),up(C3p_hi),up(K5),up(K7,10**9)
Eq=Fr(5,16)+Pq+C3q+K4-K5q-K7q; Cq=C3pq+K5q+K7q; rq=Eq/Cq
ok=rq>=Fr(CLAIM).limit_denominator(1000)
out=dict(t=t,N=N,n5=n5,claim=CLAIM,ok=bool(ok),E_lower=str(Eq),C_comp_upper=str(Cq),ratio_lower=float(rq),
 g0="5/16",pair_lower=str(Pq),pair_upper=str(up(P_hi)),C3_signed_lower=str(C3q),C3_signed_upper=str(up(C3s_hi)),
 C3_pos_upper=str(C3pq),k4_exact=str(K4),k5_abs_upper=str(K5q),k7_abs_upper=str(K7q),
 identity="E_lower = g0 + pair_lower + C3_signed_lower + k4_exact - k5_abs_upper - k7_abs_upper; C_comp_upper = C3_pos_upper + k5_abs_upper + k7_abs_upper")
print(json.dumps(out)); sys.exit(0 if ok else 1)
