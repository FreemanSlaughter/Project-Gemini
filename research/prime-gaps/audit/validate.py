"""Audit base-3 Fermat witnesses and small proper divisors for G = 174228."""
import re
from pathlib import Path
from decimal import Decimal,localcontext
here=Path(__file__).parent
def check():
    low,high=-100299,73929
    interior=set(range(low+1,high))
    checked=set()
    for row in (here/'sieve9225').read_text().splitlines():
        x,d=map(int,row.split())
        if d:
            if d<2 or d>10**9 or (pow(10,9225,d)+x)%d:
                raise ValueError(f'bad factor at {x}')
            checked.add(x)
    print(len(checked), 'proper divisors checked')
    errors=[]
    for i in range(4):
        for line in (here/f'check{i}').read_text().splitlines():
            m=re.fullmatch(r'10\^9225([+\-]\d+) base=3 pass=0 FFT=\d+ maxerr=(\d+\.\d+) last64=([0-9a-f]{16}) time=\d+\.\d+s',line)
            if not m: raise ValueError(f'check manually: {line}')
            x,err,t=int(m[1]),float(m[2]),int(m[3],16)
            if x in checked or err>=.4 or t==1:
                raise ValueError(f'duplicate offset, large error or inconclusive residue at {x}')
            errors.append(err)
            checked.add(x)
    print(len(errors), 'Fermat witness records, maximum roundoff', max(errors))
    if checked != interior:
        raise ValueError(f'{len(checked^interior)} unresolved or extraneous rows')
    print('All',len(interior),'interior numbers covered. Use replay.cpp to recompute the residues.')
    with localcontext() as ctx:
        ctx.prec=40
        print('Merit',Decimal(high-low)/Decimal(10**9225+low).ln())
if __name__=='__main__': check()
