"""Check disjoint pilot windows against prior campaigns and optional new campaign directories."""
import argparse
import csv
import math
import os
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('extra',type=Path,nargs='*',help='Additional directories with counts.tsv and cover/')
a=p.parse_args()
root=a.root.resolve()
os.environ['GAP_ROOT']=str(root)
sys.path.insert(0,str(root/'pursuit'))
from review import cover
runs=[]
for folder in [root/'pursuit',root/'aim',root/'early359',*a.extra]:
    with (folder/'counts.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            name=row['run']
            p,n=int(row['primorial_bound']),int(row['window_length'])
            step,base=cover(p,n,int(name[1:]),folder)
            runs.append((name,n,step,base,int(row['first_m']),int(row['last_m'])))
count=len(runs)
first,last,width=200000000,201048575,13600
for i in range(1,5):
    step,base=cover(359,width,i,root/'early359')
    assert step>=width
    for name,n,s,b,low,high in runs:
        if step*last+base+width<=s*low+b or s*high+b+n<=step*first+base:continue
        d=math.gcd(step,s)
        if (base-b)%d<n or (b-base)%d<width:
            raise ValueError(f'Potential overlap for pilot {i} against {name}')
    runs.append((f'pilot {i}',width,step,base,first,last))
print(4*(last-first+1),'pilot windows disjoint from one another and',count,'input rows')
