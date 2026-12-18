"""Exact local fee certificates for d < 49g/40 + 11/2. Run alongside the JSON."""
from itertools import combinations_with_replacement
from fractions import Fraction as Q
def patterns(b,t,classes):
 # x sorted decreasing, y=tiny, z=cheap or deficit, v=slack
 # entries (constant, tuple)
 C=len(classes)
 for n in range(6):
  for A in combinations_with_replacement(range(C),n):
   if sum(classes[i][0] for i in A)>=1:continue
   for side in ['P','R','T']:
    if side!='P' and (not n or classes[A[0]][1]<=b):continue
    constraints=[]
    def add(rhs,*args):
     v=[0]*(n+4)
     for i,a in args:v[i]+=a
     constraints.append((rhs,v))
    y,z,v=n,n+1,n+2
    r=n+3
    add(t-b,(r,1));add(0,(r,-1))
    load=[(i,1) for i in range(n+1)]
    h=[(i,Q(1,classes[a][2])) for i,a in enumerate(A)]
    for i,a in enumerate(A):
        l,u,k=classes[a]
        add(-l,(i,-1));add(u,(i,1))
        if i and A[i-1]==a:add(0,(i,1),(i-1,-1))
    add(1,*load);add(0,(y,-1));add(0,(z,-1));add(0,(v,-1))
    if side=='P':
        add(0,(z,1),(y,-Q(1,6)),*((i,-a) for i,a in h))
        if n>=3 and classes[A[0]][2]==2:
            if classes[A[0]][1]<=sum(classes[j][0] for j in A[1:]):
                add(0,(z,1),(y,-Q(1,12)),*((i,-a) for i,a in h))
            for o in range(1,n):
                if classes[A[0]][1]<=sum(classes[j][0] for j in A[1:o]+A[o+1:]):
                    add(0,(z,1),(y,-Q(1,6)),(o,0 if '--red-pair' in sys.argv else h[o][1]/2),*((i,-a) for i,a in h))
        if n>=3 and classes[A[0]][2]==2 and sum(classes[j][0] for j in A[1:])>=Q(1,2):
            add(0,(z,1),(y,-Q(1,6) if '--red-both' in sys.argv else 0),*((i,-a) for i,a in h))
        for j in range(n):
            add(0,(z,1),(j,-1),*((i,-a) for i,a in h[:j]))
    else:
        add(b-1,(r,-1),*((i,-1) for i,a in load))
        add(-b,(0,-1),(r,1))
        add(0,(0,1),(z,-1),(y,-Q(1,6)),*((i,-a) for i,a in h))
        if side=='R':
            add(0,(y,1))
            add(-1,(v,-1),(n-1,-1),*((i,-1) for i,a in load))
        else:
            add(-1,(v,-1),(y,-1),*((i,-1) for i,a in load))
            add(Q(-5,6),(v,-1),*((i,-1) for i,a in load))
    # target const + linear <= 0. fees M,alpha,beta,gamma,c,a0,b0,...
    s=1 if side=='P' else -1
    coeff=[(-1,0,-1)] if side=='P' else [(0,1,-1),(z,2,-1),(v,3,-1)]
    if side=='P':coeff.append((z,1,1))
    coeff.append((y,4,s))
    for i,a in enumerate(A):coeff.extend([(-1,5+2*a,s),(i,6+2*a,s),(r,5+2*C+a,s)])
    yield A,side,coeff,constraints

def classes(N):
 cuts=sorted(set([Q(13,50)]+[Q(1,i) for i in range(1,7)]+[Q(j,N) for j in range(N//6+1,N)]),reverse=True)
 return [(l,u,int(1/u)) for u,l in zip(cuts,cuts[1:])]

from pathlib import Path
import sys,json
assert __debug__

def readq(obj):
    a,b=obj["num"],obj["den"]
    assert type(a) is type(b) is int and b>0
    return Q(a,b)

def check():
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    C=sum(Q(k-1,k*k) for k in range(2,7))
    assert C==readq(data['loss']) and readq(data['rate'])==Q(49,40)
    assert readq(data['strict_additive'])==Q(11,2)
    cl=classes(20)
    assert all(Q(1,k+1)<=l<u<=Q(1,k) for l,u,k in cl)
    b=Q(9,50)
    total=0
    for arm in data['arms']:
        assert readq(arm['lower'])==b
        t=readq(arm['upper'])
        assert b<t<=Q(1,2)
        fees=list(map(readq,arm['fees']))
        assert len(fees)==5+3*len(cl)
        M,alpha,beta,gamma=fees[:4]
        assert M==Q(49,40) and min(alpha,beta,gamma)>=0
        loss=(alpha+beta)*C+gamma+alpha/4
        assert loss<Q(9,2),(b,t,loss)
        if '--red' in sys.argv:fees[0]=Q(1224,1000)
        if '--red-pool' in sys.argv:fees[2]=0
        if '--red-slack' in sys.argv:fees[3]=0
        count=0
        for (A,side,coeff,rows),proof in zip(patterns(b,t,cl),arm['multipliers'],strict=True):
            # Bound the desired affine expression by its residual on the unit cube
            # after subtracting nonnegative multiples of valid lhs-rhs <= 0.
            residual=[int(side!='P')]+[0]*(len(A)+4)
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
    print(total,'affine inequalities verified. d < 49g/40 + 11/2')
if __name__=='__main__':check()
