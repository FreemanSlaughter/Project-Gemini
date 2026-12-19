"""Boundary comparison of packed 367# screens with the original GMP search."""
from pathlib import Path
import sys
import subprocess
import csv

here=Path(__file__).resolve().parent
build=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here/'build'
rows={int(r['row']):int(r['cutoff']) for r in csv.DictReader((here/'rows.txt').read_text().splitlines(),delimiter=' ')}
width=13800
def run(tool,row,start,blocks,depth):
    cmd=[build/tool,width,row,start,blocks,rows[row],depth]
    if tool=='packed':
        cmd.extend([196607,600])
    proc=subprocess.run(list(map(str,cmd)),cwd=here,text=True,capture_output=True,check=True)
    if tool=='model':
        data=csv.DictReader(proc.stdout.splitlines(),delimiter=' ')
        return {int(x['prefix']):x for x in data if int(x['cut'])==rows[row]}
    log=proc.stderr.splitlines()[-1].split()
    tests=int(log[4])
    skipped=int(log[12]) if tool=='packed' else 0
    best=max(((float(r[0]),int(r[1]),int(r[5])) for r in map(str.split,proc.stdout.splitlines())),default=(0.,0,0))
    fields=[int(log[0]),int(log[2]),int(log[10]),tests+skipped,*best]
    assert fields[0]==blocks*16384
    return fields,tests,skipped,float(log[8][:-1])
def compare():
    print('row first_m K windows selected stopped logical_tests merit gap best_m physical_tests skipped'.replace(' ','\t'))
    for row in [1,5,9,13]:
        for start in [1,1+2151*16384]:
            data,tests,skipped,_=run('packed',row,start,1,56)
            gmp,_,_,_=run('gmp',row,start,1,56)
            assert data==gmp,(data,gmp)
            print(row,start,56,*data,tests,skipped,sep='\t',flush=True)
    trial=subprocess.run(list(map(str,[build/'packed',width,1,1,2153,rows[1],56,196607,600])),
                         cwd=here,text=True,capture_output=True)
    assert trial.returncode and 'Range exceeds profile bit limit' in trial.stderr
def pilot():
    print('row first_m cut K windows selected stopped logical_tests merit gap best_m physical_tests skipped score42 score30 cpu_s'.replace(' ','\t'))
    blocks=16
    for row,cut in rows.items():
        start=1+(31+((row*137)%2000))*16384
        model=run('model',row,start,blocks,0)
        for depth in ([32,56] if row%2 else [56,32]):
            data,tests,skipped,sec=run('packed',row,start,blocks,depth)
            expected=model[depth]
            assert data[1]==int(expected['selected'])
            print(row,start,cut,depth,*data,tests,skipped,expected['score42'],expected['score30'],sec,sep='\t',flush=True)
if len(sys.argv)>2 and sys.argv[2]=='--check':
    compare()
else:
    pilot()
