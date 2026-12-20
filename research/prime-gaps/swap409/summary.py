"""Aggregate matched 401#, one-swap and two-swap outcomes and paired uncertainty."""
import math,random,sys
from collections import Counter
from common import HERE,ARMS,FIRST,LAST,rows

design=rows(HERE,'rows.tsv')
repeat='--repeat' in sys.argv
arms=ARMS[:2] if repeat else ARMS
scans=rows(HERE,'repeat-scans.tsv' if repeat else 'scans.tsv')
assert len(design)==60 and len(scans)==20*len(arms)
assert {int(d['row']) for d in scans}=={int(d['row']) for d in design if d['arm'] in arms}
n=20
parents=range(1,n+1)
byarm={arm:{} for arm in arms}
for r in scans:
    index=int(r['row'])-1
    d=design[index]
    assert all(d[k]==r[k] for k in ('row','parent','arm'))
    assert 0<=int(r['early'])<=int(r['selected'])<=int(r['pass65'])<=int(r['pass32'])<=int(r['entered'])<=LAST-FIRST+1
    data=byarm[r['arm']]
    i=int(r['parent'])
    assert i not in data
    data[i]={**d,**r}
for i in parents:
    assert {int(byarm[arm][i]['first_slot']) for arm in arms}==set(range(1,1+len(arms)))
def sumkey(d,key):
    return math.fsum(float(r[key]) for r in d.values())

print('arm windows mean_offsets design_score entered pass32 pass65 selected early tests skipped mass seconds1 seconds2 mean_cpu rate_per_billion_seconds best_gap best_merit row m')
for arm,d in byarm.items():
    best=max(d.values(),key=lambda r:float(r['merit']))
    x,y=sumkey(d,'time1'),sumkey(d,'time2')
    mass=sumkey(d,'mass')
    seconds=(x+y)/2
    print(arm,n*(LAST-FIRST+1)//(2 if repeat else 1),f"{sumkey(d,'offsets')/n:.3f}",f"{sumkey(d,'score')/n:.10g}",
          *(int(sumkey(d,k)) for k in ['entered','pass32','pass65','selected','early','tests','skipped']),
          f'{mass:.12g}',f'{x:.6f}',f'{y:.6f}',f'{seconds:.6f}',f'{mass*1e9/seconds:.8f}',
          *(best[k] for k in ['gap','merit','row','m']))

print('arm1/arm2 design_ratio mass_ratio cpu_ratio rate_ratio rate_pass1 rate_pass2 mass_low mass_high rate_low rate_high design_wins mass_wins')
for left,right in [('409','401'),('419','401'),('419','409')]:
    if left not in arms:continue
    d,e=byarm[left],byarm[right]
    rng=random.Random(401409419)
    def ratio(key):return sumkey(d,key)/sumkey(e,key)
    def wins(key):return sum(float(d[i][key])>float(e[i][key]) for i in parents)
    def times(z):return [float(z[i]['time1'])+float(z[i]['time2']) for i in parents]
    metrics=[[float(z[i]['mass']) for i in parents] for z in [d,e]]+[times(d),times(e)]
    def rates(ids):
        a,b,c,f=[math.fsum(data[i] for i in ids) for data in metrics]
        return a/b,(a/b)*(f/c)
    m,r=rates(range(n))
    sample=[rates(rng.choices(range(n),k=n)) for _ in range(10000)]
    bounds=[]
    for j in range(2):
        tab=sorted(s[j] for s in sample)
        bounds.extend((tab[249],tab[9749]))
    print(left+'/'+right,*(f'{v:.8f}' for v in [ratio('score'),m,m/r,r,m/ratio('time1'),m/ratio('time2'),*bounds]),wins('score'),wins('mass'))
for arm in arms:
    choices=Counter((int(r['omit1']),int(r['omit2'])) for r in byarm[arm].values())
    print('omissions',arm,*(f'{a}+{b}={v}' for (a,b),v in sorted(choices.items())))
