"""Match original and combined 621-bit scanners on predeclared production ranges."""
import argparse
import csv
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess
import sys
HERE=Path(__file__).resolve().parent
WHEELS=(409,419,421,431,433,439)
BLOCKS=8
WINDOWS=BLOCKS*16384

def table(path):
    with path.open() as f:return list(csv.DictReader(f,delimiter='\t'))

def rows(root):
    selected=[r for r in table(root/'accelerated10/plan.tsv') if r['group'] in tuple('cdefgh')]
    conditions={g:(q,16 if q==409 else 12,114689 if q==409 else 262145) for g,q in zip('cdefgh',WHEELS)}
    pending={(g,i) for g,(q,n,m) in conditions.items() for i in range(1,n+1)}
    for r in selected:
        g=r['group']
        q,n,m=conditions[g]
        assert (int(r['wheel']),int(r['first']),int(r['width']))==(q,m,15200) and int(r['blocks'])>=BLOCKS
        pending.remove((g,int(r['row'])))
    assert not pending
    return sorted(selected,key=lambda r:(int(r['row']),int(r['wheel'])))

def run(a,r,exe,blocks):
    gate=[int(r[key]) for key in ['max16','max32','max65','max196']]
    v=[r['width'],r['row'],r['first'],blocks,gate[0],56,'cascade',*gate[1:]]
    proc=subprocess.run([(a.build/exe).resolve(),*map(str,v)],cwd=a.root/'accelerated10',
                        env=dict(os.environ,GAP_WHEEL=r['wheel']),text=True,capture_output=True,check=True)
    log=proc.stderr
    fields=log.splitlines()[-1].split()
    assert int(fields[0])==16384*blocks and fields[13:19:2]==['entered','pass32','pass65']
    return proc.stdout,re.sub(r' best [0-9.e+-]+s',' best',log),fields

def options():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=HERE.parent)
    p.add_argument('--build',type=Path,default=HERE/'build')
    p.add_argument('--pass-id',type=int,choices=(1,2),default=1)
    p.add_argument('--archive',type=Path,help='Write normalized counters and all emitted pairs as JSON lines')
    return p.parse_args()

if __name__=='__main__':
    a=options()
    import json
    archive=a.archive.open('w') if a.archive else None
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('group wheel row first pass original_first windows entered pass32 pass65 selected early tests skipped best gap m sha256 original_s fused_s'.split())
    for r in rows(a.root):
        old_first=(int(r['row'])+a.pass_id+WHEELS.index(int(r['wheel'])))%2==0
        results={e:run(a,r,e,BLOCKS) for e in (('compact','fused') if old_first else ('fused','compact'))}
        raw,log,v=results['compact']
        assert (raw,log)==results['fused'][:2]
        best=max(((float(f[0]),int(f[1]),int(f[5])) for f in map(str.split,raw.splitlines())),default=(0,0,0))
        digest=sha256((raw+'\0'+log).encode()).hexdigest()
        write([r['group'],r['wheel'],r['row'],r['first'],a.pass_id,int(old_first),WINDOWS,
               *v[14:19:2],v[2],v[10],v[4],v[12],*best,digest,v[8][:-1],results['fused'][2][8][:-1]])
        if archive:
            print(json.dumps({'group':r['group'],'row':int(r['row']),'counters':log.splitlines(),'pairs':raw.splitlines()},separators=(',',':')),file=archive,flush=True)
        sys.stdout.flush()
    if archive:archive.close()
