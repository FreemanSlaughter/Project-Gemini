from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement as cwr
def classes(N):
 if N==10:
  cuts=sorted({Q(1,i) for i in range(1,7)}|{Q(j,N) for j in range(N//6+1,N)}|{Q(13,50),Q(11,50),Q(7,20),Q(3,8),Q(9,20)},reverse=True)
  return [(l,u) for u,l in zip(cuts,cuts[1:])]
 cuts=sorted({Q(1,i) for i in range(1,7)}|{Q(3,8),Q(3,10),Q(2,5),Q(3,5),Q(7,10),Q(11,50),Q(14,25),Q(39,50),Q(39,100),Q(17,50),Q(13,50)},reverse=True)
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
            # Upper endpoints are excluded. For q>0 use strict original load.
            best=0 if U<=1 else -1
            for m in range(3,0,-1):
                if sum((c-m)*(u if c>=m else l) for c,(l,u) in zip(counts,X)) <=1-m:
                    best=m;break
            if best>=0:result.append((inds[0],tuple(counts),best))
    # A cheaper/larger column suffices. Keep just undominated plans.
    return [(i,a,m) for i,a,m in result if not any(j>=i and r>=m and all(x<=y for x,y in zip(a,b)) and (r>m or a!=b) for j,b,r in result)]
def patterns(b,t,G,cl):
 F=G//10
 branch=G%10
 h=Q(11,50)
 delta=Q(9,200)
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
        if branch==9:
            if F<=0 and u<=Q(2,5):add(Q(1,8),(price[i],1))
            if F==0 and u<=Q(3,10):add(Q(1,14),(price[i],1))
            if F==-1 and l>=Q(3,10) and u<=Q(7,10):add(-Q(1,14),(price[i],1),(i,-1))
            if F==1 and l>=Q(2,5) and u<=Q(3,5):add(-Q(1,8),(price[i],1),(i,-1))
        else:
            tests=[]
            if F in (-1,0):tests.append((Q(2,5),Q(1,8),False))
            if F in (-1,0):tests.append((Q(3,10),Q(1,14),F==-1))
            if F==1:tests.append((Q(2,5),Q(1,8),True))
            tests.append((h,delta,branch!=0))
            if branch in (2,3):tests.append((Q(2,5),Q(9,50),branch==3))
            for H,D,high in tests:
                if high and l>=H:
                    add(0 if "--red-order" in sys.argv else -D,(price[i],-1))
                    for j in range(1,5):
                        k=(1-j*u)//H
                        if k>0:add(-D*(1 if "--red-copy" in sys.argv else k),(price[i],j),(i,-1))
                if not high and u<=H:add(D,(price[i],1))
        add(-l,(i,-1));add(u,(i,1))
        if i and A[i-1]==a:add(0,(i,1),(i-1,-1))
        add(0,(price[i],-1))
        if i:add(0,(price[i],1),(price[i-1],-1))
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
    if side!='P':add(0,*[(i,1) for i in [z]+price],(0,-1))
    s=1 if side=='P' else -1
    coeff=[(-1,0,-1)] if side=='P' else [(0,1,-1),(v,3,-1)]
    if side!='P':coeff.extend((j,1,1) for j in [z]+price)
    coeff.extend([(y,4,s),(z,2,s)])
    for i,a in enumerate(A):coeff.extend([(-1,5+2*a,s),(i,6+2*a,s),(r,5+2*C+a,s),(price[i],5+3*C+a,s)])
    yield A,side,coeff,constraints
from pathlib import Path

import sys,json
assert __debug__

def readq(obj):
    a,b=obj["num"],obj["den"]
    assert type(a) is type(b) is int and b>0
    return Q(a,b)

def check():
    data=json.loads(Path(__file__).with_suffix('.json').read_text())

    old=json.loads(Path(__file__).with_name('r32_echo_pairs.json').read_text())['arms']
    bound=readq(data['rate'])
    assert bound==Q(6,5)
    total=0
    for F in [0,-1,1]:
      mid=Q(1,5) if F==-1 else Q(11,50)
      for branch in ([0,1,2,3,9] if F==1 else [0,1,9]):
        case=10*F+branch
        b=mid if branch==9 else Q(1,6)
        end=Q(1,2) if branch==9 else mid
        if branch in (2,3):b,end=Q(19,100),Q(21,100)
        source=[a for a in old if a['case']==F and readq(a['lower'])>=mid] if branch==9 else [a for a in data['arms'] if a['case']==case]
        for arm in source:
          if branch==9:assert arm['grid']==10
          if branch!=9:assert arm["grid"]==(3 if branch in (2,3) else 0)
          if case==11 and b==Q(19,100):b=Q(21,100)
          cl=classes(10 if branch==9 else arm['grid'])
          assert readq(arm['lower'])==b
          t=readq(arm['upper'])
          assert b<t<=Q(1,2) and not b<Q(11,50)<t
          fees=list(map(readq,arm['fees']))
          assert len(fees)==5+4*len(cl)
          M,alpha,tiny,gamma=fees[:4]
          assert M<=bound and min(alpha,gamma)>=0
          loss=alpha+gamma
          assert loss<=Q(11,2),(b,t,loss)
          if '--red' in sys.argv:fees[0]=Q(119,100)
          if '--red-tiny' in sys.argv:fees[2]=0
          if '--red-slack' in sys.argv:fees[3]=0
          count=0
          for (A,side,coeff,rows),proof in zip(patterns(b,t,case,cl),arm['multipliers'],strict=True):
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
        assert b==end
    print(total,'exact affine checks, rate',bound)
if __name__=='__main__':check()
