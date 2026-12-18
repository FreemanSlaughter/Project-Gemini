"""Integer replay of discrete alternating extrema. --red asks for earlier success."""
from fractions import Fraction as Q
from math import prod,lcm
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError('assertions required')
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
def check(d,n,ns,early):
    assert len(ns)==d+1 and ns[0]==1 and ns[-1] in (n-1,n)
    assert all(u<v for u,v in zip(ns,ns[1:]))
    assert all((u-j)%2==1 for j,u in enumerate(ns))
    ds=[abs(prod(u-v for v in ns if u!=v)) for u in ns]
    den=lcm(*ds)
    cs=[den//q for q in ds]
    def value(x):
        dif=[x-v for v in ns]
        p=(-1)**d*prod(dif)
        return sum(a*(p//b) for a,b in zip(cs,dif))
    num=value(0)
    assert (num>=2*den)==early
    for j,u in enumerate(ns):
        for x in (u-2,u+2):
            if 1<=x<=n and (not j or x>ns[j-1]) and (j==d or x<ns[j+1]):
                assert (-1)**j*value(x)<=den
    if d<=24:
        for x in range(1,n+1):
            if x not in ns:assert (-1)**(x-1)*value(x)<=den
    s=10**14
    return dict(nodes=ns,lo=rat(Q(num*s//den,s)),hi=rat(Q(-((-num*s)//den),s)))
def verify(rows):
    out=[]
    for d,n,a,b in rows:
        out.append(dict(d=d,N=n,ratio=rat(Q(n,d*d)),before=check(d,n-1,a,True),at=check(d,n,b,False)))
    return out
if __name__=='__main__':
    p=Path(__file__).with_suffix('.json')
    if p.exists():
        data=json.loads(p.read_text())
        rows=[(r['d'],r['N'],r['before']['nodes'],r['at']['nodes']) for r in data]
        assert data==verify(rows)
    else:
        data=verify(json.loads(p.with_name('r27_edge_nodes.json').read_text()))
        p.write_text(json.dumps(data,indent=1)+'\n')
    assert [r['d'] for r in data]==list(range(1,65))+[80,96,128]
    print(len(data),'thresholds.',[(r['d'],r['N']) for r in data[-4:]])
    if '--red' in sys.argv:
        r=data[-1]['before']['lo']
        assert r['num']<2*r['den'],'one fewer test still permits density at least three'
