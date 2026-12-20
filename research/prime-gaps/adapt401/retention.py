"""Reconstruct all earlier 401# certificates independently by ordinary division."""
import math
import sys
import csv
from pilot import HERE,design,limits_for
from pathlib import Path

N=15200
DEPTHS=(16384,32768,65536,196607)
sieve=bytearray([1])*(DEPTHS[-1]+1)
for p in range(2,math.isqrt(DEPTHS[-1])+1):
    if sieve[p]:sieve[p*p::p]=bytes(len(range(p*p,len(sieve),p)))
PS=[p for p in range(2,len(sieve)) if sieve[p]]
WHEEL=[p for p in PS if p<=401]
STEP=math.prod(WHEEL)
def offsets(root):
    for i,line in enumerate((root/'covers8/cover/custom.15200.401').read_text().splitlines(),1):
        c,*res=map(int,line.split())
        b=-sum(v*(STEP//p)*pow(STEP//p,-1,p) for p,v in zip(WHEEL,res,strict=True))%STEP
        assert all(0<=v<p and (b+v)%p==0 for v,p in zip(res,WHEEL,strict=True))
        assert (b+(1+2891*16384)*STEP+N).bit_length()<=569
        yield i,b

def counts(start):
    alive=bytearray([1])*N
    last=1
    for depth in DEPTHS:
        for p in PS:
            if p>depth:break
            if p<=last:continue
            j=-start%p
            alive[j::p]=bytes(len(range(j,N,p)))
        yield sum(alive)
        last=depth

def retention(root):
    B=dict(offsets(root))
    rows=design()
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('run m gap merit depth16 depth32 depth65 depth196 transfer pooled'.split())
    with (root/'frontier/results.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if not r['run'].startswith('d'):continue
            i=int(r['run'][1:])
            m=int(r['multiplier'])
            start=m*STEP+B[i]
            assert start==int(r['first_prime'])-int(r['left_offset'])
            c,*alt=rows[i]
            t=list(counts(start))
            assert t[0]==int(r['survivors'])<=c
            gates=limits_for(c,alt)
            flags=[int(all(x<=y for x,y in zip(t,gates[label],strict=True))) for label in ('transfer','pooled')]
            write([r['run'],m,r['gap'],r['merit'],*t,*flags])

if __name__=='__main__':retention(Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent)
