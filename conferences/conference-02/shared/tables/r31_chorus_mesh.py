"""Integer affine-mesh certificates, Python 3 -I, beside r31_echo_quarter.py."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import importlib.util, json, sys
assert __debug__
here=Path(__file__)
def frac(z):return Q(z['num'],z['den'])
def rat(x):return {'num':x.numerator,'den':x.denominator}
def dual(d,red=False):
    n=d['n']
    assert n%20==0
    m=n//2
    C=P=centers=0
    a=Counter()
    def pin(i):return n<=4*i and 10*i<3*n
    def D(i,j,c,r,s,w):
        assert 0<=i<m and 0<=j<m and i+j+c<m
        assert c in (0,1) and r in (0,1) and s in (0,1) and c<=r+s<=c+1
        if (i,r)>(j,s):i,j,r,s=j,i,s,r
        a[i,j,c,r,s]+=w
    for t,w in d['rows']:
        assert type(w)==int and w
        constant=0
        if len(t)==2 and type(t[0])==int:
            i,r=t
            assert 0<=i<m and r in (0,1)
            a[i,r]+=2*w
            hit=pin(i)
        elif len(t)==5:
            i,j,c,r,s=t
            D(*t,2*w)
            hit=any(map(pin,(i,j,i+j+c)))
        elif len(t)==2:
            X,r=t
            assert len(X)==len(r)==3 and all(0<=i<m for i in X)
            assert all(u in (0,1) for u in r) and sum(X)+sum(r)==n and 0<sum(r)<3
            for i,u in zip(X,r):a[i,u]-=2*w
            constant=4
            hit=any(map(pin,X))
        else:
            X,bits,r=t
            f=n-sum(X)
            assert len(X)==4 and all(0<=i<m for i in X) and f in (1,2,3)
            assert len(bits)==3 and set(bits)<={0,1}
            if r is None:
                assert f==2
                if red:continue
                centers+=1
            else:assert len(r)==4 and set(r)<={0,1} and sum(r)==f
            hit=any(map(pin,X))
            def U(i,q,coef):
                if r is None:
                    a[i,0]+=coef
                    a[i,1]+=coef
                else:a[i,r[q]]+=2*coef
            for q,i in enumerate(X):U(i,q,w)
            for p,q in combinations(range(4),2):
                c=bits[q-1] if p==0 else f-1-bits[5-p-q]
                assert c in (0,1)
                if r is not None:assert c<=r[p]+r[q]<=c+1
                i,j=X[p],X[q]
                if i+j+c>=m:continue
                hit |= pin(i+j+c)
                U(i,p,-w)
                U(j,q,-w)
                if r is None:
                    D(i,j,c,0,1,-w)
                    D(i,j,c,1,0,-w)
                else:D(i,j,c,r[p],r[q],-2*w)
        C+=constant*w
        if hit:P+=2*abs(w)
        else:
            assert w<0
            C+=2*w
    residual=[(k,v) for k,v in a.items() if v]
    assert not residual, ('uncancelled mesh coefficient',residual[:2])
    assert centers and P>0 and Q(C,P)==frac(d['bound'])>Q(351,1388)
    return len(d['rows']),centers,Q(C,P)

if __name__=='__main__':
    data=json.loads(here.with_suffix('.json').read_text())
    lower={}
    for d in data['dual']:
        count,centers,q=dual(d,'--red' in sys.argv or '--red-'+str(d['n']) in sys.argv)
        print(d['n'],'bins, rows',count,'centers',centers,'lower',q)
        lower[d['n']]=q
    assert lower=={40:Q(5871,23210),80:Q(680690,2691601),
                  120:Q(271965001,1075427966),160:Q(8851622960,35002130829)}
    spec=importlib.util.spec_from_file_location('quarter',here.with_name('r31_echo_quarter.py'))
    v=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v)

    assert [2*len(d['U']) for d in data['profiles']]==[40,80,120,160]
    for d in data['profiles']:
        n=2*len(d['U'])
        if '--red-upper' in sys.argv and n==40:
            d['U'][n//4][0]=d['scale']
        got=v.evaluate(d)
        assert all(frac(q)>=0 for q in got['minimum_density'].values())
        peak=max(map(frac,got['max_error'].values()))
        assert peak==lower[n],('peak',peak,lower[n])
        assert json.loads(json.dumps(got))==d['result'] and peak==frac(d['bound'])
        print('PASS',n,'upper',peak,got['counts'])
    assert 0<peak-Q(351,1388)<Q(628,10**8)
    print('gap',peak-Q(351,1388))
