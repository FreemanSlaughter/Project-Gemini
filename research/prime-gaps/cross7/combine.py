"""Recombine the residues of published 337# intervals to design 359# rows."""
from collections import defaultdict
from itertools import product
import math
import os
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ.get('GAP_ROOT',HERE.parent))
sys.path.insert(0,str(ROOT/'independent6'))
from backtest import catalogue, SMALL

TAIL=SMALL[-4:]
assert TAIL==[347,349,353,359]
MOD=math.prod(SMALL)
WIDTH=14000
LN=math.log(MOD*50000000)
GAP=2*(int(LN*42.540184521014/2)+1)
P=math.prod(q/(q-1) for q in SMALL)/LN


def score(x,keep):
    # Given possible positions x relative to the central origin, either
    # no left prime appears within g-1, or the first one is at x[i].
    mid=int(np.searchsorted(x,0))
    stop=np.searchsorted(x,x[:mid]+GAP)
    cum=np.empty((len(keep),len(x)+1),dtype=np.int32)
    cum[:,0]=0
    np.cumsum(keep,axis=1,out=cum[:,1:])
    weights=(1.-P)**np.arange(len(x)+1)
    return weights[cum[:,mid]]+P*np.sum(
        keep[:,:mid]*weights[cum[:,stop]-cum[:,1:mid+1]],axis=1)


def parent_rows():
    rows={}
    for g,m,p,d,x,o in catalogue(ROOT/'records/allgaps.sql'):
        if p==337 and d==210:
            origin=x+o
            if origin%210>105:
                origin=-origin
            rows[g]=origin
    assert len(rows)==90
    return rows


def best_for_class(source,parents):
    z=np.arange(1-GAP,GAP)
    mask=np.ones(len(z),dtype=bool)
    for q in SMALL[:-4]:
        mask[(-source-int(z[0]))%q::q]=False
    x=z[mask]
    options=[]
    for q in TAIL:
        # When a donor residue repeats, credit the smaller gap as source.
        origins={}
        for gap,m in sorted(parents.items()):
            origins.setdefault((-m)%q,gap)
        hits=np.array(sorted(origins))
        quality=score(x,x%q!=hits[:,None])
        order=np.argsort(-quality,kind='stable')[:5]
        options.append([(int(hits[i]),origins[hits[i]]) for i in order])
    combos=[c for c in product(*options) if len({g for r,g in c})==4]
    eligible=np.ones((len(combos),len(x)),dtype=bool)
    for i,q in enumerate(TAIL):
        eligible &= (x%q!=np.array([c[i][0] for c in combos])[:,None])
    weights=score(x,eligible)
    j=int(np.argmax(weights))
    original=np.ones((1,len(x)),dtype=bool)
    for q in TAIL:
        original &= (x%q!=(-source)%q)
    # Center the 14,000-wide sieve on the sparsest position within 500
    # of the origin. This step does not alter the residue class.
    points=x[eligible[j]]
    def count(offset):
        c=np.searchsorted(points,[offset-WIDTH//2,offset+WIDTH//2])
        return int(c[1]-c[0]),abs(offset),offset
    n,_,shift=min(map(count,range(-500,501,10)))
    raw=[(-source)%q for q in SMALL[:-4]]+[r for r,g in combos[j]]
    row=[(r+WIDTH//2-shift)%q for q,r in zip(SMALL,raw,strict=True)]
    return weights[j],score(x,original)[0],combos[j],n,shift,row,len(combos)


def main():
    parents=parent_rows()
    classes=defaultdict(list)
    for gap,source in parents.items():
        classes[source%210].append(gap)
    ranking=[]
    for base,examples in classes.items():
        anchor=max(examples,key=lambda g:g/math.log(abs(parents[g])))
        ranking.append((best_for_class(parents[anchor],parents),base,anchor))
    ranking.sort(reverse=True)
    print('row class anchor donors shifts_at_347_349_353_359 offsets shift options original_score combined_score'.replace(' ','\t'))
    output=HERE/'cover'/f'custom.{WIDTH}.359'
    output.parent.mkdir(exist_ok=True)
    with output.open('w') as file:
        for i,((value,baseline,picks,n,move,row,tried),base,anchor) in enumerate(ranking,1):
            print(i,base,anchor,','.join(str(g) for r,g in picks),','.join(str(r) for r,g in picks),
                  n,move,tried,f'{baseline:.11g}',f'{value:.11g}',sep='\t')
            if i<=8:
                print(n,*row,file=file)


if __name__=='__main__':
    main()
