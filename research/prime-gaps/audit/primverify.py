"""Check the 34913# search ledger and export both endpoints. Use Python >= 3.11."""
import sys, math, re, argparse
from pathlib import Path
from decimal import Decimal as D, localcontext
root=Path(__file__).resolve().parent
def run(redo):
    primes=[p for p in range(2,34914) if all(p%q for q in range(2,math.isqrt(p)+1))]
    assert len(primes)==3726 and primes[-1]==34913
    center=math.prod(primes)
    terms=dict(map(int,s.split()) for s in (root.parent/'oeis/b005235.txt').read_text().splitlines() if s.strip() and not s.startswith('#'))
    assert terms[3726]==185069
    records={int(k):float(m) for k,m,*r in map(str.split,(root.parent/'records/merits.txt').read_text().splitlines())}
    with (root.parent/'records/allgaps.sql').open() as f:
        sizes={int(m[1]) for row in f if (m:=re.match(r'INSERT INTO gaps VALUES\((\d+),',row))}
    if len(sizes)!=130947 or sizes!=set(records):
        raise ValueError('Catalogue snapshots incomplete or inconsistent')
    passes=set()
    fails={}
    for filename in ['combined.log']+[f'backfill{i}.log' for i in range(4)]:
        for line in (root/filename).read_text().splitlines():
            data=re.fullmatch(r'1\^34913([+-]\d+) base=3 pass=([01]) FFT=\d+ maxerr=(\d+\.\d+) last64=([0-9a-f]{16}) time=\d+\.\d+s',line)
            if not data or float(data[3])>=.4: raise ValueError(line)
            x,passed,tag=int(data[1]),int(data[2]),int(data[4],16)
            if passed:
                if tag not in (1,(center+x-1)%2**64): raise ValueError(line)
                passes.add(x)
            elif tag==1: raise ValueError('inconclusive residue at '+str(x))
            else: fails[x]=tag
    assert not passes.intersection(fails) and 1 in fails and -1 in fails
    left=max(x for x in passes if x<0)
    right=min(x for x in passes if x>0)
    assert right==185069
    print('PRP offsets:',sorted(passes))
    print(f'34913# {left} to 34913# + {right}, size {right-left}, prior merit {records.get(right-left,"absent")}')
    with localcontext() as ctx:
        ctx.prec=40
        print('Digits',D(center+left).adjusted()+1,'merit',D(right-left)/D(center+left).ln())
    last=left
    small=[0,0]
    other=[0,0]
    open_offsets=[]
    for line in (root/'sieve34913').read_text().splitlines():
        x,d=map(int,line.split())
        if not left<x<right: continue
        if x!=last+1: raise ValueError('sieve missing offset')
        last=x
        if d:
            if not 2<=d<=10**8 or (center+x)%d: raise ValueError(f'bad divisor at {x}')
            small[x>0]+=1
        elif x in fails:
            if redo:
                r=pow(3,center+x-1,center+x)
                if r==1 or r%2**64!=fails[x]: raise ValueError(f'replay failed at {x}')
            other[x>0]+=1
        else:
            if x<=1: raise ValueError(f'untested offset {x}')
            open_offsets.append(x)
    if last!=right-1: raise ValueError('sieve incomplete')
    print('Through center inclusive, divisors and failed base-3 tests',small[0],other[0])
    print('Above center, divisors and failed base-3 tests',small[1],other[1])
    print('Above center, positions relying on published A005235 search',len(open_offsets))
    print('Used logged FFT residues' if not redo else 'Recomputed logged Fermat residues')
    assert sum(small)+sum(other)+len(open_offsets)==right-left-1
    (root/'upper-unrepeated.txt').write_text(''.join(f'1 34913 {x} 3\n' for x in open_offsets))
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    (root/'prim-endpoints.txt').write_text(f'{center+left}\n{center+right}\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--recompute',action='store_true',help='recompute all lower and +1 Fermat residues in Python (slow)')
    run(p.parse_args().recompute)
