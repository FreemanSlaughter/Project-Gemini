"""Rational upper sum for the half-level, list-sensitive mark inequality."""
from fractions import Fraction as Q
from math import factorial,comb
from pathlib import Path
from functools import lru_cache
import json, argparse

N=360
L=N//12
S=10**15
@lru_cache(None)
def slice_num(k,s):
    # Section density at integer s of the sum of k unit uniforms times (k-1)!
    v=sum((-1)**i*comb(k,i)*(s-i)**(k-1) for i in range(s))
    if v<=0: raise SystemExit('FAIL section volume')
    return v

def check(red):
    rows={}
    def add(k,b,c,num,den):
        count,weight=rows.get((k,b),(0,0))
        rows[k,b]=(count+1,weight+(S*c*num+den-1)//den)
    def rec(k,last,run,firsttwo,low,prod,slack):
        if k>=3:
            base=(k-1)*(k-2)//2
            c=max(base,comb(k,3)-base)
            if not red and k==3 and firsttwo+2<=4*L:
                c=0
            if slack<k:
                add(k,0,c,N*slice_num(k,slack),prod*factorial(k-1))
            if slack>4*L:
                add(k,1,c,N,prod*max(slack-k,4*L))
            if slack>8*L:
                add(k,2,c,N*(slack-8*L),prod*2*(4*L)**2)
        for x in range(last,min(3*L,slack)):
            if any(i+x>=3*L and i+x+j+1<=4*L for i,j in low):
                continue
            new=low+[(i+x,j+1) for i,j in low if i+x<3*L]
            nr=run+1 if x==last else 1
            rec(k+1,x,nr,firsttwo+x if k<2 else firsttwo,new,prod*x*nr,slack-x)
    rec(0,L,0,0,[(0,0)],1,N)
    total=sum(v[1] for v in rows.values())
    if total*1000>=78*S:
        raise SystemExit(f'FAIL small-share tail {total}/{S} >= 78/1000')
    t=Q(1,3)
    loghi=2*(sum(t**(2*j+1)/(2*j+1) for j in range(4))+t**9/9/(1-t*t))
    price=Q(6932,10000)+Q(78,1000)
    floor=1-Q(129,100)*price
    if not (loghi<Q(6932,10000) and floor>Q(1,200)):
        raise SystemExit('FAIL budget')
    def rat(x): return dict(num=x.numerator,den=x.denominator)
    return dict(tier='Rational box sums and elementary combinatorics',
                framework='Full marked sublists below 1/2 with finite total deviation and pinning [1/4,1/3]',
                mesh=N,scale=S,cells=sum(v[0] for v in rows.values()),
                bins=[dict(regular=k,big=b,cells=n,units=w) for (k,b),(n,w) in sorted(rows.items())],
                tail=rat(Q(total,S)),log2_upper=rat(loghi),price=rat(price),floor229=rat(floor))
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--write',action='store_true')
    cli.add_argument('--red',action='store_true')
    args=cli.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=check(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',data['cells'],'boxes, tail',data['tail'],'floor',data['floor229'])
