"""Training and evaluation slices of the earlier 379# search."""
import argparse,csv,subprocess
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
train_start=32768001
test_start=91750401
def parse():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--exe',type=Path,default=here/'search')
    p.add_argument('--work',type=Path,default=here/'build')
    p.add_argument('--test',action='store_true')
    a=p.parse_args()
    a.root=a.root.resolve()
    a.exe=a.exe.resolve()
    a.work.mkdir(exist_ok=True,parents=True)
    with (a.root/'beyond8/rows.tsv').open() as f:
        a.cuts={int(r['row']):int(r['cutoff']) for r in csv.DictReader(f,delimiter='\t')}
    a.blocks=16 if a.test else 8
    a.start=test_start if a.test else train_start
    return a
def run(a,row,mode,limits):
    c,x,y,z=limits
    cmd=[a.exe,*map(str,(14400,row,a.start,a.blocks,c,56,mode,x,y,z))]
    r=subprocess.run(cmd,cwd=a.root/'frontier',text=True,capture_output=True,check=True)
    log=r.stderr.splitlines()[-1].split()
    assert int(log[0])==16384*a.blocks
    return r.stdout,log
def sample(a,row):
    return a.work/f'{"test" if a.test else "train"}{row}.npy'
def get(a,row):
    return np.load(sample(a,row)).T
if __name__=='__main__':
    a=parse()
    for i,cut in a.cuts.items():
        out,log=run(a,i,'dump',(cut+12,0,0,0))
        matrix=np.fromstring(out,sep=' ').reshape((-1,6))
        assert matrix.shape[0]==int(log[14])==int(log[16])==int(log[18])
        np.save(sample(a,i),matrix)
        print(i,matrix.shape[0],log[8],flush=True)
