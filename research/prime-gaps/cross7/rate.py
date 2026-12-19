"""Sample the first eight transferred classes and rank count cutoffs."""
import csv
from pathlib import Path
import sys
import subprocess
from tempfile import TemporaryDirectory
import os

HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ.get('GAP_ROOT',HERE.parent))
sys.path.insert(0,str(ROOT/'independent6'))
from backtest import RATE
BLOCKS=12


def evaluate(model):
    print('row offsets cutoff sample selected modeled_screens score42 score30 score24 assumed_rate'.replace(' ','\t'),flush=True)
    for i,line in enumerate((HERE/'cover/custom.14000.359').read_text().splitlines(),1):
        n=int(line.split()[0])
        guess=round(n*RATE-30)
        cmd=[model,'14000',str(i),'45000000',str(BLOCKS),str(guess+6),'0']
        proc=subprocess.run(cmd,cwd=HERE,text=True,capture_output=True,check=True)
        inspected=[]
        for r in csv.DictReader(proc.stdout.splitlines(),delimiter=' '):
            if r['prefix']!='56' or int(r['cut'])<guess-6:
                continue
            tests=float(r['tests_model'])
            cost=(0.5*16384*BLOCKS+7.1*tests)/1e6
            values=[float(r[k]) for k in ('score42','score30','score24')]
            inspected.append((values[0]/cost,int(r['cut']),int(r['selected']),tests,*values))
        rate,cut,num,tests,*values=max(inspected)
        print(i,n,cut,16384*BLOCKS,num,*(f'{x:.9g}' for x in [tests,*values,rate]),sep='\t',flush=True)


if __name__=='__main__':
    if len(sys.argv)>1:
        evaluate(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            model=Path(tmp)/'model'
            subprocess.run([sys.executable,ROOT/'filter5/build.py','--wheel','359',
                            '--model','--include24','-o',model],check=True)
            evaluate(model)
