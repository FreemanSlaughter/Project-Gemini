"""Match both archived winners to their search rows and replay their primality and compositeness proofs."""
import sys
from pathlib import Path
from decimal import Decimal as D
from csv import DictReader
import subprocess
from pilot import HERE,design,limits_for
from retention import STEP,N,offsets,counts

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else HERE.parent
B=dict(offsets(root))
with (HERE/'summary.tsv').open() as f:
    summary={r['policy']:r for r in DictReader(f,delimiter='\t')}
for name in ['base','transfer','pooled']:
    r=summary[name]
    i,m,g=map(int,[r[t] for t in ('row','m','gap')])
    path=(root/'frontier/proofs'/f'd{i}-{m}') if name=='base' else HERE/'staged'
    with path.with_suffix('.tsv').open() as f:
        kind,lo,length=f.readline().split()
    assert kind=='gap-v1' and int(length)==g
    start=STEP*m+B[i]
    left=int(lo)-start
    assert left<N//2<=left+g
    merit=D(g)/D(lo).ln()
    assert abs(merit-D(r['merit']))<D('1e-9')
    c,*alt=design()[i]
    cnt=tuple(counts(start))
    assert all(k<=limit for k,limit in zip(cnt,limits_for(c,alt)[name],strict=True) if limit)
    subprocess.run([sys.executable,root/'verify/replay.py',path.with_suffix('.tsv'),path.with_suffix('.json')],
                   check=True,stdout=subprocess.DEVNULL)
    print(name,i,m,g,f'{merit:.12f}',left,left+g,*cnt)
