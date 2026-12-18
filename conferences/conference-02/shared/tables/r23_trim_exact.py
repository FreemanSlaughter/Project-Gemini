"""Exact long pairs after trimming the signed-prime tuple of Giraudin 2611.00516v2.
Run python3 r23_trim_exact.py 2611.00516v2.zip [output.json].
The tuple description and admissibility in that preprint are assumed.
Use the exact raw allowances from r23_trim.json (same trims).
"""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from zipfile import ZipFile
import json,sys
import numpy as np
from r23_trim import sieve,count
assert __debug__
def lists(archive):
    with ZipFile(archive) as z:
        raw=z.read('anc/h5_removed.csv')
    assert sha256(raw).hexdigest()=='65286bf5bbd92c12611e44d39d700ff02a6020382419dfea40c34943b9524db0'
    rem=np.array(raw.splitlines()[1:],dtype=np.int64)
    assert len(rem)==158382 and np.all(np.diff(rem)>0)
    x,y,w=2427786701,2391510637,3200000
    assert x-w>234360000 and y-w>234360000
    def side(top,r):
        p=sieve(top-w,top)
        return np.setdiff1d(p,r,assume_unique=True)
    a,b=side(x,-rem),side(y,rem)
    assert (a[-1],b[-1])==(x,y)
    assert count(a,b,4817211684)==4672314941
    return a,b,x+y-w

def shortest(a,b,lo,i,j,budget):
    assert 0<=i<len(a) and 0<=j<len(b)
    l,h=a[:len(a)-i],b[:len(b)-j]
    hi=int(l[-1]+h[-1])
    assert lo%2==0 and hi%2==0 and count(l,h,lo)>budget
    while hi-lo>2:
        D=(hi+lo)//4*2
        if count(l,h,D)>budget:lo=D
        else:hi=D
    return hi,count(l,h,hi),count(l,h,lo)

def verify(archive,source):
    a,b,lo=lists(archive)
    out={}
    for up in (0,1):
        label=f'm5_{up}_'
        def get(q):
            x=source[label+q]
            return F(int(x['num']),int(x['den']))
        i,j,D=map(get,('i','j','D'))
        assert i.denominator==j.denominator==D.denominator==1
        A,C=get('Alo'),get('Chi')
        budget=int(get('budget'))
        assert budget*C<A<(budget+1)*C
        span,n,red=shortest(a,b,lo,int(i),int(j),budget)
        assert n*C<A<red*C and span<D
        print(label,i,j,span,n,red,budget,A*10**15,C*10**24,(A-n*C)*10**24)
        out.update({label+key:F(v) for key,v in dict(i=i,j=j,D=span,B=n,redB=red,Alo=A,Chi=C,budget=budget,margin=A-n*C,red_margin=A-red*C).items()})
    return out

if __name__=='__main__':
    table=Path(__file__).with_name('r23_trim.json')
    src=json.loads(table.read_text())['rationals']
    data=verify(sys.argv[1],src)
    rows={k:dict(num=v.numerator,den=v.denominator) for k,v in data.items()}
    if len(sys.argv)>2:
        Path(sys.argv[2]).write_text(json.dumps(dict(tier='Exact rational counts on preprint inputs',framework='Giraudin signed-prime parent, Kapila support, same endpoints and deletions as r23_trim. Red control at D-2.',rationals=rows),indent=2)+'\n')
