"""Exact polyline after the first two-floor kink. Requires the earlier grid row generators."""
from fractions import Fraction as Q
from collections import defaultdict,Counter
from pathlib import Path
import sys,importlib.util,json,zlib,base64
assert __debug__
here=Path(__file__)
def read(d):
    a,b=d['num'],d['den']
    assert type(a)==type(b)==int and b>0
    return Q(a,b)
def data(n):
    return json.loads(here.with_name(f'r32_chorus_path{n}.json').read_text())
def model(n):
    name='r31_chorus_prices' if n==160 else 'r32_chorus_weights'
    spec=importlib.util.spec_from_file_location('w',here.with_name(name+'.py'))
    w=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    return w
def lines(doc):
    prev=Q(2716,21098593)
    a=Q(9006854,35616405)
    m=Q(8548,35616405)
    for r in doc:
        t,E,b,k=map(lambda key:read(r[key]),('threshold','error','intercept','slope'))
        assert prev<t and a+m*t==E==b+k*t and k>m
        yield t,E,b,k
        prev,a,m=t,b,k
def actions(doc):
    table=defaultdict(list)
    for i,row in enumerate(doc):
        seen=set()
        for j,z in row['dual']:
            assert type(j)==type(z)==int and 0<=j<740381 and z>0 and j not in seen
            seen.add(j)
            table[j].append((i,z))
    if '--red-dual' in sys.argv:del table[min(table)]
    return table
def verify(n,doc,params):
    w=model(n)
    k=len(doc)
    assert list(lines(doc))==params[:k] and k>0
    scales=[r['scale'] for r in doc]
    samples=[json.loads(zlib.decompress(base64.b64decode(r['numerators_zlib_base64'],validate=True))) for r in doc]
    ts=[t for t,E,b,m in params[:k]]
    for i,(S,X) in enumerate(zip(scales,samples)):
        assert type(S)==int and S>0 and S%ts[i].denominator==0
        assert len(X)==len(w.x) and all(type(z)==int for z in X) and X[0]==params[i][1]*S
    # Independent signed slack checks packed into integer lanes. Nonnegative
    # slack iff the guard bit in every biased lane is set.
    largest=max(max(scales),max(max(map(abs,X)) for X in samples))
    width=largest.bit_length()+5
    def pack(values):return sum(x<<(width*i) for i,x in enumerate(values))
    X=list(map(pack,zip(*samples)))
    scale=pack(scales)
    guard=pack([1<<(width-1)]*k)
    delta=pack([int(S*t) for S,t in zip(scales,ts)])
    if '--red-profile' in sys.argv:delta+=1
    if n==160:
        table=actions(doc)
        first=dict(json.loads(here.with_name('r32_chorus_kink.json').read_text())['dual'])
        first_faces=set()
        rows=[Counter() for i in doc]
        cost=[0]*k
        const=[0]*k
        faces=[set() for i in doc]
    total=charged=idx=holes=moved=0
    for z,c,p,bucket in w.rows():
        total+=1
        assert len(z)<=7 and c in (0,2)
        v=c*scale+w.value(X,z)
        label=None
        if c==2 and not p:
            u=[divmod(-i-1,2) for i in z]
            a,b,d=[j+i for j,i in u]
            if b==2*n//5:
                label=(a,''.join('+-'[i] for j,i in u))
                if a==18*n//160:
                    holes+=1
                    for S,T in zip(scales,samples):
                        assert 21000*(3*S+w.value(T,z))>S,'missing corner lost clearance'
        if label==(19*n//160,'++-'):
            moved+=1
            for i,(S,T) in enumerate(zip(scales,samples)):
                if i+2>=(23 if "--red-delete" in sys.argv else 24):assert 200000*(3*S+w.value(T,z))>S,'late price still active'
        hit=label in ((17*n//160,'-+-'),(19*n//160,'-+-'))
        charged+=hit
        if p:
            assert (guard+X[0]+v)&guard==guard and (guard+X[0]-v)&guard==guard,('pin',z)
        else:
            assert (guard+scale+v-(delta if hit else 0))&guard==guard,('floor',z)
        if n==320:continue
        for sign in ((1,-1) if p else (-1,)):
            if not p and idx in first:first_faces.add(label)
            if idx in table:
                for i,vv in table[idx]:
                    q=sign*vv
                    for j in z:rows[i][abs(j)]+=q if j>0 else -q
                    rows[i][0]-=vv*p
                    cost[i]+=vv*hit
                    const[i]+=q*c-vv*(not p)
                    if not p:faces[i].add(label)
            idx+=1
    assert charged==2 and holes==6 and moved==1 and total=={160:494441,320:3796361}[n]
    if n==160:
        assert idx==740381
        six={(16,'++-'),(17,'-+-'),(19,'-+-'),(19,'++-'),(20,'-++'),(20,'++-')}
        assert first_faces==six
        for i,row in enumerate(doc):
            D=row['dual_scale']
            assert type(D)==int and D>0
            assert rows[i].pop(0)==-D and not any(rows[i].values()),'cancellation failed'
            assert Q(cost[i],D)==params[i][3] and Q(const[i],D)==params[i][2]
            assert faces[i]==(six if i+2<23 else six-{(19,'++-')}),(i+2,faces[i])
    print('grid',n,'through breakpoint',k+1,'at',ts[-1],'tests per profile',total,flush=True)
if __name__=='__main__':
    docs=data(160)
    assert len(docs)==31
    params=list(lines(docs))
    verify(160,docs,params)
    if '--red' in sys.argv:
        t=Q(21,100000)
        _,_,a,k=params[0]
        assert Q(9006854+8548*t,35616405)>=a+k*t,'first line after the kink expires before .00021'
    if '--coarse' not in sys.argv:
        fine=data(320)
        assert len(fine)==len(docs)
        verify(320,fine,params)
    print('PASS')
