"""Rebuild or replay independent endpoint and interior proofs for the timing sample."""
import argparse
from decimal import Decimal as D
import csv
import os
import subprocess
import sys
from pathlib import Path
from common import HERE,WINDOWS,execute,load_rows
from measure import FIRST,new_rows

def prove(a):
    sys.path.insert(0,str(a.root/'adapt401'))
    from retention import STEP,N,counts,offsets
    B=dict(offsets(a.root))
    orig=load_rows(a.root)
    new=new_rows()
    proof=a.root/'verify'
    with (HERE/'summary.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    w=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    w('method row m left right gap merit depth16 depth32 depth65 depth196'.split())
    done=set()
    for r in rows:
        i,m,g=[int(r[k]) for k in ('row','m','gap')]
        assert FIRST<=m<FIRST+WINDOWS
        name=r['method']
        limits=new[i] if name=='retuned' else orig[i][1:]
        key=HERE/f'd{i}-{m}'
        if key not in done:
            if a.generate:
                exe=a.normal if name=='normal' else a.compact
                stdout,_=execute(a.root,exe,i,FIRST,'cascade',limits)
                line,=[v for v in map(str.split,stdout.splitlines()) if int(v[5])==m and int(v[1])==g]
                assert int(line[3])-int(line[2])==g
                subprocess.run([os.environ.get('GAPCHECK',proof/'gapcheck'),line[2],str(g),key.with_suffix('.tsv')],
                               check=True,stdout=subprocess.DEVNULL)
                subprocess.run([sys.executable,proof/'certify.py',line[2],str(g),key.with_suffix('.json')],
                               check=True,stdout=subprocess.DEVNULL)
            subprocess.run([sys.executable,proof/'replay.py',key.with_suffix('.tsv'),key.with_suffix('.json')],
                           check=True,stdout=subprocess.DEVNULL)
            done.add(key)
        with key.with_suffix('.tsv').open() as f:kind,lo,length=f.readline().split()
        assert kind=='gap-v1' and int(length)==g
        origin=m*STEP+B[i]
        x=int(lo)-origin
        assert x<N//2<=x+g
        mer=D(g)/D(lo).ln()
        assert abs(mer-D(r['merit']))<D('1e-9')
        actual=tuple(counts(origin))
        assert all(u<=cap for u,cap in zip(actual,limits,strict=True))
        w([name,i,m,x,x+g,g,f'{mer:.12f}',*actual])

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=HERE.parent)
    parser.add_argument('--normal',type=Path,default=HERE/'build'/'normal')
    parser.add_argument('--compact',type=Path,default=HERE/'build'/'compact')
    parser.add_argument('--generate',action='store_true')
    a=parser.parse_args()
    a.root=a.root.resolve()
    prove(a)
