"""Directional derivatives of the r25_affine convex price at t=125. Run beside r24_middle.py."""
from r24_middle import Q,prod,det,bisect,shapes,tri,combinations,factorial
def deriv(h,d,right):
    return d if h>0 else -3*d if h<0 else (max if right else min)(d,-3*d)
def price(k):
    total=[Q(0)]*5
    for V,F,_ in shapes(k,15):
        A=list(map(sum,zip(*V)))
        K=[0]*k
        g=0
        for j in range(k+1):
            for J in combinations(range(k),j):
                if 15*sum(A[i] for i in J)<7*sum(A):
                    g+=(-1)**j
                    for i in J:K[i]+=(-1)**j
        for T in tri(V,F,k):
            for P in bisect(T,{4:12,5:8,6:4}.get(k,0)):
                H=[Q(sum(v)**k,prod(v)) for v in P]
                vol=Q(det(P),prod(sum(v) for v in P)*factorial(k-1))
                for v,y in zip(P,H):
                    X=Q(sum(x*j for x,j in zip(v,K)),sum(v))
                    h=2*X-g
                    dr=X-Q(sum(K),4)
                    dm=Q(2,9)*(X-Q(sum(K),3))
                    coeff=vol*(sum(H)+y)/(k*(k+1))
                    for i,value in enumerate((max(h,-3*h),deriv(h,dr,False),deriv(h,dr,True),max(h+dm,-3*(h+dm)),deriv(h+dm,dm,False))):
                        total[i]+=coeff*value
    return total
H,S=10000,10**15
u=[S]*(H+1)
su=S*H
for i in range(H+1,10*H+1):
    u.append((su+i-1)//i)
    su+=u[i]-u[i-H]
def width(t=125):
    top=Q(7*t,15)
    N=Q(t,15)
    def radius(s):
        j=(s-1)*H
        return t*Q(u[j.numerator//j.denominator],S)/s
    W=Q(561461,1000000)
    tail=2*(top-6)*radius(Q(t,30)+6)
    fees=[tail,0,0,tail,0]
    for j in range(6000):
        s=Q(t,30)+Q(j,1000)
        v=top-Q(j+1,1000)
        I=2*Q(1099,1000)/(v-3)+2*Q(672,1000)/(v-5)+Q(569,1000)*Q(1860,1000)
        a=(N-1)*W/t
        b=1-Q(20,9)*v/t
        vals=(W+2*(a-W*v/t)+Q(1,10**12),a-W*v/t,a-W*v/t+I/4,
              max(b*W,b*Q(56145854,100000000))+Q(20,9)*a+Q(2,27)*I+Q(1,10**12),
              Q(2,9)*(a-(W if b>=0 else Q(56145854,100000000))*v/t+I/3))
        for i,x in enumerate(vals):fees[i]+=x*radius(s)/1000
    return fees
fees=width()
geo=list(map(sum,zip(*(price(k) for k in range(3,15)))))
net=[x+y for x,y in zip(fees,geo)]
for row in (fees,geo,net):
    print([x*10**10//1 for x in row])
assert net[1]<0<net[2] and net[4]<0
import sys,json
from pathlib import Path
def rounded(xs):
    return [dict(num=x*10**10//1,den=10**10) for x in xs]
doc=dict(framework='r25_affine with CB24 031 Buchstab bounds. Each entry rounded down within 1e-10. Derivatives before rounding.',columns=['linear cost','reflected left','reflected right','affine cost','mix left at affine'],width=rounded(fees),geometry=rounded(geo),total=rounded(net))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
if '--red' in sys.argv:assert net[0]<Q(14,100),'linear mark fails'
assert json.loads(p.read_text())==doc
# Buchstab decomposition by least p. r=1/x_p in [125,126].
# d has log_p d=7r/15-1+z, 0<=z<=1. Remaining sieve parameter r/30-z.
strip=0
for j in range(1000):
    s=Q(125,30)-Q(j+1,1000)
    v=(s-1)*H
    rad=126*Q(u[v.numerator//v.denominator],S)/s
    density=Q(561461,1000000)*(Q(1,5)-2*Q(j,126000))+Q(1,10**12)
    strip+=density*rad/125000
print('strip upper',float(strip))
assert strip<Q(3311,1000000)
