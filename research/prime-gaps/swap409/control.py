"""Compare one full block on each 401# control row with the unmodified engine."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from common import HERE,FIRST,STEP,N,rows,covers
from scan import run
p=argparse.ArgumentParser()
p.add_argument('mixed',type=Path)
p.add_argument('original',type=Path)
a=p.parse_args()
design=rows(HERE,'rows.tsv')
scans={int(r['row']):r for r in rows(HERE,'scans.tsv')}
print('row first selected early tests skipped emitted')
with TemporaryDirectory() as tmp:
    folder=Path(tmp)
    (folder/'cover').mkdir()
    path=folder/'cover'/f'custom.{N}.401'
    with path.open('w') as f:
        for i,(n,drop,rs) in enumerate(covers(HERE),1):
            if drop==(409,419):print(n,*(v for q,v in rs.items() if q<=401),file=f)
            else:print(file=f)
    for r in design:
        if r['arm']!='401':continue
        i=int(r['row'])
        m=int(scans[i]['m']) or FIRST
        first=FIRST+STEP*((m-FIRST)//STEP)
        x,u=run(a.mixed.resolve(),HERE,r,'cascade',first,1)
        y,v=run(a.original.resolve(),folder,r,'cascade',first,1)
        assert x==y and u[:8]+u[9:]==v[:8]+v[9:]
        print(i,first,u[2],u[10],u[4],u[12],len(x.splitlines()))
