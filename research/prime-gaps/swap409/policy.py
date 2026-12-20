"""Explore choosing a wheel by its design score, using the archived matched rows."""
from common import HERE,ARMS,rows
import math,random

p=rows(HERE,'rows.tsv')
t=rows(HERE,'scans.tsv')
assert len(p)==len(t)==60
raw={int(r['row']):r for r in t}
d=[{**x,**raw[i+1]} for i,x in enumerate(p)]
for i,r in enumerate(d):assert int(r['parent'])==1+i//3 and r['arm']==ARMS[i%3]
groups=[d[i:i+3] for i in range(0,60,3)]
policies={arm:[group[j] for group in groups] for j,arm in enumerate(ARMS)}
policies['by_score']=[max(group,key=lambda r:float(r['score'])) for group in groups]

def stats(selected):
    a=math.fsum(float(r['mass']) for r in selected)
    b=math.fsum(float(r['time1'])+float(r['time2']) for r in selected)/2
    c=sum(int(r['tests']) for r in selected)
    return a,b,c
print('policy n401 n409 n419 mass tests cpu ratio_mass ratio_tests ratio_mass_per_test ratio_mass_per_cpu max_merit')
x,y,z=stats(policies['401'])
for label,candidates in policies.items():
    a,b,c=stats(candidates)
    print(label,*(sum(r['arm']==arm for r in candidates) for arm in ARMS),f'{a:.12g}',c,f'{b:.6f}',
          *(f'{v:.8f}' for v in [a/x,c/z,a*z/(x*c),a*y/(x*b)]),max(float(r['merit']) for r in candidates))
for arm in ARMS[1:]:
    improved=[(r,s) for r,s in zip(policies['401'],policies[arm],strict=True) if float(s['score'])>float(r['score'])]
    agree=sum(float(s['mass'])>float(r['mass']) for r,s in improved)
    print('design gain with higher modeled probability sum after sieving',arm,agree,'of',len(improved))
