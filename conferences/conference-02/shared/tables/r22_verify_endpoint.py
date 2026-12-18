"""All degree <=5. Exact split by endpoint swap (01) and interior swap (23).
The projected Gram entries are integer after multiplying by 17!."""
from itertools import product
from math import factorial as f, comb,prod

def pd(mat):
    a=[row[:] for row in mat]
    prev=1
    for i in range(len(a)):
        pivot=a[i][i]
        if pivot<=0:return False
        for j in range(i+1,len(a)):
            for k in range(j,len(a)):
                val,r=divmod(pivot*a[j][k]-a[i][j]*a[i][k],prev)
                assert r==0
                a[j][k]=val
        prev=pivot
    return True
def energy(M,w):
    return sum(x*y*m for x,row in zip(w,M) for y,m in zip(w,row))
def orbit(a,s,t):
    u,v,w,x,y=a
    yield a,1
    if u!=v:yield (v,u,w,x,y),s
    if w!=x:yield (u,v,x,w,y),t
    if u!=v and w!=x:yield (v,u,x,w,y),s*t
def gram(s,t):
    A=sorted((a for a in product(range(6),repeat=5) if sum(a)<=5 and
       a[0]+int(s<0)<=a[1] and a[2]+int(t<0)<=a[3]),key=lambda a:(sum(a),a))
    orbs=[list(orbit(a,s,t)) for a in A]
    m=len(A)
    matrices=[[[0]*m for _ in A] for _ in range(3)]
    for i,a in enumerate(A):
        for j in range(i+1):
            x=y=z=0
            for b,sign in orbs[j]:
                l=[comb(r+h,r) for r,h in zip(a,b)]
                v=sign*prod(l)
                x+=v
                y+=sum(v//p*comb(r+h+2,r+1) for r,h,p in zip(a,b,l))
                z+=prod(l[2:])*sign*comb(sum(a[:2])+sum(b[:2])+4,sum(a[:2])+2)
            for q,h in enumerate([x,y,z]):
                matrices[q][i][j]=matrices[q][j][i]=h*len(orbs[i])*(f(17)//f(5+sum(a)+sum(A[j])+q))
    return A,matrices
def form(G,p):
    I,J,K=G
    return [[40000*(2*x-y)+p*z for x,y,z in zip(l,m,n)] for l,m,n in zip(I,J,K)]
vector=[100000, -424780, -424780, -446372, 2842203, 1208310, 2842203, 1208310, 1284600, 1284600, 3055053, 1316514, -16026286, -5599591, -5599591, -16026286, -2016907, -5599591, -5937407, -2199293, -5937407, -2199293, -6112169, -6112169, -17410456, -2265003, -2265003, -6188384, 59845167, 20187195, 15207583, 20187195, 59845167, 5819549, 5819549, 20187195, 15207583, 21302509, 6330700, 6330700, 21302509, 1630087, 6330700, 16599325, 6556828, 16599325, 6556828, 22276324, 22276324, 65413411, 6521469, 1699763, 6521469, 1699763, 6641889, 6641889, 22441006, 17002676, -108404714, -36807674, -24943035, -24943035, -36807674, -108404714, -10156513, -7495036, -10156513, -36807674, -7495036, -24943035, -38656110, -10978265, -8143033, -10978265, -38656110, -2200023, -2200023, -10978265, -8143033, -27106461, -8456042, -8456042, -27106461, -2313189, -8456042, -27551347, -11566964, -27551347, -11566964, -40850148, -40850148, -118911811, -11298107, -2296227, -2296227, -11298107, 0, -2296227, -8553270, -2343328, -8553270, -2343328, -11646319, -11646319, -41022338, -8670221, -8670221, -27988280]
if __name__=='__main__':
    total=0
    for s,t in product([1,-1],repeat=2):
        A,G=gram(s,t)
        total+=len(A)
        H=form(G,1746)
        assert pd(H)
        print('PD',s,t,len(A),flush=True)
        if s==t==1:
            H=form(G,1745)
            assert not pd(H)
            assert energy(H,vector)<0
            print('certified negative direction',energy(H,vector))
    assert total==252
