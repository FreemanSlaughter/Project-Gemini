import importlib.util
from collections import Counter
from pathlib import Path
from fractions import Fraction as Q
import json,sys
assert __debug__
src=Path(__file__).resolve()
def read_matrix(scale):
    spec=importlib.util.spec_from_file_location('weights',src.with_name('r32_chorus_weights.py' if scale==1 else 'r31_chorus_prices.py'))
    w=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    act,small,total=w.active()
    assert (len(act),total)=={1:(30311,3796361),2:(24379,494441)}[scale] and small>0
    table={}
    for z,s,p,k in act:
        k*=scale
        if not p and k not in (32,34,38,40):continue
        a=Counter()
        for i in z:
            a[abs(i)]+=s if i>0 else -s
        if p:a[0]-=1
        key=tuple(sorted((i,x) for i,x in a.items() if x))
        label=''
        if k:
            assert s==-1 and not p and len(z)==3 and all(-320<=i<0 for i in z)
            coords=[divmod(-i-1,2) for i in z]
            assert [scale*(u+v) for u,v in coords]==[k,128,192-k]
            label=str(k)+''.join('+-'[v] for u,v in coords)
        assert table.setdefault(key,label)==label
    while True:
        pos=set(); neg=set()
        for key in table:
            for j,t in key:(pos if t>0 else neg).add(j)
        drop=(pos^neg)-{0}
        if not drop:break
        table={k:v for k,v in table.items() if all(i not in drop for i,_ in k)}
    return w,sorted(table.items())

# Uses the aggregate prices in r31_chorus_prices and r32_chorus_weights.
from itertools import combinations
def read(t):
    a,b=t['num'],t['den']
    assert type(a)==type(b)==int and b>0
    return Q(a,b)
def sparse(d):
    L=d['scale']
    assert type(L)==int and L>0
    a={}
    for j,v in d['items']:
        assert j not in a and type(j)==type(v)==int and j>=0 and v
        a[j]=v
    return L,a
def det3(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))
def det(a,b,c,d):
    return (a[0]*det3(b[1:],c[1:],d[1:])
            -a[1]*det3(b[:1]+b[2:],c[:1]+c[2:],d[:1]+d[2:])
            +a[2]*det3(b[:2]+b[3:],c[:2]+c[3:],d[:2]+d[3:])
            -a[3]*det3(b[:3],c[:3],d[:3]))
def vertices(H):
    # Exact Cramer's rule, one system for every choice of four boundary planes.
    V=set()
    for choice in combinations(H,4):
        cols=list(zip(*choice))
        m=det(*cols[:4])
        if not m:continue
        x,y,z,w=[det(*(cols[:i]+[cols[4]]+cols[i+1:4])) for i in range(4)]
        if m<0:x,y,z,w,m=-x,-y,-z,-w,-m
        if all(a*x+b*y+c*z+d*w<=h*m for a,b,c,d,h in H):
            V.add(tuple(Q(i,m) for i in (x,y,z,w)))
    return V
def dim(V):
    first=next(iter(V))
    basis={}
    for x in V:
        t=[w-v for w,v in zip(x,first)]
        for j in range(4):
            if not t[j]:continue
            if j not in basis:
                basis[j]=[a/t[j] for a in t]
                break
            t=[a-t[j]*b for a,b in zip(t,basis[j])]
    return len(basis)
def dot(k,y):
    return sum(v*y.get(j,0) for j,v in k)
def main():
    doc=json.loads(src.with_suffix('.json').read_text())
    unit=58829187
    assert doc['unit']==unit and read(doc['error'])==Q(4959006,19609729)
    axes=doc['order']
    assert axes==['34++-','34-+-','38++-','38-+-']
    coarse,W=read_matrix(2)
    fine,F=read_matrix(1)
    assert len(W)==3906 and len(F)==6804
    P={0:0}
    for i in range(80):
        for a in range(2):
            P[coarse.u(i,a)]=fine.u(2*i+a,a)
    for (i,j,t,a,b),k in coarse.D.items():
        assert P.setdefault(k,fine.D[2*i+a,2*j+b,t,a,b])==fine.D[2*i+a,2*j+b,t,a,b]
    assert len(P)==len(set(P.values()))==9801
    image=[(tuple(sorted((P[j],v) for j,v in k)),s) for k,s in W]
    S=set(F)
    L,z=sparse(doc['transport'])
    if '--red-transport' in sys.argv:z={}
    assert 0 not in z and len(set(image)-S)==165
    for k,t in image:
        assert dot(k,z)>=L*int((k,t) not in S),'unmatched coarse row escapes the separator'
    print('160 -> 320, 165 unmatched coarse rows excluded')
    H=[]
    for row in doc['facets']:
        n=row['normal']
        b=read(row['rhs'])
        assert len(n)==4 and all(type(j)==int for j in n) and b.denominator==1
        cost=dict(zip(axes,n))
        L,y=sparse(row['dual'])
        assert -unit*y.get(0,0)==b*L
        assert all(dot(k,y)>=L*cost.get(t,0) for k,t in F)
        H.append(tuple(n)+(int(b),))
    assert len(H)==len(set(H))==37
    assert {(-1,0,0,0,0),(0,-1,0,0,0),(0,0,-1,0,0),(0,0,0,-1,0),
            (1,1,0,0,8740),(0,0,1,1,8740)}<=set(H)
    points=set()
    for row in doc['vertices']:
        x=tuple(map(read,row['point']))
        L,w=sparse(row['weights'])
        a=Counter()
        prices=Counter()
        for j,v in w.items():
            assert v>0 and image[j] in S
            k,t=W[j]
            for r,i in k:a[r]+=i*v
            if t:prices[t]+=v
        assert a.pop(0)==-unit*L and not any(a.values())
        assert tuple(Q(prices[t],L) for t in axes)==x
        assert prices['32++-']==1126690*L and prices['40++-']==3322*L and prices['40-++']==12062*L
        assert x[0]+x[1]+Q(prices['34-++'],L)==x[2]+x[3]+Q(prices['38-++'],L)==8740
        points.add(x)
    assert len(points)==95 and dim(points)==4
    assert all(dim({p for p in points if sum(u*v for u,v in zip(row,p))==row[4]})==3 for row in H)
    assert len({tuple(Q(c,abs(next(t for t in r if t))) for c in r) for r in H})==37
    if '--red-vertex' in sys.argv:points.remove((0,8740,3368,5372))
    assert vertices(H)==points,'one or more vertices missing'
    print('95 vertices, 37 facets, dimension four on both grids')
    best=max(p[1]+p[3] for p in points)
    assert best==14112 and {p for p in points if p[1]+p[3]==best}=={(0,8740,3368,5372),(16,8724,3352,5388)}
    if '--red' in sys.argv:assert best<=14111,'C sum attains 14112'
    print('PASS, C sum reaches 14112 on the full edge')
if __name__=='__main__':main()
