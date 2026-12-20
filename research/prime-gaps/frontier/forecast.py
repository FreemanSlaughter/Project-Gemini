"""Re-evaluate four fixed samples per row for a range of merit thresholds."""
from pathlib import Path
import csv
import subprocess
import sys
import tempfile
import math
from groups import GROUPS
from scan import HERE,ROOT,arguments
from estimate import BLOCKS,SAMPLES
sys.path.insert(0,str(ROOT/'filter5'))
from build import generate

LEVELS=('24','25','26','27','28','29','30.188030432268305','32','34.305850937076201','36','38','40','42.540184521013998')

def build(exe,p):
    profile=(ROOT/'filter5/profile.hpp').read_text()
    # Keep the same conditional model and extend its threshold vector.
    left=profile.index('#ifdef INCLUDE24')
    right=profile.index(' struct Stat',left)
    profile=profile[:left]+f'static constexpr int targets={len(LEVELS)};\n'+profile[right:]
    left=profile.index('   gap[0]=')
    right=profile.index('   int radius=',left)
    profile=profile[:left]+''.join(f'   gap[{i}]=1+int({t}*ln);\n' for i,t in enumerate(reversed(LEVELS)))+profile[right:]
    left=profile.index('   cout<<"cut prefix')
    right=profile.index('   Stat acc;',left)
    profile=profile[:left]+'   cout<<setprecision(14);\n'+profile[right:]
    engine=ROOT/'highengine'
    src=generate((engine/'search.cpp').read_text()).replace('#include "profile.hpp"',profile)
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',engine,
                    '-DPROFILE331','-DMEASURE',f'-DPRIMORIAL_BOUND={p}',
                    '-x','c++','-','-o',exe,'-lgmpxx','-lgmp'],text=True,input=src,check=True)

def sample():
    print('run','windows',*LEVELS,sep='\t',flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        for group,p,n,start,blocks,k,cuts in GROUPS:
            exe=Path(tmp)/str(p)
            if not exe.exists():build(exe,p)
            for i,c in cuts.items():
                chosen=[]
                for j in range(SAMPLES):
                    offset=((2*j+1)*blocks)//(2*SAMPLES)-BLOCKS//2
                    cmd=arguments(exe,n,i,start+offset*16384,BLOCKS,c,0)+['0']
                    r=subprocess.run(cmd,cwd=HERE,check=True,text=True,capture_output=True)
                    row,=[v for v in map(str.split,r.stdout.splitlines()) if v[:2]==[str(c),str(k)]]
                    hits=list(map(float,row[:3:-1]))
                    assert len(hits)==len(LEVELS) and hits==sorted(hits,reverse=True)
                    chosen.append(hits)
                print(group+str(i),SAMPLES*BLOCKS*16384,*(format(sum(v),'.12g') for v in zip(*chosen,strict=True)),sep='\t',flush=True)

def summarize():
    def records(name):
        with (HERE/(name+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
    sample={r['run']:r for r in records('sample')}
    counts={r['run']:r for r in records('counts')}
    est={r['run']:r for r in records('estimates')}
    actual=records('results')
    assert set(counts)==set(sample)==set(est)
    for name,row in sample.items():
        for idx,col in [(0,'gt24_kept'),(6,'gt30_kept'),(-1,'gt42_kept')]:
            assert math.isclose(float(est[name][col]),float(row[LEVELS[idx]]),rel_tol=2e-8)
    print('primorial','merit','observed','expected','poisson_at_least_one','per_cpu_second',sep='\t')
    for p in ('367','379','401','all'):
        runs=[name for name,r in counts.items() if p=='all' or r['primorial_bound']==p]
        sec=sum(float(counts[name]['cpu_seconds']) for name in runs)
        for m in LEVELS:
            n=sum(r['run'] in runs and float(r['merit'])>float(m) for r in actual)
            value=sum(float(sample[name][m])*int(counts[name]['windows'])/int(sample[name]['windows']) for name in runs)
            print(p,m,n,f'{value:.9g}',f'{-math.expm1(-value):.9g}',f'{value/sec:.9g}',sep='\t')

def main():
    if sys.argv[1:]==['--sample']:sample()
    elif len(sys.argv)==1:summarize()
    else:raise SystemExit('Use --sample for a fresh measurement, or no arguments to summarize.')
