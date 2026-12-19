"""Fit on one 359# segment, then evaluate on four separate segments."""
from pathlib import Path
import argparse
import csv
import subprocess

HERE = Path(__file__).resolve().parent
START = 3000000000
STEP = 16384
N = 15200
TRAIN = 16
TEST = 32
TEST_START = START + TRAIN*STEP
CASES = [(635,32,0.0), (638,32,0.0), (641,32,2.05), (641,48,2.05)]


def execute(directory,exe,row,start,blocks,cut,k,threshold):
    cmd = [HERE/exe,N,row,start,blocks,cut,k,threshold]
    proc = subprocess.run(list(map(str,cmd)),cwd=directory,text=True,capture_output=True,check=True)
    return proc.stdout.splitlines(),proc.stderr.splitlines()[-1].split()


def predictions(directory,row,start,blocks,cut,k):
    lines,_ = execute(directory,'model',row,start,blocks,cut,k,0.0001)
    return [list(map(float,line.split())) for line in lines]


def train(directory):
    rows=predictions(directory,1,START,TRAIN,647,32)
    previous=[r for r in rows if r[1]<=635]
    error=max(abs(r[2]/(r[3]*1e13)-1) for r in rows)
    print('Train',len(rows),'above minimum, max relative error',f'{error:.8g}')
    with (HERE/'training.tsv').open('w') as f:
        print('cut','threshold','selected','score42','score30','assumed_rate42',sep='\t',file=f)
        def report(cut,threshold,selected):
            seconds=TRAIN*STEP*0.64e-6+len(selected)*178e-6
            hits=sum(r[3] for r in selected)
            print(cut,threshold,len(selected),f'{hits:.10g}',
                  f'{sum(r[4] for r in selected):.10g}',f'{hits/seconds:.10g}',sep='\t',file=f)
        report(635,0,previous)
        for cut in (637,639,641,643,645,647):
            ordered=sorted((r for r in rows if r[1]<=cut),key=lambda r:-r[2])[:len(previous)]
            report(cut,f'{ordered[-1][2]:.12g}',ordered)
        for value in range(170,261,5):
            report(641,value/100,[r for r in rows if r[1]<=641 and r[2]>=value/100])


def benchmark(directory):
    with (HERE/'holdout.tsv').open('w') as f:
        print('row','order','cut','prefix','threshold','windows','selected','tests','rejected','best_merit',
              'seconds','score42','score30','score24',sep='\t',file=f)
        for row in range(1,5):
            models={k:predictions(directory,row,TEST_START,TEST,641,k) for k in (32,48)}
            for order in [0,1]:
                for cut,k,threshold in (CASES if (order+row)%2 else reversed(CASES)):
                    selected=[r for r in models[k] if r[1]<=cut and r[2]>=threshold]
                    totals=[sum(r[j] for r in selected) for j in [3,4,5]]
                    output,stats=execute(directory,'search',row,TEST_START,TEST,cut,k,threshold)
                    assert int(stats[2])==len(selected)
                    assert all(int(line.split()[5]) in {r[0] for r in selected} for line in output)
                    print(row,order,cut,k,threshold,stats[0],stats[2],stats[4],stats[10],stats[6],stats[8][:-1],
                         *(f'{x:.10g}' for x in totals),sep='\t',file=f,flush=True)
                    print('Done',row,order,cut,k,stats[2],stats[8],flush=True)


def summarize():
    with (HERE/'holdout.tsv').open() as f:
        table=list(csv.DictReader(f,delimiter='\t'))
    assert len(table)==2*4*len(CASES)
    with (HERE/'summary.tsv').open('w') as out:
        print('cut','prefix','threshold','windows','selected','tests','rejected','best_merit',
              'seconds','score42','score30','score24','rate42','rate30','rate24',sep='\t',file=out)
        for cut,k,t in CASES:
            rows=[r for r in table if (int(r['cut']),int(r['prefix']),float(r['threshold']))==(cut,k,t)]
            assert len(rows)==8
            for a,b in zip(rows[::2],rows[1::2],strict=True):
                assert all(a[j]==b[j] for j in a if j not in ('order','seconds'))
            def total(j):
                return sum(float(r[j]) for r in rows)/2
            scores=list(map(total,['score42','score30','score24']))
            seconds=total('seconds')
            print(cut,k,t,*(int(total(j)) for j in ['windows','selected','tests','rejected']),
                  max(float(r['best_merit']) for r in rows),f'{seconds:.7f}',
                  *(f'{x:.9g}' for x in scores+[s/seconds for s in scores]),sep='\t',file=out)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=HERE.parent)
    parser.add_argument('--measure',action='store_true')
    args=parser.parse_args()
    if args.measure:
        directory=args.root.resolve()/'bigger5'
        train(directory)
        benchmark(directory)
    summarize()
