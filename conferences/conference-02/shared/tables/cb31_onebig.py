from fractions import Fraction as Q
from pathlib import Path
import argparse,json
def check(red):
    n=120 if red else 1200
    s=10**15
    cnt=cost=0
    for i in range(n//12,n//4):
        for j in range(max(i,n//3-1-i),n//4):
            for k in range(j,min(n//4,2*n//3-i-j)):
                d=i*j*k*max(n//3,n-i-j-k-3)*(6 if i==k else (2 if i==j or j==k else 1))
                cost+=(n*s+d-1)//d
                cnt+=1
    root=Path(__file__).resolve().parent
    old=json.loads((root/'r31_halfmarks.json').read_text())
    tail=sum(Q(b['units'],old['scale']) for b in old['bins'] if b['regular']>=4)
    def get(r): return Q(r['num'],r['den'])
    if get(old['log2_upper'])>=Q(6932,10000) or tail>=Q(148,10000):
        raise SystemExit('FAIL inherited prices')
    if Q(cost,s)>=Q(602,10000):
        raise SystemExit(f'FAIL one-big price {cost}/{s} >= .0602')
    a=Q(7534,10000)
    one=1-Q(1327,1000)*a
    two=1-Q(13,10)*(a+Q(148,10000))
    if one<=0 or two<=0: raise SystemExit('FAIL floor')
    def rat(v): return dict(num=v.numerator,den=v.denominator)
    return dict(tier='Rational box sums and elementary analysis',framework='Full half-level sublist marks with finite deviation, pinning [1/4,1/3]',mesh=n,cells=cnt,one_big=rat(Q(cost,s)),old_tail=rat(tail),floor_four=rat(one),floor_all=rat(two))
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--red',action='store_true')
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',data)
