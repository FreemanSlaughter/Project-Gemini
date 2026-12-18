"""Exact monotone repair of the depth-99 n=40 dual. Standard library only."""
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
from math import factorial,prod,comb
import json,sys
assert __debug__
here=Path(__file__)
def read(q):
    a,b=q['num'],q['den']
    assert type(a)==type(b)==int and b>0
    return Q(a,b)
def dyadic(s):
    m,e=s.split('p')
    z,f=m.split('.')
    return int(z+f,16)*Q(2)**(int(e)-4*len(f))
def parts(n,m=40):
    if not n:
        yield ()
        return
    for a in range(min(n,m),0,-1):
        for b in parts(n-a,a):
            yield (a,)+b
def den(x):
    return prod(i**j*factorial(j) for i,j in Counter(x).items())
def main():
    data=json.loads(here.with_suffix('.json').read_text())
    source=json.loads(here.with_name('r32_uncapped_lo_n40_M1e5.json').read_text())
    assert data['n']==source['n']==40 and data['top']==19
    prefixes=[p for k in range(20) for p in parts(k)]
    cols=list(parts(40))
    assert len(prefixes)==2087 and len(cols)==37338
    dw={x:den(x) for x in cols}
    weights={x:den(x) for x in prefixes}
    y={p:dyadic(source['y_hex'][repr((sum(p),len(p),p[::-1]))]) for p in prefixes}
    scale=max(q.denominator for q in y.values())
    assert all(scale%q.denominator==0 for q in y.values())
    # Residual divided by column weight, multiplied by scale.
    residual={x:-(scale*dw[x]//x[0]) if len(x)==2 else 0 for x in cols}
    for k in range(20):
        rest=[(c,den(c)) for c in parts(40-k)]
        assert sum(Q(1,v) for c,v in rest)==1
        for p in parts(k):
            a=int(y[p]*scale)
            if not a:continue
            d=weights[p]
            for c,v in rest:
                x=tuple(sorted(p+c,reverse=True))
                residual[x]+=a*(dw[x]//(d*v))
    del residual[(40,)]
    bad={x:Q(r,scale) for x,r in residual.items() if r>0}
    assert len(bad)==27
    X={tuple(t['prefix']):read(t['cost']) for t in data['corrections']}
    Z={tuple(t['column']):read(t['weight']) for t in data['witness']}
    assert len(X)==len(Z)==11 and X.keys()<=weights.keys() and Z.keys()<=bad.keys()
    assert min(X.values())>0 and min(Z.values())>0
    if '--red' in sys.argv:del X[(2,)*9]
    if '--red-opt' in sys.argv:Z[(2,)*20]*=2
    def coeff(x,p):
        a=Counter(x)
        return weights[p]*prod(comb(a[i],h) for i,h in Counter(p).items())
    for x,r in bad.items():
        assert sum(coeff(x,p)*v for p,v in X.items())>=r,('unrepaired',x)
    for p in prefixes:
        assert sum(coeff(x,p)*v for x,v in Z.items())<=1,('overpriced',p)
    loss=sum(X.values())
    assert loss==read(data['loss'])==sum(bad[x]*v for x,v in Z.items())
    obj=sum(y[p]/weights[p] for p in prefixes)-loss
    assert obj==read(data['objective'])
    upper=Q(693147180560,10**12)
    # log(2) = 2 atanh(1/3), geometric tail.
    lower=2*sum(Q(1,(2*k+1)*3**(2*k+1)) for k in range(14))
    assert lower+Q(2,29*3**29)*Q(9,8)<upper
    assert obj<Q(5482429832,10**10)*lower
    assert read(data['bound'])==Q(5482429831,10**10)
    assert obj>read(data['bound'])*upper
    if '--red-bound' in sys.argv:assert obj>=Q(548243,10**6)*lower,'old rounded gate fails'
    print('PASS uncapped n=40, 27 violations, 11 repairs and 11 witnesses, V > 0.5482429831')
    print('monotone optimum loss',loss)
if __name__=='__main__':main()
