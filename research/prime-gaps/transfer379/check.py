"""Reconstruct the normalized prediction and test all previous certified 379# results."""
import sys
from math import log,prod
import csv
import numpy as np
from common import parse,get
from test import policies,choose

half=7200
flags=bytearray([1])*196608
for q in range(2,444):
    if flags[q]:flags[q*q::q]=bytes(len(range(q*q,len(flags),q)))
primes=[q for q in range(2,len(flags)) if flags[q]]
milestones={max(q for q in primes if q<=cut) for cut in (16384,32768,65536,196607)}
wheel=[q for q in primes if q<=379]
step=prod(wheel)

def direct(origin,L):
    g=1+int(L*42.540184521013998)
    # Sieve directly at every residue. Only the wheel is applied outside the window.
    mid=origin+half
    ok=bytearray([1])*(2*g)
    p=1/L
    sizes=[]
    for q in primes:
        p/=1-1/q
        if q<=379:
            outside=p
            first,stop=(g-mid)%q,2*g
        else:
            first,stop=g-half+(-origin)%q,g+half
        ok[first:stop:q]=bytes(len(range(first,stop,q)))
        if q in milestones:
            sizes.append(sum(ok[g-half:g+half]))
            if len(sizes)==1:
                left=[d for d in range(1,half+1) if ok[g-d]][55]
                right=[d for d in range(half) if ok[g+d]][55]
    # Sum nearest-left-prime choices, requiring an empty right prefix and a large gap.
    empty=[1.]
    for d in range(g):
        empty.append(empty[-1]*(1-(p if d<half else outside)*ok[g+d]))
    pending,score=1.,0.
    for d in range(1,g):
        v=(p if d<=half else outside)*ok[g-d]
        if d>left:score+=pending*v*empty[max(right+1,g-d)]
        pending*=1-v
    return sizes,(score+pending*empty[right+1])*1.e13

def main():
    a=parse()
    patterns=(a.root/'frontier/cover/custom.14400.379').read_text().splitlines()
    with (a.work/'limits.tsv').open() as f:
        settings={int(r['row']):policies(r) for r in csv.DictReader(f,delimiter='\t')}
    starts={}
    probes=0
    worst=0.
    for i,pat in enumerate(patterns,1):
        entries=map(int,pat.split()[1:])
        b=-sum(r*(step//q)*pow(step//q,-1,q) for r,q in zip(entries,wheel,strict=True))%step
        starts[i]=b
        data=get(a,i)
        L=log(b+step*(a.start+8192*a.blocks))
        # Check the first, last and two interior rows of each dump in both samples.
        for m,c,x,y,z,s in data.T[np.linspace(0,data.shape[1]-1,4,dtype=int)]:
            sizes,score=direct(b+int(m)*step,L)
            assert sizes==[c,x,y,z]
            worst=max(worst,abs(score-s)/s)
            probes+=1
    assert probes==32 and worst<1.e-10
    print('test' if a.test else 'train',probes,'sampled windows, four counts matched, relative score error < 1e-10')
    if not a.test:return
    passed=calls=changed=0
    for i,methods in settings.items():
        data=get(a,i)
        _,c,x,y,z,_=data
        u,v,w,q=dict(methods)['margin']
        left=(c<=u)&(x<=v)&(y<=w)
        passed+=int(left.sum())
        calls+=int((left&(abs(z-q)<=2)).sum())
        changed+=int((choose(data,*methods[2])[0]!=choose(data,*methods[3])[0]).sum())
    print('After three filters',passed,'margin score calls',calls,'decisions different from position',changed)
    with (a.root/'frontier/results.tsv').open() as f,(a.work/'retained.tsv').open('w') as out:
        write=csv.writer(out,delimiter='\t',lineterminator='\n').writerow
        write('run multiplier gap merit depth16 depth32 depth65 depth196 score base cascade position margin'.split())
        for r in csv.DictReader(f,delimiter='\t'):
            if r['run'][0]!='c':continue
            i=int(r['run'][1:])
            m=int(r['multiplier'])
            origin=starts[i]+step*m
            assert origin+int(r['left_offset'])==int(r['first_prime'])
            counts,score=direct(origin,log(origin))
            assert counts[0]==int(r['survivors'])<=a.cuts[i]
            chosen=[int(choose(np.array([[m,*counts,score]]).T,*rule)[0][0]) for rule in settings[i]]
            write([r['run'],m,r['gap'],r['merit'],*counts,f'{score:.9g}',*chosen])
if __name__=='__main__':main()
