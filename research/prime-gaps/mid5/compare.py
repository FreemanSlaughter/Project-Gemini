"""Model CPU rates over first four rows of every candidate width."""
from pathlib import Path
import csv

def read(fn):
    return list(csv.DictReader(Path(fn).read_text().splitlines(),delimiter=' '))[:4]

print('width\tmodel42_per_s\tmodel30_per_s')
for n in range(4400,6001,200):
    hi,lo=read('s'+str(n)),read('t'+str(n))
    total_time=total_hi=total_lo=0
    for x,y in zip(hi,lo,strict=True):
        total_time+=(0.170*int(x['survivors'])/410 + float(x['fraction'])*17.86*0.714)*1e-6
        total_hi+=float(x['model_hits_per_center'])
        total_lo+=float(y['model_hits_per_center'])
    print(n,f'{total_hi/total_time:.7g}',f'{total_lo/total_time:.7g}',sep='\t')
