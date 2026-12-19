"""Check a packed build against filter5 and a GMP build."""
from pathlib import Path
import argparse,subprocess,csv,sys
p=argparse.ArgumentParser()
here=Path(__file__).resolve().parent
p.add_argument('run',type=Path,nargs='?',help='Override the two default cover directories with one directory containing both covers')
p.add_argument('--baseline',default='./early359')
a=p.parse_args()
out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
out.writerow('width row first blocks cutoff prefix engine selected physical_tests skipped rejected best_merit gap multiplier'.split())
for args in [(13600,1,3000000000,17,560,34),(15200,4,3031783667-16384,2,635,32),
             (13600,5,1000000,4,560,56),(15200,1,1000000,4,637,56)]:
    folder=a.run or here.parent/('shape6' if args[0]==13600 else 'aim')
    ref=None
    for name in ('early359','packed','packedgmp'):
        extra=[] if name=='early359' else [196607,600]
        binary=Path(a.baseline if name=='early359' else name).resolve()
        p=subprocess.run([str(binary),*map(str,(*args,*extra))],cwd=folder,text=True,capture_output=True,check=True)
        log=p.stderr.splitlines()[-1].split()
        seen,selected,tests,rejected=map(int,log[0:6:2]+[log[10]])
        skips=0 if name=='early359' else int(log[12])
        assert seen==args[3]*16384
        records=[line.split() for line in p.stdout.splitlines()]
        best=max(records,key=lambda r:float(r[0]))
        assert int(best[3])-int(best[2])==int(best[1])
        result=(seen,selected,tests+skips,rejected,best,sorted(r for r in records if float(r[0])>24))
        assert ref is None or result==ref,(args,name,result,ref)
        ref=result
        out.writerow([*args,name,selected,tests,skips,rejected,*best[:2],best[5]])
        sys.stdout.flush()
