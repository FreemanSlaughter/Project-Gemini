"""Symposium 5, 034 and 037. Free-cell charges for C126. Requires r24_middle.py."""
import sys,json
from r24_middle import Q,prod,ceil,det,bisect,shapes,tri,combinations,factorial
if not __debug__:raise RuntimeError('enable assertions')
def price(k,depth):
 pos=neg=count=0
 for V,F,_ in shapes(k,15):
    A=list(map(sum,zip(*V)))
    K=[0]*k
    g=0
    for j in range(k+1):
        for J in combinations(range(k),j):
            if 15*sum(A[i] for i in J)<7*sum(A):
                g+=(-1)**j
                for i in J:K[i]+=(-1)**j
    def B(v):
        return 2*Q(sum(x*y for x,y in zip(v,K)),sum(v))-g
    if k%2:
        assert all(B(v)==0 for v in V)
        continue
    for T in tri(V,F,k):
        for P in bisect(T,depth):
            H=[Q(sum(v)**k,prod(v)) for v in P]
            vol=Q(det(P),prod(sum(v) for v in P)*factorial(k-1))
            total=sum(H)
            count+=1
            # z_i = x_i / centroid_i - 1. L = sum z_i. r bounds -z_i.
            c=[sum(Q(x,sum(v)) for v,x in zip(P,col))/k for col in zip(*P)]
            M=max(H)
            assert M>=1/prod(c)
            Z=[[Q(x,sum(v))/a-1 for x,a in zip(v,c)] for v in P]
            r=-min(map(min,Z))
            assert 0<=r<1
            D=[sum(z)**2+sum(t*t for t in z)/(1-r) for z in Z]
            for v,h,z,d in zip(P,H,Z,D):
                b=B(v)
                u=vol*(total+h)/(k*(k+1))
                # E[b_i L] = L_i/k/(k+1); for L^2 use third moments.
                u2=vol/k*((1-sum(z)/(k+1))/prod(c)+M*(sum(D)+2*d)/(2*(k+1)*(k+2)))
                assert u2>0
                u=min(u,u2)
                pos+=max(0,b)*u
                neg+=max(0,-b)*u
 return count,ceil(10**12*pos),ceil(10**12*neg)
rows=[]
for k in range(3,15):
 depth={4:11,6:7,8:3}.get(k,0)
 v=price(k,depth)
 rows.append([k,depth,*v])
 print(rows[-1],file=sys.stderr,flush=True)
P=sum(r[-2] for r in rows);N=sum(r[-1] for r in rows)
def rat(q):
    return dict(num=q.numerator,den=q.denominator)
unit=10**12
fee=40086340200
assert P==99059496291 and N==188813417
def margin(m):return Q(14,100)-Q(fee+P,unit)-(m-1)*Q(N,unit)
cap=Q(552,100)
red=Q(5524,1000)
assert margin(cap)>0 and margin(red)<0
if '--red' in sys.argv:assert margin(red)>0,'5.524 exceeds this sufficient bound'
print(json.dumps(dict(scope='Conditional exclusion of a prime-free relative-cap comparator at C126 >= -0.86 with full discrepancy <=0.0400863402. Boundary and repeated-prime errors assumed negligible. No arithmetic estimate proved.',fields=['length','depth','simplices','positive_upper_trillionths','negative_upper_trillionths'],rows=rows,positive=rat(Q(P,unit)),negative=rat(Q(N,unit)),fee=rat(Q(fee,unit)),cap=rat(cap),slack=rat(margin(cap)),red=rat(red),red_slack=rat(margin(red))),indent=2))
