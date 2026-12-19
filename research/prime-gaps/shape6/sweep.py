"""Compare rows 1–4 and 1–8 at fixed centers through the same design model."""
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv)>1 else '..')
print('suite','cover','width','prefix','cutoffs','selected','predicted','rate4','rate8',sep='\t')
def score(case,cover,width,k,fixed=None):
    old = 15200 if cover == 'bigger5' else 13600
    source = root/'bigger5' if cover == 'bigger5' else Path('.')
    args = ['build/eval',str(width),str(old),str(k),'42.540185',source/f'cover/custom.{old}.359']
    if fixed is not None:
        args.append(str(fixed))
    lines = subprocess.check_output(args,text=True).splitlines()
    fields = lines[0].split()
    rows = [dict(zip(fields,map(float,s.split()),strict=True)) for s in lines[1:]]
    assert len(rows)==8 and all(r['rate']>0 for r in rows)
    def rate(batch):
        return sum(r['predicted'] for r in batch)/sum(r['predicted']/r['rate'] for r in batch)
    print(case,cover,width,k,','.join(str(int(r['cutoff'])) for r in rows),
          '%.7g'%(sum(r['fraction'] for r in rows)/8),
          '%.7g'%(sum(r['predicted'] for r in rows)/8),
          '%.7g'%rate(rows[:4]),'%.7g'%rate(rows),sep='\t')

score('prior','bigger5',15200,32,635)
score('prior','bigger5',15200,32)
for cover in ('bigger5','shape6'):
    for width in range(9600,16001,400):
        score('width',cover,width,34)
for k in (0,16,24,30,32,34,38,40,48,56,64):
    score('prefix','shape6',13600,k)
