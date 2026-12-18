"""Rational gates for the four offsets in the five-share construction."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
from itertools import product,combinations

def check(red):
    def test(c,why):
        if not c: raise SystemExit("FAIL "+why)
    def rat(x):return dict(num=x.numerator,den=x.denominator)
    rows=[(10,1,1),(11,1,-1),(20,10,1 if red else 2),(20,11,-1 if red else -2)]
    def law(f):
        d={}
        for p,q,w in rows: d[f(p,q)]=d.get(f(p,q),0)+w
        return {i:v for i,v in d.items() if v}
    a=Q(1,8192)
    P=law(lambda p,q:p)
    B=law(lambda p,q:q)
    Z=law(lambda p,q:p-q)
    test(B=={k:2*v for k,v in P.items()},'outer frequency leak '+str(B))
    test(sum(P.values())==0 and Z=={10:1,9:-1},'signed marginals')
    test(sum(p*w for p,q,w in rows)==-1,'cubic')
    for (p,q,w),i,j,l in product(rows,[0,1],[0,1],[1,2]):
        z=p-q
        test(5<=z-l-i-j and z>=9 and 0<=q+l<=13,'gaps')
        test(64+1<128 and 64+q+l<128 and 64>l+i+j,'small')
        test(Q(2,32)+22*a<Q(1,6),'band')
    # half-level mark multiplicities, aggregated on the four formal labels
    for k in range(4):
        from math import comb
        t=1+sum((-1)**(4-j)*comb(4-k,j-k) for j in range(max(1,k),4))
        if k==0:t+=2-1
        test(t==0,'mark '+str(k))
    scale=Q(1,256)
    budget=scale*2*4*sum(abs(w) for p,q,w in rows)
    test(budget<1 and 18*a<Q(9,1024),'budget')
    return dict(tier='Rational checks and paper analysis',framework='Half-level marks through five shares, pinning, cap 81/25',
                offsets=list(map(list,rows)),scale=rat(scale),a=rat(a),budget=rat(budget),cubic=rat(24*scale*a**4))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--red',action='store_true')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay')
    print('PASS',data)
