"""Matched midrange checks for two 359# designs."""
from pathlib import Path
import argparse,csv,subprocess
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('root',type=Path)
p.add_argument('model',type=Path)
p.add_argument('packed',type=Path)
opt=p.parse_args()
first,blocks,k=66_404_928,16,56
print('width row first blocks cutoff selected screens skipped rejects best_merit gap multiplier cpu_s score42 rate42'.replace(' ','\t'))
for i in range(4):
    for n,folder,cuts in [(13400,Path('.'),[549,550,549,551]),(13600,opt.root/'shape6',[560,561,560,558])]:
        c=cuts[i]
        args=list(map(str,(n,i+5,first,blocks,c,k)))
        result=subprocess.run([opt.model.resolve(),*args],cwd=folder,check=True,capture_output=True,text=True)
        r=next(r for r in csv.DictReader(result.stdout.splitlines(),delimiter=' ') if int(r['cut'])==c and int(r['prefix'])==k)
        score=float(r['score42'])
        run=subprocess.run([opt.packed.resolve(),*args,'196607','600'],cwd=folder,check=True,capture_output=True,text=True)
        log=run.stderr.splitlines()[-1].split()
        assert log[2]==r['selected'] and int(log[0])==blocks*16384
        sec=float(log[8][:-1])
        hits=[(float(row[0]),row[1],row[5]) for row in map(str.split,run.stdout.splitlines())]
        merit,g,m=max(hits,default=(0.,0,0))
        print(*args[:5],log[2],log[4],log[12],log[10],merit,g,m,sec,r['score42'],f'{score/sec:.9g}',sep='\t',flush=True)
