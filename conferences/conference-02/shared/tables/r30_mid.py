"""Volterra and far charges for any zero-sum vector. See r30_mid.md."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import sys,json,runpy
assert __debug__
base=Path(__file__).resolve()
def src(name):
    f=base.with_name(name)
    if not f.exists():f=base.parents[3]/'shared'/'tables'/name
    return f
m=runpy.run_path(str(src('r28_samples.py')))
far=runpy.run_path(str(src('r30_far.py')))['far_bound']
rat,upper,S,P,Q=[m[k] for k in ('rat','upper','S','P','Q')]
U,K,M=3000,71,24
def weight(i,c):
    return 4*i*sum(F(v,4*i*i-(2*j+1)**2) for j,v in enumerate(c))
def table(cases):
    assert sum(F(801,100)**i/factorial(i) for i in range(40))>U
    assert 2*Q+4/P*F(901,100)<18
    result={}
    allw={}
    for label,(c,cuts) in cases.items():
        assert len(cuts)==5 and all(0<=n<=2*U for n in cuts)
        w=[abs(weight(i,c))/P for i in range(1,2*U+1)]
        allw[label]=[upper(x*(j+1)/2) for j,x in enumerate(w)]
        omitted=2*F(18**K,factorial(K))/(1-F(18,K+1))*sum(upper(x) for x in w)/S
        result[label]=dict(c=c,cuts=cuts,omitted=rat(omitted),far=rat(far(c)[1]),mid={})
    for k,v in m['generate'](M,U,K):
        for label,w in allw.items():
            cuts=cases[label][1]
            ix=cuts[(k-7)//2] if k<=15 else 0
            charge=F(sum(a*b for a,b in zip(v[ix:],w[ix:],strict=True)),S*S)
            result[label]['mid'][str(k)]=rat(F(m['ceil'](charge*10**10),10**10))
    def val(t):return F(t['num'],t['den'])
    for label,row in result.items():
        assert set(map(int,row['mid']))==set(range(7,K+1,2))
        bound=sum(map(val,row['mid'].values()))+val(row['omitted'])
        row['total']=rat(F(m['ceil'](bound*10**8),10**8))
        print(label,'mid,far in 1e-8',*(val(row[key])*10**8//1 for key in ('total','far')))
    return result
if __name__=='__main__':
    low=json.loads(src('r30_low.json').read_text())
    cases={j:(row['c'],[244]*5) for j,row in low.items()}
    if '--red' in sys.argv:assert far(cases['4'][0])[1]<F(209,1000),'far exceeds .209'
    doc=table(cases)
    out=base.with_suffix('.json')
    if '--write' in sys.argv:out.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(out.read_text())
    print('PASS')
