"""401# measurements on archived search windows."""
import argparse
import csv
from pathlib import Path
import os
import subprocess
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
HERE=Path(__file__).resolve().parent
BLOCKS=16
WINDOWS=BLOCKS*16384
def options():
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=HERE.parent)
    parser.add_argument('--out',type=Path,default=HERE)
    parser.add_argument('--normal',type=Path,default=HERE/'build'/'normal')
    parser.add_argument('--compact',type=Path,default=HERE/'build'/'compact')
    return parser.parse_args()

def load_rows(root):
    with (root/'adapt401/rows.tsv').open() as f:
        return {int(r['row']):[int(r[k]) for k in ('base','coarse','c32','c65','c196')]
                for r in csv.DictReader(f,delimiter='\t')}

def execute(root,exe,i,start,mode,lim):
    args=[exe.resolve(),*map(str,[15200,i,start,BLOCKS,lim[0],56,mode,*lim[1:]])]
    proc=subprocess.run(args,cwd=root/'covers8',check=True,capture_output=True,text=True)
    log=proc.stderr.splitlines()[-1].split()[:19]
    assert int(log[0])==WINDOWS
    return proc.stdout,log

def dump(root,exe,i,start,cut):
    out,log=execute(root,exe,i,start,'dump',[cut,0,0,0])
    d=np.fromstring(out,sep=' ').reshape(-1,6)
    assert len(d)==int(log[14])==int(log[16])==int(log[18])
    return d
