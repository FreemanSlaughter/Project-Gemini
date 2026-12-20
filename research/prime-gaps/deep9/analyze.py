"""Aggregate measured selective-vs-control CPU and sampled probability sums."""
from pathlib import Path
import sys
home=Path(__file__).resolve().parent
def load(source):
    header,*rows=source.read_text().splitlines()
    return [dict(zip(header.split(),r.split(),strict=True)) for r in rows]
table=load(Path(sys.argv[1]) if len(sys.argv)>1 else home/'edge.txt')
model=load(home/'bypass.txt')
print('policy windows selected marked tests skips early cpu1 cpu2 mean_cpu score rate vs_base')
for method,policy in [('base','control'),('edge','selective')]:
    sub=next(r for r in model if r['set']=='test' and r['policy']==policy)
    mass=float(sub['mass'])
    one,two=([r for r in table if r['policy']==method and r['pass']==rep] for rep in ['1','2'])
    assert len(one)==len(two)==6
    for a,b in zip(one,two,strict=True):
        assert all(a[k]==b[k] for k in a if k not in ['pass','cpu_s','order'])
        assert int(a['order'])+int(b['order'])==3
    vals=[sum(int(r[k]) for r in one) for k in ['selected','extra_marked','tests','skips','early']]
    assert vals[0]==int(sub['direct'])+int(sub['retained'])
    assert vals[1]==int(sub['marked'])
    s1,s2=[sum(float(r['cpu_s']) for r in data) for data in (one,two)]
    mean=(s1+s2)/2
    if method=='base':base=mass/mean
    print(method,6*16*16384,*vals,f'{s1:.8f}',f'{s2:.8f}',f'{mean:.8f}',f'{mass:.12g}',f'{mass/mean:.12g}',f'{mass/mean/base:.8f}')
