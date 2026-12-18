"""CB24 015 + 030 with an affine mark. Requires r24_middle.py.
Run python3 r25_affine.py [--generate|--red]. The signed estimate is open.
"""
from r24_middle import Q,prod,ceil,det,bisect,shapes,tri,combinations,factorial
from pathlib import Path
import sys,json
assert __debug__
alpha=Q(20,9)
c=Q(2,27)
assert alpha-3*c==2 and alpha/15-c>0 and 1-alpha*7/15+c>0
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
def price(k):
    # Same simplex cover and product interpolant as cb24_bary.py.
    total=Q(0)
    count=0
    for V,F,_ in shapes(k,15):
        A=list(map(sum,zip(*V)))
        K=[0]*k
        g=0
        for j in range(k+1):
            for J in combinations(range(k),j):
                low=15*sum(A[i] for i in J)<7*sum(A)
                for v in V:
                    s=15*sum(v[i] for i in J)
                    assert (s<=7*sum(v) if low else s>=8*sum(v))
                if low:
                    g+=(-1)**j
                    for i in J:K[i]+=(-1)**j
        z=-g-c*sum(K)
        for T in tri(V,F,k):
            for P in bisect(T,{4:11,5:8,6:3}.get(k,0)):
                vals=[z+alpha*Q(sum(x*y for x,y in zip(v,K)),sum(v)) for v in P]
                L=[max(h,-3*h) for h in vals]
                H=[Q(sum(v)**k,prod(v)) for v in P]
                vol=Q(det(P),prod(sum(v) for v in P)*factorial(k-1))
                total+=vol*(sum(L)*sum(H)+sum(l*h for l,h in zip(L,H)))/(k*(k+1))
                count+=1
    return dict(k=k,count=count,upper_billionths=ceil(total*10**9))
def exp_lo(x):
    return sum(x**i/factorial(i) for i in range(18))
W=Q(568,1000)
assert W*exp_lo(W)>1 and exp_lo(Q(1099,1000))>3
H,S=10000,10**15
u=[S]*(H+1)
su=S*H
for i in range(H+1,10*H+1):
    u.append((su+i-1)//i)
    su+=u[i]-u[i-H]
assert W+Q(u[2*H],3*S)<Q(672,1000)
assert W+Q(u[4*H],5*S)<Q(569,1000)
tiny=Q(1,10**12)
assert Q(5,factorial(29))<tiny
def row(t):
    start=Q(t,30)
    top=Q(7*t,15)
    N=Q(t,15)
    assert top-6-N>30 and N>1
    assert exp_lo(Q(1860,1000))>(top-5)/N
    def radius(s):
        j=(s-1)*H
        return t*Q(u[j.numerator//j.denominator],S)/s
    fee=0
    for j in range(6000):
        s=start+Q(j,1000)
        v=top-Q(j+1,1000)
        base=1-alpha*v/t
        # omega in [1/2,.568] for arguments >=2
        m=max(base*W,base/2)+alpha*(N-1)*W/t
        # Integrated omega + rho(w-1)/w. First interval [1,3] has sum 2/w.
        m+=c*(2*Q(1099,1000)/(v-3)+2*Q(672,1000)/(v-5)+Q(569,1000)*Q(1860,1000))
        fee+=(m+tiny)*radius(s)/1000
    tail=2*(top-6)*radius(start+6)
    loss=Q(ceil(10**9*(fee+tail)),10**9)
    return dict(t=t,strip_billionths=ceil(fee*10**9),tail_billionths=ceil(tail*10**9),
                loss=rat(loss),slack_after_086=rat(Q(14,100)-charge-loss))
costs=[price(k) for k in range(3,15)]
charge=Q(sum(x["upper_billionths"] for x in costs),10**9)
rows=[row(t) for t in (124,125,126)]
print(costs,charge,rows)
assert rows[0]['slack_after_086']['num']<0
assert rows[1]['slack_after_086']['num']>0
if '--red' in sys.argv:assert rows[0]['slack_after_086']['num']>0,'124 misses'
data=dict(tier="Finite rational enclosures",framework="CB24 012 with w=alpha*x-c for x>=1/15, half width after 030. No signed correlation bound.",alpha=rat(alpha),c=rat(c),costs=costs,charge=rat(charge),rows=rows)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(path.read_text())
