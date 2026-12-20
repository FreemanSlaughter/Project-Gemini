"""Recompute paired metrics and compare the two run orders."""
import csv
from pathlib import Path
import sys
from paired import policies
here=Path(__file__).resolve().parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else here/'paired.tsv'
with source.open() as f: table=list(csv.DictReader(f,delimiter='\t'))
assert len(table)==64
write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
write('bound windows selected new tests skipped stops cpu1 cpu2 seconds fifth_seconds mass rate vs_base surcharge_us wins best_merit gap row m'.split())
for depth,delta,z in policies:
    one,two=([r for r in table if r['bound']==str(depth) and r['pass']==rep] for rep in ['1','2'])
    assert len(one)==len(two)==8 and {int(r['row']) for r in one}==set(range(5,13))
    for x,y in zip(one,two,strict=True):
        assert all(x[k]==y[k] for k in x if k not in ('pass','order','cpu_s','fifth_s'))
        assert int(x['order'])+int(y['order'])==5
        assert int(x['max5'])==((int(x['max196'])-delta)*z+225)//450
    assert sorted(int(r['order']) for r in one)==[1,1,2,2,3,3,4,4]
    def total(rows,name):return sum(float(r[name]) for r in rows)
    cpu1,cpu2=total(one,'cpu_s'),total(two,'cpu_s')
    secs=(cpu1+cpu2)/2
    fifth=total(one+two,'fifth_s')/2
    mass=total(one,'mass')
    rate=mass/secs
    individual=[2*float(x['mass'])/(float(x['cpu_s'])+float(y['cpu_s'])) for x,y in zip(one,two,strict=True)]
    tests=total(one,'tests')
    if depth==0: base,control,m0,t0,c0=rate,individual,mass,secs,tests
    extra=mass/m0*c0-tests
    surcharge=(secs-mass/m0*t0)*1e6/extra if extra>0 else None
    wins=sum(a>b for a,b in zip(individual,control,strict=True))
    best=max(one,key=lambda r:float(r['best_merit']))
    write([depth,*(int(total(one,k)) for k in ['windows','selected','new','tests','skipped','stopped']),
           *(f'{x:.7f}' for x in [cpu1,cpu2,secs,fifth]),f'{mass:.12g}',f'{rate:.12g}',f'{rate/base:.7f}',
           f'{surcharge:.5f}' if surcharge is not None else '-',wins,*[best[k] for k in ['best_merit','gap','row','multiplier']]])
