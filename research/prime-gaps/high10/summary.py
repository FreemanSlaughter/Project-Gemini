"""Matched comparisons for the 439# and nonconsecutive-wheel trials."""
from collections import defaultdict
import math,random
from design import HERE,table,WINDOWS

ARMS=('base','pair','beam')
def load(timings=False):
    rows=table(HERE/'rows.tsv')
    scan=table(HERE/'pilot.tsv')
    assert len(rows)==len(scan)==60
    if timings:
        second=table(HERE/'reverse.tsv')
        for r,s in zip(scan,reversed(second),strict=True):
            assert r['row']==s['row'] and r['arm']==s['arm']
            r['first']=r['cpu']
            r['second']=s['cpu']
            r['cpu']=(float(r['cpu'])+float(s['cpu']))/2
    merged=[{} for _ in range(20)]
    for s in scan:
        r=rows[int(s['row'])-1]
        assert all(r[k]==s[k] for k in ('row','parent','arm'))
        assert WINDOWS>=int(s['entered'])>=int(s['pass32'])>=int(s['pass65'])>=int(s['selected'])>int(s['rejected'])
        merged[int(s['parent'])-1][s['arm']]={**r,**s}
    for group in merged:
        assert set(group)==set(ARMS)
        assert len({(r['origin'],r['new211']) for r in group.values()})==1
    return merged

def score(a,b,groups,cost="cpu"):
    return tuple(math.fsum(float(row[arm][field]) for row in groups) for arm in (a,b) for field in ('expected',cost))
def ratio(sample):
    w,t,u,s=sample
    return w*s/(u*t)
def compare(a,b,groups):
    total=score(a,b,groups)
    clusters=defaultdict(list)
    for group in groups:clusters[group[a]['origin']].append(group)
    assert len(clusters)==11
    totals=[score(a,b,pool) for pool in clusters.values()]
    rng=random.Random(211449)
    samples=[]
    for _ in range(10000):
        sample=rng.choices(totals,k=len(totals))
        samples.append(ratio(tuple(map(math.fsum,zip(*sample)))))
    samples.sort()
    omit=[ratio(tuple(x-y for x,y in zip(total,t))) for t in totals]
    higher=sum(float(row[a]['expected'])>float(row[b]['expected']) for row in groups)
    print(a+'/'+b,higher,*(f'{x:.8f}' for x in [total[0]/total[2],ratio(total),ratio(score(a,b,groups,'first')),ratio(score(a,b,groups,'second')),samples[249],samples[9749],min(omit),max(omit)]))

def main():
    groups=load(True)
    print('arm windows mean_count mean_design_mass entered pass32 pass65 selected early tests skipped expected cpu_first cpu_second cpu_sec expected_per_sec row m gap merit')
    for arm in ARMS:
        rows=[g[arm] for g in groups]
        def total(key):return math.fsum(float(r[key]) for r in rows)
        best=max(rows,key=lambda r:float(r['merit']))
        print(arm,WINDOWS*len(rows),f'{total("count")/len(rows):.2f}',f'{total("mass")/len(rows):.12g}',
              *(int(total(k)) for k in ['entered','pass32','pass65','selected','rejected','tests','skipped']),
              f'{total("expected"):.12g}',f'{total("first"):.8f}',f'{total("second"):.8f}',f'{total("cpu"):.8f}',f'{total("expected")/total("cpu"):.12g}',
              *(best[k] for k in ['row','best_m','gap','merit']))
    print('comparison parents_higher mass_ratio rate_ratio ratio_first ratio_second cluster_q025 cluster_q975 omit_min omit_max')
    for a,b in [('pair','base'),('beam','base'),('beam','pair')]:compare(a,b,groups)
if __name__=='__main__':main()
