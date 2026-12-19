"""Score sampled, actually sieved windows under an independent-prime model."""
import csv
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from groups import GROUPS
from scan import HERE, build

SAMPLES = 4
BLOCKS = 8
COLUMNS = ('score24','score30','score42')


def evaluate(exe,n,k,first,cut,early):
    cmd=[exe,*map(str,[n,k,first,BLOCKS,cut,0])]
    r=subprocess.run(cmd,cwd=HERE,text=True,capture_output=True)
    if r.returncode:
        raise RuntimeError(str(cmd)+'\n'+r.stderr)
    rows=list(csv.DictReader(r.stdout.splitlines(),delimiter=' '))
    by_k={int(row['prefix']):row for row in rows if int(row['cut'])==cut}
    full,test = by_k[0],by_k[early]
    return [int(test['selected']),float(test['tests_model']),
            *[float(row[key]) for row in (full,test) for key in COLUMNS]]


def main():
    print('run','sample_windows','sample_selected','screens_model',
          'gt24_full','gt30_full','gt42_full','gt24_kept','gt30_kept','gt42_kept',sep='\t',flush=True)
    with TemporaryDirectory() as tmp:
        compiled = set()
        for group,p,n,start,blocks,early,cuts in GROUPS:
            binary=Path(tmp)/f'model{p}'
            if p not in compiled:
                build(p,early,binary,model=True)
                compiled.add(p)
            for k,cut in cuts.items():
                samples=[]
                for j in range(SAMPLES):
                    offset=((2*j+1)*blocks)//(2*SAMPLES)-BLOCKS//2
                    samples.append(evaluate(binary,n,k,start+offset*16384,cut,early))
                vals=[sum(col) for col in zip(*samples,strict=True)]
                print(group+str(k),SAMPLES*BLOCKS*16384,vals[0],*(f'{x:.10g}' for x in vals[1:]),
                      sep='\t',flush=True)


if __name__=='__main__':
    main()
