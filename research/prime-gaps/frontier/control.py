"""Compare 401# search blocks independently of the locations of reported highs."""
from collections import Counter
from math import log,prod,sqrt
import csv
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import groups
here=Path(__file__).resolve().parent
root=Path(os.environ.get('GAP_ROOT',here.parent))
sys.path[:0]=[str(root/'filter5'),str(root/'cheap6'),str(root/'pursuit')]
from build import generate
from batch import batching
from make import add_deep
from review import PRIMES,cover,STEP

def compile_search(output,packed):
    engine=root/'highengine'
    source=generate((engine/'search.cpp').read_text())
    # Force every completed trial to be printed and rechecked using GMP.
    for test in ['merit>bestmerit || merit>24','w.found[1]-w.found[0]>=best || w.found[1]-w.found[0]>=report_length']:
        assert source.count(test)==1
        source=source.replace(test,'true')
    if packed:source=batching(add_deep(source))
    flags=[] if packed else ['-DREFERENCE_GMP']
    subprocess.run(['g++','-std=c++17','-march=native','-O3','-DPROFILE331','-DPRIMORIAL_BOUND=401',
                    '-I',engine,'-I',root/'cheap6',*flags,'-x','c++','-','-lgmpxx','-lgmp','-o',output],
                   text=True,input=source,check=True)

def compare():
    group,p,n,start,blocks,k,cuts=next(g for g in groups.GROUPS if g[1]==401)
    print('run','first_m','windows','selected','stopped','completed','tests','skips','gmp_tests','best_merit',sep='\t')
    with tempfile.TemporaryDirectory() as directory:
        fast,ref=[Path(directory)/x for x in ('fast','ref')]
        compile_search(fast,True)
        compile_search(ref,False)
        for i,c in cuts.items():
            for offset in [0,blocks//2-1,blocks-2]:
                first=start+offset*STEP
                def run(exe,extra):
                    cmd=[exe,*map(str,[n,i,first,2,c,k,*extra])]
                    proc=subprocess.run(cmd,cwd=here,check=True,text=True,capture_output=True)
                    lines=proc.stdout.splitlines()
                    fields=proc.stderr.splitlines()[-1].split()
                    windows,selected,tests,exits=[int(fields[j]) for j in (0,2,4,10)]
                    assert len(lines)==selected-exits and windows==2*STEP
                    assert len(lines)==len({line.split()[5] for line in lines})
                    return Counter(lines),selected,exits,tests,int(fields[12]) if extra else 0
                a,x,y,t,u=run(fast,groups.PACKED[group])
                b,v,w,gmp,_=run(ref,[])
                assert (a,x,y,t+u)==(b,v,w,gmp)
                high=max((float(line.split()[0]) for line in a),default=0.)
                print(group+str(i),first,2*STEP,x,y,x-y,t,u,gmp,high,sep='\t',flush=True)

def prefix():
    print('method','group','primorial','selected','finished','expected','sd','standardized_difference',sep='\t')
    alpha=prod(q/(q-1) for q in PRIMES)
    for folder in [here,root/'cascade']:
        grouped={}
        with (folder/'counts.tsv').open() as f:
            for r in csv.DictReader(f,delimiter='\t'):
                tag=r['run']
                p,n,k,first=map(int,[r['primorial_bound'],r['window_length'],r['prefix_pairs'],r['first_m']])
                step,b=cover(p,n,int(tag[1:]),folder)
                total=grouped.setdefault((tag[0],p),[0,0,0.,0.])
                seen=selected=exits=0
                for line in (folder/'logs'/(tag+'.log')).read_text().splitlines():
                    fields=line.split()
                    stop,taken,stopped=[int(fields[i]) for i in [0,2,10]]
                    # Conditional on selection, every early survivor is assigned the
                    # same probability using a midpoint for this log segment.
                    L=log((first+(seen+stop-1)/2)*step+b)
                    chance=(1-alpha/L)**(2*k)
                    count=taken-selected
                    total[0]+=count
                    total[1]+=count-(stopped-exits)
                    total[2]+=count*chance
                    total[3]+=count*chance*(1-chance)
                    seen,selected,exits=stop,taken,stopped
        for (tag,p),(n,done,mu,var) in grouped.items():
            sd=sqrt(var)
            print(folder.name,tag,p,n,done,f'{mu:.2f}',f'{sd:.2f}',f'{(done-mu)/sd:.3f}',sep='\t')
if __name__=='__main__':
    if sys.argv[1:]==['--blocks']:compare()
    elif len(sys.argv)==1:prefix()
    else:raise SystemExit('Use --blocks for the independent 401# sample, or no arguments for the prefix counts.')
