"""Summarize the matched experiment, taking the two arms on each row as a pair."""
from collections import defaultdict
from decimal import Decimal as D
import argparse
import csv
import math
from pathlib import Path
import random
import sys
from design import blocks, bounds, here
from pilot import cuts, original

def read(path):
    with path.open() as f:return list(csv.DictReader(f,delimiter='\t'))

def summarize(scans):
    rows=read(scans)
    base=read(here/'rows.tsv')
    gates={(int(r['wheel']),int(r['row'])):cuts(r) for r in base}
    data=defaultdict(dict)
    for r in rows:
        q,i=int(r['wheel']),int(r['row'])
        key=q,i
        arm=r['policy']
        assert arm in ('control','retuned') and key in gates and arm not in data[key]
        counts=[int(r[k]) for k in ('windows','entered','pass32','pass65','selected','early')]
        assert counts[0]==16384*blocks(q) and counts==sorted(counts,reverse=True) and min(counts)>=0
        assert 0<=int(r['added'])<=counts[4]
        assert float(r['mass'])>0 and float(r['seconds'])>0
        if counts[4]==counts[5]:
            assert int(r['gap'])==int(r['multiplier'])==0
        else:
            assert int(r['gap'])>0 and 1<=int(r['multiplier'])<=counts[0]
        data[key][arm]=r
    assert len(rows)==144 and set(data)==set(gates)
    for key,both in data.items():
        assert set(both)=={'retuned','control'}
        assert len(set(int(r['selected'])-int(r['added']) for r in both.values()))==1
        for k in ('entered','pass32','pass65'):assert int(both['retuned'][k])>=int(both['control'][k])
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('wheel policy windows selected added tests skipped completed mass cpu_seconds per_billion gain_pct low_pct high_pct high_merit gap row multiplier'.split())
    for bound in (*bounds,'all'):
        cohort=sorted(k for k in data if k[0]==bound or bound=='all')
        def total(k,arm):return math.fsum(float(data[i][arm][k]) for i in cohort)
        def rate(arm):return total('mass',arm)/total('seconds',arm)
        # Resample the 12 source rows. Each includes all six wheels for "all".
        parts=[]
        for i in range(1,13):
            subset=[k for k in cohort if k[1]==i]
            parts.append(tuple(math.fsum(float(data[j][a][k]) for j in subset)
                           for a in ('control','retuned') for k in ('mass','seconds')))
        rng=random.Random(419621)
        draw=[]
        for _ in range(6000):
            m,t,n,u=map(math.fsum,zip(*rng.choices(parts,k=12)))
            draw.append(100*(n*t/(m*u)-1))
        draw.sort()
        for arm in ('control','retuned'):
            best=max((data[k][arm] for k in cohort),key=lambda r:D(r['merit']))
            rel=(100*(rate('retuned')/rate('control')-1),draw[149],draw[5849]) if arm=='retuned' else (0.,0.,0.)
            write([bound,arm,*(int(total(k,arm)) for k in ('windows','selected','added','tests','skips')),
                int(total('selected',arm)-total('early',arm)),f'{total("mass",arm):.12g}',
                f'{total("seconds",arm):.8f}',f'{1e9*rate(arm):.8f}',*(f'{v:.5f}' for v in rel),
                *(best[k] for k in ('merit','gap','row','multiplier'))])
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('scans',type=Path,nargs='?',default=here/'pilot.tsv')
    summarize(p.parse_args().scans)
