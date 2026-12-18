from itertools import product
from math import gcd
def items(K):
 return [a for a in product(range(K+1),repeat=3) if 2<=sum(a)<=K]
def dot(a,b):
 return sum(i*j for i,j in zip(a,b))
def normalize(v):
 g=gcd(*v)
 return tuple(i//g for i in v)
def chambers(K=6):
 # simplex x>y>z>1/(K+1), x<1
 r=K+1
 verts=[tuple([r]*i+[1]*(3-i)+[r]) for i in range(4)]
 cells=[{normalize(v):15^(1<<j) for j,v in enumerate(verts)}]
 for i,p in enumerate(items(K),4):
    out=[]
    for V in cells:
        neg={};pos={};zero={}
        for v,m in V.items():
            d=dot(p,v)-v[3]
            if d<0:neg[v]=m
            elif d>0:pos[v]=m
            else:zero[v]=m|(1<<i)
        if not neg or not pos:
            out.append(V);continue
        for u,a in neg.items():
            for v,b in pos.items():
                if (a&b).bit_count()<2:continue
                l=dot(p,v)-v[3]
                k=u[3]-dot(p,u)
                w=normalize(tuple(l*x+k*y for x,y in zip(u,v)))
                zero[w]=(a&b)|(1<<i)
        assert len(zero)>=3
        out.extend([neg|zero,pos|zero])
    cells=out
 return cells
def pt(V):
 return tuple(map(sum,zip(*V)))
def patterns(x):
 a,b,c,N=x
 return [(i,j,(N-1-i*a-j*b)//c) for i in range((N-1)//a+1) for j in range((N-1-i*a)//b+1)]
from fractions import Fraction as Q
from pathlib import Path
import json,sys
assert __debug__
def readq(v):
    a,b=v['num'],v['den']
    assert type(a) is type(b) is int and b>0
    return Q(a,b)
def high_slack():
    checks=0
    for k in range(1,7):
        for j in range(1,k+1):
            for q in range(j,k+1):
                opts=[[v for v in range(a,k+1) if abs(q*a-j*v)<j] for a in range(1,j)]
                for sub in product(*opts):
                    row=(0,)+sub+(q,)
                    if any(row[a]>a and row[a+1]==a+1 for a in range(j)): continue
                    delta=[Q(a*q,j)-v for a,v in enumerate(row)]
                    D=max(delta)
                    error=k-1-(j-1)*min(delta)
                    assert 6*D<=k
                    assert 6*error<9*k
                    assert 6*error+4*(6*D-k)<7*k
                    if row[1:3]!=(1,4):
                        assert 6*error+6*(6*D-k)<5*k
                    checks+=1
    assert all(all((e+7*g)%6 for e in [7,8]) for g in range(1,4))
    print('residual profiles',checks)
def check():
    high_slack()
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    assert readq(data['rate'])==Q(7,6)
    assert readq(data['additive'])==4
    limit=readq(data['tiny'])
    if '--red-cutoff' in sys.argv:limit=Q(8,35)
    # Affine masses in units of 1/7. Eight pairs/triples, then seven slots.
    # Check the parametric example on 0 < t <= 1/10.
    A,B,C,D,W=(2,-2),(3,-3),(3,-4),(3,-2),(1,6)
    types=[A,B,C,D,W]
    old=[(A,A,A)]*4+[(B,B)]*2+[(C,D)]*2
    new=[(A,A,B)]*4+[(A,A,D)]*2+[(C,C,W)]
    assert len(old)==8 and len(new)==7 and 6*9-7*7==5
    assert sorted(sum(old,())+(W,))==sorted(sum(new,()))
    def total(row):
        return tuple(map(sum,zip(*row)))
    assert all(total(row+(W,))==(7,0) for row in old)
    assert all(a==7 and b<0 for a,b in map(total,new))
    assert all(a>1 and 10*a+b>16 for a,b in types[:-1])
    assert 8*(1-limit)+limit>=7,('reinsertion failure',limit,8*(1-limit)+limit)
    assert limit==Q(1,7)
    histogram=[0,0]
    rate=Q(7,6)
    cuts=iter(data['cuts'])
    extra=leaves=slack=prices=0
    seen=set()
    global_nodes=0
    count=0
    limits=[]
    for V,tree in zip(chambers(),data['trees'],strict=True):
        X=pt(V)
        assert X[3]>X[0]>X[1]>X[2] and 7*X[2]>X[3]
        P=patterns(X)
        assert tuple(P) not in seen
        seen.add(tuple(P))
        for a in items(6):
            sign=dot(a,X)-X[3]
            assert sign!=0 and all((dot(a,v)-v[3])*sign>=0 for v in V)
        # Maximal in the smallest mass for each feasible pair of larger counts.
        n=len(P)
        k=P[0][2]
        peaks=[next(i for i,a in enumerate(p) if a) for p in P]
        # Rows for completed counts R (optimum) and P (reference).
        lo=[min(Q(v[i],v[2]) for v in V) for i in range(3)]
        hi=[max(Q(v[i],v[2]) for v in V) for i in range(3)]
        def refine(node,s,caps):
            nonlocal extra,leaves,slack,prices
            if isinstance(node,list):
                assert len(node)==6+len(caps) and all(type(i) is int and i>=0 for i in node)
                leaves+=1
                prices+=int(node[5]>0)
                v=node[:3]
                b,c,t=node[3:6]
                bounds=dict(zip(sorted(caps),node[6:]))
                for i,a in enumerate(P):
                    assert dot(v,a)-6*b+t*lo[peaks[i]]+bounds.get(i,0)>=0
                    assert -dot(v,a)+7*b-c-t*hi[peaks[i]]>=0
                rhs=(s+int('--red-place' in sys.argv))*v[2]-5*b-6*c+sum(bounds[i]*caps[i] for i in caps)
                assert rhs<0,('no contradiction',X,s,rhs)
                return
            extra+=1
            take=node['take']
            give=node['give']
            if '--red-exchange' in sys.argv and extra==1:give=take
            assert take and len({i for i,m in take})==len(take)
            assert all(type(i) is type(m) is int and 0<=i<n and m>0 for i,m in take+give)
            def gain(vals):
                return sum(m*vals[i] for i,m in give)-sum(m*vals[i] for i,m in take)
            delta=[gain(a) for a in zip(*P)]
            slack+=int(delta[2]<0)
            assert min(delta[:2])>=0 and delta[2]>=(-s if '--red-full' not in sys.argv else 0),('insufficient positions',X,s,delta)
            loss_slots=-gain([1]*n)
            assert 0<=loss_slots<=int('--red' not in sys.argv),('slot loss',X,take,give,loss_slots)
            histogram[loss_slots]+=1
            gaps=[gain([v[i] for i in peaks]) for v in V]
            assert max(gaps)<=0 and min(gaps)<0,('no strict saving',X,gaps)
            for (i,m),child in zip(take,node['children'],strict=True):
                assert m<=caps.get(i,m)
                refine(child,s,caps|{i:m-1})
        visited=set()
        def visit(idx,caps):
            nonlocal count,global_nodes
            assert type(idx) is int and 0<=idx<len(tree)
            key=(idx,tuple(sorted(caps.items())))
            if key in visited:return
            visited.add(key)
            node=tree[idx]
            if 'fees' in node:
                f=list(map(readq,node['fees']))
                assert len(f)==3 and min(f)>=0
                w=[dot(a,f) for a in P]
                assert max(w)<=6*rate,('slot upper',X,max(w),6*rate)
                assert all(v>=6 for i,v in enumerate(w) if i not in caps)
                loss=sum(m*max(0,6-w[i]) for i,m in caps.items())+(k-1)*f[2]
                for s in range(k):
                    if loss-(k-1-s)*f[2]>=5:
                        refine(next(cuts),s,caps)
                limits.append((loss, X, caps, f))
                return
            count+=1
            def row(pair):
                i,m=pair
                assert type(i) is type(m) is int and 0<=i<n and m>0
                return i,m
            take=list(map(row,node['take']))
            give=list(map(row,node['give']))
            assert take and len({i for i,m in take})==len(take)
            def gain(coeff):
                return sum(m*coeff[i] for i,m in give)-sum(m*coeff[i] for i,m in take)
            for a in zip(*P):
                assert gain(a)>=0
            loss_slots=-gain([1]*n)
            assert 0<=loss_slots<=int('--red' not in sys.argv),('slot loss',X,take,give,loss_slots)
            histogram[loss_slots]+=1
            gaps=[gain([v[i] for i in peaks]) for v in V]
            assert max(gaps)<=0 and min(gaps)<0,('no strict saving',X,gaps)
            for (i,m),child in zip(take,node['children'],strict=True):
                assert i not in caps
                visit(child,{**caps,i:m-1})
        visit(0,{})
        assert {i for i,c in visited}==set(range(len(tree)))
        global_nodes+=len(tree)
    assert next(cuts,False) is False
    print('refinements',len(data['cuts']),'exchanges',extra,'with loss',slack,'leaves',leaves,'using cost',prices)
    assert histogram==data['loss_histogram']==[309,277]
    print('retaining slots and dropping one',histogram)
    assert len(seen)==1468
    # cap 22, two 9s, five 4s, a 9/2. Doubled integer units.
    assert 18+3*8<44 and 18+2*8+9<44 and 2*18+8>=44 and 6*8>=44
    assert 2*18<44 and 3*8<44 and 2*8+9<44 and 18+8+9<2*18
    assert 6*3<=7*2+(3 if '--red-add' in sys.argv else 4), 'two slots force additive four'

    assert max(l[0] for l in limits)<=Q(32,5),('exception penalty',max(l[0] for l in limits))
    print('chambers',len(seen),'nodes',global_nodes,'exchanges',count,'max loss',max(limits,key=lambda v:v[0]))
if __name__=='__main__':check()
