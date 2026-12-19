"""Matched filter5 timing and output checks. Run from the build directory."""
from pathlib import Path
import sys,csv,subprocess,argparse
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--baseline',default='./early359')
p.add_argument('--labels',nargs='+',default=['early359','deep359','packed'])
p.add_argument('--limit',type=int,default=196607)
p.add_argument('--radius',type=int,default=600)
p.add_argument('--blocks',type=int,default=32)
args=p.parse_args()
assert args.blocks>=2
values={}
rows=[]
with open(args.root/'aim/results.tsv') as f:
    for d in csv.DictReader(f,delimiter='\t'):
        if d['run'] in ('e1','e3','e4') and d['run'] not in values:
            values[d['run']]=d
out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
out.writerow('row first blocks engine limit radius seen selected physical_tests skipped rejected best_gap multiplier cpu_s'.split())
for j,(run,d) in enumerate(sorted(values.items())):
    row=int(run[1])
    first=int(d['multiplier'])-args.blocks//2*16384
    params=list(map(str,(15200,row,first,args.blocks,635,32)))
    ref=None
    labels=args.labels[j:]+args.labels[:j]
    for engine in labels+labels[::-1]:
        baseline=engine=='early359'
        binary=Path(args.baseline if baseline else engine).resolve()
        extra=[] if baseline else [str(args.limit),str(args.radius)]
        x=subprocess.run([str(binary),*params,*extra],cwd=args.root/'aim',capture_output=True,text=True,check=True)
        assert 'failed' not in x.stderr
        log=x.stderr.splitlines()[-1].split()
        cpu=float(log[8][:-1])
        seen,selected,physical,rejected=map(int,log[0:6:2]+[log[10]])
        skipped=0 if baseline else int(log[12])
        records=[line.split() for line in x.stdout.splitlines()]
        high=sorted(rec for rec in records if float(rec[0])>24)
        assert any(rec[1:4]==[d['gap'],d['first_prime'],d['second_prime']] and rec[5]==d['multiplier'] for rec in high)
        best=max(records,key=lambda r: float(r[0]))
        result=(seen,selected,physical+skipped,rejected,best,high)
        assert ref is None or ref==result,(engine,run,ref,result)
        ref=result
        out.writerow([row,first,args.blocks,engine,*(extra or [16384,0]),seen,selected,physical,skipped,rejected,best[1],best[5],cpu])
        sys.stdout.flush()
