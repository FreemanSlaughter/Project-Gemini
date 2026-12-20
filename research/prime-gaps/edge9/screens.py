"""Replay the selective search with both vectorized and GMP screens."""
from replay import parse,groups,here,run
import csv

a=parse()
with (here/'verified.txt').open() as f:
    best={(int(r['wheel']),int(r['row']),int(r['m']),int(r['gap']),int(r['lower_prime']))
          for r in csv.DictReader(f,delimiter=' ')}
print('wheel row first selected marked tests skips early m gap')
for p,i,m,g,lo in sorted(best):
    _,n,_,first,cuts=next(g for g in groups() if (g[0],g[2])==(p,i))
    first+=16384*((m-first)//16384)
    group=(p,n,i,first,cuts)
    t,out=run(a,group,'edge',blocks=1)
    v,ref=run(a,group,'ref',blocks=1)
    assert t[:8]+t[9:]==v[:8]+v[9:] and out==ref
    assert any((int(r[5]),int(r[1]),int(r[2]))==(m,g,lo) for r in out)
    print(p,i,first,t[2],t[20],t[4],t[12],t[10],m,g,flush=True)
