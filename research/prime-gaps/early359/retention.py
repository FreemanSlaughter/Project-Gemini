"""Measure early stopping on matched 359# windows at eight prefix lengths."""
import argparse
import csv
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from groups import GROUPS, PACKED
from scan import HERE, ROOT, build, build_packed, arguments

sys.path.insert(0,str(ROOT/'filter5'))
from build import generate

BLOCKS=64
DEPTHS=(0,24,32,34,40,48,56,64)
COLUMNS='windows selected early_stops logical_tests above12 above14 above16 above18 above20 above22 above24'.split()


def instrument(exe):
    """Collect all completed windows and their first positive test index."""
    engine=ROOT/'highengine'
    src=generate((engine/'search.cpp').read_text())
    edits=[
        ('int scanned=0;', 'int scanned=0, positive=0;'),
        ('w.found[w.side]=X[i];',
         'if(!w.positive)w.positive=w.scanned+1; w.found[w.side]=X[i];'),
        ('if(w.found[1]-w.found[0]>=best || w.found[1]-w.found[0]>=report_length)finish(w);',
         'finish(w);'),
        ('if(merit>bestmerit || merit>24){', '''
       cout<<"trace "<<first+long(blk)*batch+w.row<<" "<<w.positive<<" "<<w.scanned
           <<" "<<hi-lo<<" "<<setprecision(16)<<merit<<"\\n";
       if(merit>bestmerit || merit>24){''')]
    for old,new in edits:
        if src.count(old)!=1:
            raise ValueError('Search engine changed')
        src=src.replace(old,new)
    cmd=['g++','-O3','-march=native','-std=c++17','-DPROFILE331','-DPRIMORIAL_BOUND=359',
         '-I',engine,'-x','c++','-','-lgmpxx','-lgmp','-o',exe]
    subprocess.run(cmd,input=src,text=True,check=True)


def read(cmd):
    proc=subprocess.run(cmd,cwd=HERE,text=True,capture_output=True,check=True)
    return proc.stderr.splitlines()[-1].split(),proc.stdout.splitlines()


def trial(full,actual,tag,n,i,first,cut,prefix,extra):
    log,rows=read([full,*map(str,[n,i,first,BLOCKS,cut,0])])
    traces={}
    for line in rows:
        if line.startswith('trace '):
            _,m,hit,tests,gap,merit=line.split()
            traces[int(m)]=(int(hit),int(tests),int(gap),float(merit))
        elif float(line.split()[0])>24:
            print('Check full-search hit',tag,line,file=sys.stderr)
    if len(traces)!=int(log[2]) or sum(r[1] for r in traces.values())!=int(log[4]):
        raise ValueError('Incomplete trace '+tag)
    cmd=arguments(actual,n,i,first,BLOCKS,cut,prefix)+list(map(str,extra))
    observed,records=read(cmd)
    for depth in DEPTHS:
        stops=screens=0
        retained=[]
        for m,(hit,tests,gap,merit) in traces.items():
            if 0<hit<=2*depth:
                stops+=1
                screens+=hit
            else:
                screens+=tests
                retained.append((merit,gap,m))
        best=max(retained,default=(0.,0,0))
        if depth==prefix:
            skipped=int(observed[12]) if extra else 0
            found=max(((float(f[0]),int(f[1]),int(f[5])) for f in map(str.split,records)),default=(0.,0,0))
            if (int(observed[2])!=len(traces) or stops!=int(observed[10])
                    or int(observed[4])+skipped!=screens or found[1:]!=best[1:]
                    or abs(found[0]-best[0])>1e-9):
                raise ValueError('Trace differs from production search '+tag)
        counts=[sum(r[0]>t for r in retained) for t in range(12,25,2)]
        print(tag,first,depth,BLOCKS*16384,len(traces),stops,screens,*counts,
              f'{best[0]:.10f}',best[1],best[2],sep='\t',flush=True)


def summary():
    with (HERE/'retention.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    print('K',*COLUMNS,'best_merit','gap','multiplier','run',sep='\t')
    for depth in DEPTHS:
        subset=[r for r in rows if int(r['K'])==depth]
        if sorted(r['run'] for r in subset)!=sorted(g+str(i) for g,*_,cuts in GROUPS for i in cuts):
            raise ValueError('Missing trial or duplicate tag')
        best=max(subset,key=lambda r:float(r['best_merit']))
        sums=[sum(int(r[key]) for r in subset) for key in COLUMNS]
        print(depth,*sums,*(best[k] for k in ['best_merit','gap','multiplier','run']),sep='\t')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--summary',action='store_true')
    parser.add_argument('--binaries',type=Path,nargs=2,metavar=('REGULAR','PACKED'))
    opt=parser.parse_args()
    if opt.summary:
        return summary()
    print('run','first_m','K',*COLUMNS,'best_merit','gap','multiplier',sep='\t',flush=True)
    with TemporaryDirectory() as tmp:
        full=Path(tmp)/'trace'
        instrument(full)
        if opt.binaries:
            regular,packed=[p.resolve() for p in opt.binaries]
        else:
            regular,packed=Path(tmp)/'regular',Path(tmp)/'packed'
            build(359,True,regular)
            build_packed(packed)
        for group,p,n,start,blocks,early,cuts in GROUPS:
            first=start+((blocks-BLOCKS)//2)*16384
            extra=PACKED.get(group,())
            for i,cut in cuts.items():
                trial(full,packed if extra else regular,group+str(i),n,i,first,cut,early,extra)


if __name__=='__main__':
    main()
