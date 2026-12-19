"""Check the 2709! evidence. Optionally recompute Fermat residues exactly in Python."""
from pathlib import Path
import re, math, argparse
from decimal import Decimal as D, localcontext

here=Path(__file__).resolve().parent
m=math.factorial(2709)
def read(f):
    for row in (here/f).read_text().splitlines():
        data=re.fullmatch(r'0\^2709([+\-]\d+) base=3 pass=([01]) FFT=\d+ maxerr=(\d+\.\d+) last64=([0-9a-f]{16}) time=\d+\.\d+s',row)
        if not data or float(data[3])>=0.4:
            raise ValueError(f'bad FFT check {row}')
        x,test,tag=int(data[1]),int(data[2]),int(data[4],16)
        if test==0 and tag==1:
            raise ValueError(f'inconclusive residue {x}')
        yield x,test,tag

def verify(full,recompute):
    checked={}
    prps=set()
    for file in ['fac.log','facothers.log']+([f'up{i}' for i in range(4)] if full else []):
        for x,test,tag in read(file):
            if test:
                prps.add(x)
            else:
                checked[x]=tag
    if 174457 not in prps or not any(x<0 for x in prps):
        raise ValueError('missing probable prime')
    low=max(x for x in prps if x<0)
    high=min(x for x in prps if x>0)
    if high!=174457: raise ValueError('upper PRP changed')
    if full and any(low<x<high for x in prps):
        raise ValueError('interior PRP')
    print('2709! offsets',low,high,'gap',high-low)
    with localcontext() as ctx:
        ctx.prec=32
        print('Merit',D(high-low)/D(m+low).ln())
    end=high if full else 1
    factors=0
    witnesses=0
    last=low
    for line in (here/'sieve2709').read_text().splitlines():
        x,d=map(int,line.split())
        if x<=low or x>=end: continue
        if x!=last+1: raise ValueError('offset missing from sieve')
        last=x
        if d:
            if not (2<=d<=10**8 and (m+x)%d==0):
                raise ValueError(f'bad divisor at {x}')
            factors+=1
        else:
            if x not in checked: raise ValueError(f'unresolved offset {x}')
            if recompute:
                residue=pow(3,m+x-1,m+x)
                if residue==1 or residue%(2**64)!=checked[x]:
                    raise ValueError(f'replay failed at {x}')
            witnesses+=1
    if factors+witnesses!=end-low-1: raise ValueError('wrong row count')
    print('Offsets',low+1,'through',end-1,'covered by',factors,'divisors and',witnesses,'Fermat witnesses')
    print('Checked all divisors.', 'Recomputed all residues.' if recompute else 'Used logged residues.')
    if not full: print('Above the factorial this check relies on published OEIS terms.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--full',action='store_true',help='require both sides')
    p.add_argument('--recompute',action='store_true',help='slow exact Fermat replay')
    args=p.parse_args()
    verify(args.full,args.recompute)
