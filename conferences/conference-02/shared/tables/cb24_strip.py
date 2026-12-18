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
    start=Q(t,30)
    top=Q(7*t,15)
    assert top>6
    def cost(s):
        j=(s-1)*H
        assert j.denominator==1
        return 2*t*Q(u[int(j)],S)/s
    charges=[cost(start+Q(j,100))/100 for j in range(400)]
    tail=(top-4)*cost(start+4)
    net=sum(charges)+tail
    print(t,float(net),float(tail),float(Q(900236372,1000000000)-net-Q(86,100)))
    return dict(t=t,first400=rat(sum(charges)),tail=rat(tail),total=rat(net)),net
rows=[]
for t in [156,159,162,165,168,171,174,177,180]:
    d,net=row(t)
    rows.append(d)
gap=Q(900236372,10**9)-Q(86,100)
def num(row):
    d=row['total']
    return Q(d['num'],d['den'])
assert gap-num(rows[1])<0
assert gap-num(rows[2])>Q(24,10000)
assert gap-num(rows[5])>Q(23,1000)
assert num(rows[2])<Q(37763,1000000)
assert num(rows[5])<Q(16668,1000000)
data=dict(mesh=H,scale=S,allowance_after_bary=rat(gap),rows=rows)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(path.read_text())==data
