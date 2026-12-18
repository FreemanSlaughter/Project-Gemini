"""Check the rank comparison and shifted copies in finite families."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as cwr
import sys,json
from pathlib import Path
assert __debug__
def q(x):
    y=Q(x)
    return dict(num=y.numerator,den=y.denominator)
def check():
    # With capacity 10 these two slots attain the universal peak lower bound 8:
    # three copies of 4 force two peaks of at least 4.
    source=[[4,4],[4,1]]
    v=sorted(sum(source,[]),reverse=True)
    if '--red' in sys.argv:
        assert all(x>=4 for x in v),('four peak copies need four large labels',v)
    if '--red-fit' in sys.argv:
        X=[[6,3],[6,3]]
        assert max(map(sum,X))<10
        assert sum(sorted(sum(X,[]))[-2:])<10,'sorted row reaches 12 at strict capacity 10'
    result=[]
    for k in range(2,7):
        types=list(cwr(range(1,5),k))
        cap=4*k+1
        count=tight=mixed=0
        for X in cwr(types,3):
            v=sorted(sum(X,()),reverse=True)
            old=sorted(map(max,X),reverse=True)
            new=v[::k]
            assert all(a<=b for a,b in zip(new,old))
            assert all(sum(v[i:i+k])<cap for i in range(0,len(v),k))
            count+=1
            if sum(old)==sum(new):
                tight+=1
                assert old==new
                mixed+=int(all(min(B)<max(B) for B in X))
                copies=[p for p in old[1:] for _ in range(k)]
                assert len(copies)==2*k
                assert all(a<=b for a,b in zip(copies,v))
        result.append(dict(k=k,cases=count,equal_price=tight,all_mixed_equal=mixed))
    return dict(families=result,ratio=q(Q(7,6)),additive=q(Q(68,6)),strict_capacity=q(10),
                source=[[q(a) for a in B] for B in source],cost=q(8))
if __name__=='__main__':
    data=check()
    path=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
    assert data==json.loads(path.read_text())
    print('PASS',*[sum(f[k] for f in data['families']) for k in ('cases','equal_price','all_mixed_equal')])
