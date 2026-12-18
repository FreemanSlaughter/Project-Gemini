"""One-sign bounds for symposium 5 Q027, CB24 030-031 sieve hypotheses.
--red replaces a single sign by both signs, which fails the target.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as F
assert __debug__
H=30000
S=10**15
# Dickman upper via monotone left rectangles (CB24 halfwidth).
rho=[S]*(H+1)
su=S*H
for i in range(H+1,4*H+1):
    rho.append((su+i-1)//i)
    su+=rho[i]-rho[i-H]
# Enclose Buchstab omega on cells [i/H,(i+1)/H] (CB24 031).
lo=[0]*H;hi=[0]*H
a=b=H*S
for i in range(H,10*H):
    al=a+lo[i-H]
    bh=b+hi[i-H]
    lo.append(a//(i+1))
    hi.append((bh+i-1)//i)
    a,b=al,bh
L=min(lo[9*H:]);U=max(hi[9*H:])
assert U<=56148*S//100000
def up(n,d):return (n+d-1)//d
# r=125+i/100 .. +.01, z=j/1000 .. +.001
# log_p d=7r/15-1+z. Density by sign <= (omega_hi*(1/5-2z/r)+1e-12)/2.
p=m=0
for i in range(100):
    for j in range(1000):
        left=125000+10*i-30*(j+1)
        right=left+40
        rad=up(H*rho[left-H],left)
        # Bound s*omega(s) by monotonicity, then divide by opposite endpoints.
        ws_lo=lo[left]*left//right
        ws_hi=up(hi[right-1]*right,left)
        amt=up(U*(126000-10*j),1260000)+S//(2*10**12)
        if '--red' in sys.argv:amt*=2
        # K coefficient = -mu(d) * mark magnitude. p is mu=+, m mu=-.
        p+=amt*(rad+U-ws_lo)
        m+=amt*(rad+ws_hi-L)
def price(x):return F(x,S*S*100000)
def rat(x):return dict(num=x.numerator,den=x.denominator)
goal=F(16738492,10**10)
print(float(price(p)),float(price(m)),float(goal-price(p)-price(m)))
assert price(p)<goal and price(m)<goal
data=dict(mu_plus=rat(price(p)),mu_minus=rat(price(m)),target=rat(goal),
          scope='CB24 030-031, single sign, asymptotic limsup, not joint attainability',
          red='charge both signs on one side')
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(path.read_text())==data
