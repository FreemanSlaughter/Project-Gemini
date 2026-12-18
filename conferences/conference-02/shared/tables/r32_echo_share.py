from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement as cwr
def classes(N):
 cuts=sorted({Q(1,i) for i in range(1,7)}|{Q(j,N) for j in range(N//6+1,N)}|{Q(13,50),Q(11,50),Q(7,20),Q(3,8),Q(9,20)},reverse=True)
 return [(l,u) for u,l in zip(cuts,cuts[1:])]
@lru_cache(None)
def plans(X):
    # X = tuples of lower/upper bounds for each position
    n=len(X)
    result=[]
    for k in range(1,6):
        for inds in cwr(range(n),k):
            if sum(X[i][0] for i in inds)>=1:continue
            counts=[inds.count(i) for i in range(n)]
            U=sum(X[i][1] for i in inds)
            # Upper endpoints are excluded. For m positive, use the strict original load.
            best=0 if U<=1 else -1
            for m in range(3,0,-1):
                if sum((c-m)*(u if c>=m else l) for c,(l,u) in zip(counts,X)) <=1-m:
                    best=m;break
            if best>=0:result.append((inds[0],tuple(counts),best))
    # A cheaper/larger column suffices. Keep just undominated plans.
    return [(i,a,m) for i,a,m in result if not any(j>=i and r>=m and all(x<=y for x,y in zip(a,b)) and (r>m or a!=b) for j,b,r in result)]
def patterns(b,t,F,cl):
 C=len(cl)
 for n in range(6):
  for A in cwr(range(C),n):
   X=tuple(cl[a] for a in A)
   if sum(l for l,u in X)>=1:continue
   template=plans(X)
   for side in ['P','R','T']:
    if side!='P' and (not n or X[0][1]<=b):continue
    constraints=[]
    def add(rhs,*args):
     vals=[0]*(2*n+4)
     for j,vv in args:vals[j]+=vv
     constraints.append((rhs,vals))
    y,z,v,r=n,n+1,n+2,n+3
    price=list(range(n+4,2*n+4))
    add(t-b,(r,1));add(0,(r,-1))
    load=[(i,1) for i in range(n+1)]
    for i,a in enumerate(A):
        l,u=cl[a]
        add(-l,(i,-1));add(u,(i,1))
        if i and A[i-1]==a:add(0,(i,1),(i-1,-1))
        add(0,(price[i],-1))
    add(1,*load);add(0,(y,-1));add(0,(z,-1));add(0,(v,-1))
    add(0,(z,1),(y,-Q(1,6)))
    for i,m,q in template:
        add(0,(i,-1),(z,q),*zip(price,m))
    if side!='P':
        add(b-1,(r,-1),*((i,-1) for i,a in load))
        add(-b,(0,-1),(r,1))
        if side=='R':
            add(0,(y,1))
            add(-1,(v,-1),(n-1,-1),*((i,-1) for i,a in load))
        else:
            add(-1,(v,-1),(y,-1),*((i,-1) for i,a in load))
            add(Q(-5,6),(v,-1),*((i,-1) for i,a in load))
    s=1 if side=='P' else -1
    coeff=[(-1,0,-1)] if side=='P' else [(0,1,-1),(0,2,-1),(v,3,-1)]
    coeff.extend((j,1 if side=='P' else 2,1) for j in [z]+price)
    coeff.append((y,4,s))
    for i,a in enumerate(A):coeff.extend([(-1,5+2*a,s),(i,6+2*a,s),(r,5+2*C+a,s)])
    yield A,side,coeff,constraints

from pathlib import Path
from itertools import product
import sys,json
assert __debug__

def readq(obj):
    a,b=obj["num"],obj["den"]
    assert type(a) is type(b) is int and b>0
    return Q(a,b)

def example():
    mass=(29,25,20)
    counted=[0,0,0]
    fees=(Q(29,3),Q(121,18),Q(29,6))
    price=0
    for row,copies in [((0,3,1),12),((2,0,2),3),((3,0,0),4)]:
        assert sum(a*b for a,b in zip(mass,row))<100
        for j,a in enumerate(row):counted[j]+=copies*a
        price+=copies*max(a for a,b in zip(mass,row) if b)
    assert counted==[18,36,18] and price==503
    for row in product(range(5),repeat=3):
        if not any(row) or sum(a*b for a,b in zip(mass,row))>=100:continue
        assert sum(a*b for a,b in zip(fees,row))<=max(a for a,b in zip(mass,row) if b)
    floor=sum(a*b for a,b in zip(fees,counted))
    if '--red-price' in sys.argv:price=502
    assert floor==price,('dual floor vs claimed price',floor,price)
    print('Example primal and dual agree at 503.')
def check():
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    example()
    assert readq(data["rate"])==Q(12231,10000)
    cl=classes(10)
    assert cl[0][1]==1 and cl[-1][0]==Q(1,6)
    b=Q(9,50)
    total=0
    for arm in data['arms']:
        assert readq(arm['lower'])==b
        t=readq(arm['upper'])
        assert b<t<=Q(1,2)
        fees=list(map(readq,arm['fees']))
        assert len(fees)==5+3*len(cl)
        M,alpha,beta,gamma=fees[:4]
        assert M==Q(12231,10000) and min(alpha,beta,gamma)>=0
        loss=alpha+beta+gamma
        assert loss<=Q(9,2),(b,t,loss)
        if '--red' in sys.argv:fees[0]=Q(122,100)
        if '--red-pool' in sys.argv:fees[2]=0
        if '--red-slack' in sys.argv:fees[3]=0
        count=0
        for (A,side,coeff,rows),proof in zip(patterns(b,t,3,cl),arm['multipliers'],strict=True):
            # Bound the desired affine expression by its residual on the unit cube
            # after subtracting nonnegative multiples of valid lhs-rhs <= 0.
            residual=[int(side!='P')]+[0]*(2*len(A)+4)
            for j,k,sign in coeff:residual[j+1]+=fees[k]*sign
            for i,pair in proof:
                w=readq(pair)
                assert w>0 and 0<=i<len(rows)
                rhs,lhs=rows[i]
                residual[0]+=rhs*w
                for j,a in enumerate(lhs,1):residual[j]-=a*w
            excess=residual[0]+sum(max(0,x) for x in residual[1:])
            assert excess<=0,(b,t,side,A,'positive residual',excess)
            count+=1
        print(b,t,count,'loss',loss)
        total+=count
        b=t
    assert b==Q(1,2)
    print(total,'affine inequalities verified. M = 12231/10000')
if __name__=='__main__':check()
