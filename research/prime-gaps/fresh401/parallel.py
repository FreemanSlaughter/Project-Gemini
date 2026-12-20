"""Compare the new 401# coordinates to concurrent 367#, 409# and larger rows."""
from pathlib import Path
from math import prod,gcd
import sys,csv
here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent
campaign=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'accelerated10'
sys.path.insert(0,str(root/'pursuit'))
from review import PRIMES
def origins(path):
    ps=[q for q in PRIMES if q<=int(path.suffix[1:])]
    mod=prod(ps)
    terms=[(mod//q)*pow(mod//q,-1,q) for q in ps]
    def origin(line):return -sum(x*t for x,t in zip(map(int,line.split()[1:]),terms,strict=True))%mod
    return mod,[origin(l) for l in path.read_text().splitlines()]
path=here/'cover/custom.15200.401'
assert path.read_bytes()==(campaign/'cover'/path.name).read_bytes()
A,B=origins(path)
assert len(B)==33
beyond=Path(sys.argv[3]).resolve() if len(sys.argv)>3 else root/'beyond10'
with (campaign/'plan.tsv').open() as f:
    plan=list(csv.DictReader(f,delimiter='\t'))
kept={int(r['row']) for r in plan if r['group']=='b'}
assert kept==set(range(1,34))-{2}
c1,=[r for r in plan if r['group']=='c' and r['row']=='1']
files=[campaign/'cover/custom.13800.367',campaign/'cover/custom.15200.409',*(beyond/'cover'/f'custom.15200.{n}' for n in (419,421,431,433,439,443))]
for file in files:
    C,D=origins(file)
    g=gcd(A,C)
    if file.suffix=='.409':
        assert C==409*A and D[0]-B[1]==105*A
        low=int(c1['first'])
        high=min(low+16384*int(c1['blocks'])-1,(2891*16384-105)//409)
        assert low<=high
        print('Excluded b2 overlaps c1 at 409# multipliers',low,'through',high,'windows',high-low+1)
    dist=min(min((x-y)%g,(y-x)%g,(x+y)%g,(-x-y)%g) for i,x in enumerate(B,1) if i in kept for y in D)
    assert dist>10**6
    print(file.name,len(D),'comparisons',len(kept)*len(D),'minimum projected separation',dist)
