"""Independently repeat eight fully sieved intervals at a bound below every maximum."""
from pathlib import Path
import subprocess,sys
here=Path(__file__).resolve().parent
cmd=Path(sys.argv[1]).resolve()
for line in (here/'full.txt').read_text().splitlines():
    if not line.startswith('interval'):continue
    _,start,stop,count,first,last,gap,p=line.split()
    # Including the first and last prime of the block limits checking to internal gaps.
    limit=700
    run=subprocess.run([cmd,first,last,str(limit)],text=True,check=True,capture_output=True)
    data=run.stdout.splitlines()
    assert data[0]==f'CHAIN {first} {last} {limit}'
    events=[]
    for row in data[1:-1]:
        label,g,a,b=row.split()
        assert label=='GAP' and int(first)<=int(a)<int(b)<=int(last) and int(g)==int(b)-int(a)>limit
        events.append((int(g),int(a)))
    assert max(v for v,a in events)==int(gap)
    assert min(a for v,a in events if v==int(gap))==int(p)
    assert data[-1].startswith(f'DONE through {last} links ')
    print(first,last,len(events),p,gap,*data[-1].split()[3:9],flush=True)
