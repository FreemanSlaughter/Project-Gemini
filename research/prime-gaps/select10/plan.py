"""Freeze the rankings on the original seven blocks, then test on sixteen unseen blocks."""
from pathlib import Path
import os,csv,sys,random,math
HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ.get("GAP_ROOT",HERE.parent))
TRAIN=ROOT/'opt409'
START=7*16384+1
BLOCKS=16
N=BLOCKS*16384
def table(path):
    with path.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def cost(r,n):
    # Marginal microseconds per entrant from the separate calibration on four prior rows.
    return sum(x*y for x,y in zip((0.4986,1.5730,1.2655,3.0155,226.1915),
             [n,*(int(r[k]) for k in ('entered','pass32','pass65','selected'))],strict=True))*1e-6
def write():return csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
def plans():
    designs={int(r['row']):r for r in table(TRAIN/'rows.tsv')}
    pilot={int(r['row']):r for r in table(TRAIN/'paired.tsv') if r['method']=='transfer'}
    # Rows 1 through 16 already have long continuations in accelerated10.
    order=list(range(17,129))
    random.Random(409197).shuffle(order)
    for i in order:
        r,d=pilot[i],designs[i]
        cuts=[int(r[k]) for k in ('cut16','cut32','cut65','cut196')]
        a=float(r['mass'])
        yield [i,d['source'],*cuts,d['score'],r['mass'],f"{a/float(r['cpu']):.12g}",f"{a/cost(r,START-1):.12g}"]
if __name__=='__main__':
    emit=write()
    emit('row source max16 max32 max65 max196 original mass rate adjusted'.split())
    for t in plans():emit(t)
