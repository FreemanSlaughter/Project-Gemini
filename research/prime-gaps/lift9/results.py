"""Check the 409# pilot, print matched comparisons and optionally create the strongest proof."""
from collections import defaultdict
import csv
from pathlib import Path
from decimal import Decimal as D,getcontext
from math import prod,fsum
import argparse
import random
import sys
import subprocess

here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=here.parent)
parser.add_argument('--generate',action='store_true',help='Create proof files for the highest-merit gap')
parser.add_argument('--gapcheck',type=Path,help='Check all row highs with this GMP verifier')
parser.add_argument('--ref',type=Path,help='One independent GMP search block per winning arm')
a=parser.parse_args()
root=a.root.resolve()
sys.path.insert(0,str(root/'pursuit'))
from review import PRIMES,catalogue,expand,cutoff
sys.path.insert(0,str(root/'rank8'))
from check import primes as extended
ps=[p for p in PRIMES if p<=409]
A=prod(ps)
prior=catalogue()
getcontext().prec=64

def table(name):
    with (here/(name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

patterns=table('rows')
scans=table('scans')
cover=(here/'cover/custom.15200.409').read_text().splitlines()
assert len(patterns)==len(scans)==len(cover)==3*56
data={int(r['row']):r for r in scans}
assert set(data)==set(range(1,len(patterns)+1))
methods=defaultdict(dict)
hits=[]
thresholds={}
for bound in [16384,32768,65536,196607]:
    thresholds[max(q for q in extended if q<=bound)]=bound
for i,r in enumerate(patterns,1):
    assert int(r['row'])==i
    kind=r['choice'].split('+')[0]
    pair=int(r['parent'])
    s=data[i]
    methods[kind][pair]={**s,**r}
    n,*rs=map(int,cover[i-1].split())
    assert int(r['strike409'])==rs[-1]
    assert (int(r['anchor'])%409==rs[-1])==(kind=='anchor')
    assert n==int(r['count'])
    assert 114688>=int(s['entered'])>=int(s['pass32'])>=int(s['pass65'])>=int(s['selected'])>=int(s['early'])
    if int(s['selected'])==int(s['early']):
        assert int(s['best_m'])==int(s['gap'])==0
        continue
    m,g,x,y=[int(s[k]) for k in ('best_m','gap','left','right')]
    assert 1<=m<=114688 and x<7600<=y and y-x==g>0
    # Independent incremental Chinese remainder reconstruction.
    b,mod=0,1
    for q,t in zip(ps,rs,strict=True):
        b+=((-b-t)*pow(mod,-1,q)%q)*mod
        mod*=q
    p=m*A+b+x
    merit=D(g)/D(p).ln()
    assert abs(merit-D(s['best_merit']))<D('1e-9')
    # Verify every retained row's four stage counts by direct strike locations.
    alive=bytearray([1])*15200
    origin=m*A+b
    for q in extended:
        first=(-origin)%q
        alive[first::q]=bytes(len(range(first,len(alive),q)))
        if q in thresholds:
            key={16384:'cut16',32768:'cut32',65536:'cut65',196607:'cut196'}[thresholds[q]]
            assert sum(alive)<=int(r[key])
            if key=='cut16':
                assert sum(alive[max(0,x+1):7600])>=56
                assert sum(alive[7600:min(y,15200)])>=56
    old=expand(prior[g])
    if a.gapcheck:
        subprocess.run([a.gapcheck,str(p),str(g)],check=True,stdout=subprocess.DEVNULL)
    hits.append((merit,i,m,p,g,kind,x,y,D(g)/D(old).ln()))
assert len({h[3] for h in hits})==len(hits)
assert all(set(pool)==set(range(1,57)) for pool in methods.values())
assert set(methods)=={'random','anchor','alternate'}
assert all(h[0]<h[-1] for h in hits)
print('Windows',len(scans)*114688,'distinct row highs',len(hits),
      'largest merit minus listed',f'{max(h[0]-h[-1] for h in hits):.10f}')
print('policy windows mean_count mean_design_mass entered pass32 pass65 selected early tests skips sum_mass cpu rate best_gap best_merit')
for kind in ('random','alternate','anchor'):
    records=methods[kind].values()
    def total(key):return fsum(float(r[key]) for r in records)
    mass=total('mass')
    seconds=total('cpu')
    best=max(h for h in hits if h[5]==kind)
    print(kind,len(records)*114688,f'{total("count")/56:.4f}',f'{total("score")/56:.11g}',
          *(int(total(k)) for k in ('entered','pass32','pass65','selected','early','tests','skips')),
          f'{mass:.11g}',f'{seconds:.6f}',f'{mass/seconds:.11g}',best[4],f'{best[0]:.12f}')
    if a.ref:
        merit,i,m,p,g,_,x,y,_=best
        r=patterns[i-1]
        first=1+(m-1)//16384*16384
        args=[15200,i,first,1,r['cut16'],56,'cascade',r['cut32'],r['cut65'],r['cut196']]
        out=subprocess.run([a.ref.resolve(),*map(str,args)],cwd=here,check=True,capture_output=True,text=True)
        assert any(list(map(int,line.split()[1:]))==[g,p,p+g,i,m,x,y] for line in out.stdout.splitlines())
print('paired comparison raw_mass_ratio rate_ratio rate_ratio_q025 rate_ratio_q975 parents_with_higher_mass')
def compare(k,j):
    left,right=methods[k],methods[j]
    values=[(float(left[i]['mass']),float(left[i]['cpu']),float(right[i]['mass']),float(right[i]['cpu'])) for i in range(1,57)]
    m,t,n,s=map(fsum,zip(*values))
    # Sample whole 401# source families so related parents stay together.
    clusters=defaultdict(list)
    for i,row in enumerate(values,1):
        assert left[i]['source']==right[i]['source']
        clusters[left[i]['source']].append(row)
    totals=[tuple(map(fsum,zip(*group))) for group in clusters.values()]
    assert len(totals)==20
    rng=random.Random(569409)
    ratios=[]
    for _ in range(6000):
        a,b,c,d=map(fsum,zip(*rng.choices(totals,k=len(totals))))
        ratios.append(a*d/(c*b))
    ratios.sort()
    print(k+'/'+j,*(f'{x:.7f}' for x in (m/n,m*s/(t*n),ratios[149],ratios[5849])),sum(a>c for a,b,c,d in values))
compare('anchor','random')
compare('alternate','random')
compare('anchor','alternate')
merit,i,m,p,g,kind,x,y,listed=max(hits)
print('Best',kind,'row',i,'m',m,'offsets',x,y,'gap',g)
print('P',p)
print('Q',p+g)
print('Merit',f'{merit:.24f}','listed merit',f'{listed:.12f}','target gap',cutoff(p)[0])
proof=here/'winner.json'
witness=here/'winner.tsv'
if a.generate:
    subprocess.run([a.gapcheck or root/'verify/gapcheck',str(p),str(g),witness],check=True,stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable,root/'verify/certify.py',str(p),str(g),proof],check=True,stdout=subprocess.DEVNULL)
assert list(map(int,witness.open().readline().split()[1:]))==[p,g]
subprocess.run([sys.executable,root/'verify/replay.py',witness,proof],check=True,stdout=subprocess.DEVNULL)
