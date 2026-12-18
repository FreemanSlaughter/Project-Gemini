import importlib.util
from collections import Counter
from pathlib import Path
from fractions import Fraction as Q
import json,sys
assert __debug__
src=Path(__file__).resolve()
def read_matrix():
    spec=importlib.util.spec_from_file_location('weights',src.with_name('r32_chorus_weights.py'))
    w=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    act,small,total=w.active()
    assert len(act)==30311 and small>0 and total==3796361
    table={}
    for z,s,p,k in act:
        if not p and not k:continue
        a=Counter()
        for i in z:
            a[abs(i)]+=s if i>0 else -s
        if p:a[0]-=1
        key=tuple(sorted((i,x) for i,x in a.items() if x))
        label=''
        if k:
            assert s==-1 and not p and len(z)==3 and all(-320<=i<0 for i in z)
            coords=[divmod(-i-1,2) for i in z]
            assert [u+v for u,v in coords]==[k,128,192-k]
            label=str(k)+''.join('+-'[v] for u,v in coords)
        assert table.setdefault(key,label)==label
    while True:
        pos=set(); neg=set()
        for key in table:
            for j,t in key:(pos if t>0 else neg).add(j)
        drop=(pos^neg)-{0}
        if not drop:break
        table={k:v for k,v in table.items() if all(i not in drop for i,_ in k)}
    return sorted(table.items())

# Uses the four aggregate prices proved by r32_chorus_weights.
from itertools import combinations
from hashlib import sha256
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
def vertices(H):
    out=set()
    for (a,b,c),(u,v,w) in combinations(H,2):
        d=a*v-b*u
        if d==0:continue
        x,y=Q(c*v-b*w,d),Q(a*w-c*u,d)
        if all(i*x+j*y<=k for i,j,k in H):out.add((x,y))
    return out
def verify(W,doc):
    assert len(W)==6804
    unit=58829187
    labels={v for k,v in W if v}
    assert labels=={'32++-','40++-','40-++'}|{j+s for j in ('34','38') for s in ('++-','-++','-+-')}
    cuts=[({'40++-':1},3322),({'40++-':-1},-3322),({'38-+-':1,'38++-':-5},4500)]
    joint=[(-14,-9,-19224),(-7,-6,-11040),(-22,-27,-39636)]
    cuts.extend(({'34++-':a,'38++-':b},c) for a,b,c in joint)
    assert len(doc['upper'])==len(cuts)
    for row,(obj,bound) in zip(doc['upper'],cuts):
        assert obj==row['linear'] and bound==read(row['bound'])
        L,y=sparse(row['dual'])
        for key,tag in W:
            assert sum(v*y.get(j,0) for j,v in key)>=obj.get(tag,0)*L
        assert -unit*y[0]==bound*L
    samples=[]
    for row in doc['examples']:
        L,a=sparse(row['weights'])
        residual=Counter()
        pr=Counter()
        for k,w in a.items():
            assert w>0
            key,tag=W[k]
            for j,v in key:residual[j]+=w*v
            if tag:pr[tag]+=w
        assert residual.pop(0)==-unit*L and not any(residual.values())
        vals={t:Q(pr[t],L) for t in labels}
        assert vals=={k:read(v) for k,v in row['prices'].items()}
        assert vals['32++-']==1126690 and vals['40++-']==3322 and vals['40-++']==12062
        assert all(sum(v for t,v in vals.items() if t.startswith(j))==8740 for j in ('34','38'))
        samples.append(vals)
    tri=[(-1,0,0),(0,-1,0),(1,1,8740)]
    box=tri[:2]+[(1,0,8740),(0,1,8740)]
    for x,y,H,n in [('34++-','34-+-',tri,3),('38++-','38-+-',tri+[(-5,1,4500)],4),
                    ('34++-','38++-',box+joint,7)]:
        V=vertices(H)
        assert len(V)==n and V<={(d[x],d[y]) for d in samples}
        print(x,y,len(V),'vertices attained')
    if '--red' in sys.argv:
        assert all(d['38-+-']<=8033 for d in samples),'24100/3 exceeds 8033'
    if '--red-joint' in sys.argv:
        assert all(7*d['34++-']+6*d['38++-']>=11041 for d in samples),'the joint price reaches 11040'
    if '--red-split' in sys.argv:
        assert all(d['40++-']==d['40-++'] for d in samples),'unequal forced prices at 40'
if __name__=='__main__':
    for name,digest in [('r32_chorus_hole.json','606108c4a33766b2514a1a804472640f3171b3a6608ceb512df9430ea926cc13'),
                        ('r32_chorus_weights.py','096b2ccd00efe1db3fd4fc245c0504557e7a9cdb27bb7338601f87715cc7abde')]:
        assert sha256(src.with_name(name).read_bytes()).hexdigest()==digest
    verify(read_matrix(),json.loads(src.with_suffix('.json').read_text()))
    print('PASS')
