"""Dickman enclosures for the signed sharp cutoff. PNT and linear sieve on paper."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
def rat(v):return dict(num=v.numerator,den=v.denominator)
H=10000
S=10**15
u=[S]*(H+1)
l=u[:]
su=sl=S*H
for i in range(H+1,10*H+1):
    # i*rho_i = H * integral on preceding unit interval.
    u.append((su+i-1)//i)
    l.append((sl-l[i-H])//(i-1))
    su+=u[i]-u[i-H]
    sl+=l[i]-l[i-H]
    assert 0<=l[i]<=u[i]<=u[i-1]

def row(t):
    b=Q(7*t,15)
    def width(s):
        j=(s-1)*H
        assert j.denominator==1
        return 2*t*Q(u[int(j)],S)/s
    def mark(j):
        v=b-Q(j+1,100)
        assert v-t/15>30
        return Q(4,7)*(1-2*v/t+2*(Q(t,15)-1)/t)
    assert b-4>30
    fee=sum(width(Q(t,30)+Q(j,100))*(mark(j)+Q(1,10**12))/200 for j in range(400))
    tail=(b-4)*width(Q(t,30)+4)
    value=fee+tail
    print(t,float(value),float(tail))
    return dict(t=t,fee=rat(fee),tail=rat(tail),total=rat(value)),value
rows=[]
for t in range(114,148,3):
    d,net=row(t)
    rows.append(d)
from math import factorial
assert Q(2,factorial(29))<Q(1,10**12)
assert sum(Q(4,7)**j/factorial(j) for j in range(4))>Q(7,4)
gap=Q(900236372,10**9)-Q(86,100)
def get(t):
    x=next(v for v in rows if v['t']==t)['total']
    return Q(x['num'],x['den'])
assert gap-get(129)>Q(68,10000) and gap-get(126)<0
assert gap-get(138)>Q(239,10000)
data=dict(mesh=H,scale=S,rows=rows,gap=rat(gap))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(path.read_text())
