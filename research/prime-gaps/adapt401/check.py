"""Compare direct 401# nearest-prime sums against the fast ranker at known coordinates."""
import math
import csv
import sys
from retention import STEP,PS,N,DEPTHS,offsets
from fit import cli,dump,HERE

def independent(start,L):
    # Adapt the direct 367# check to 401# and a width of 15,200.
    goal=int(L*42.540184521013998)+1
    h=N//2
    origin=start+h-goal
    alive=bytearray([1])*(2*goal)
    counts=[]
    thresholds={max(p for p in PS if p<=d) for d in DEPTHS}
    pin=pout=1/L
    for q in PS:
        pin/=1-1/q
        if q<=401:
            pout=pin
            i,j=-origin%q,2*goal
        else:
            i,j=goal-h+(-start)%q,goal+h
        alive[i:j:q]=bytes(len(range(i,j,q)))
        if q in thresholds:
            counts.append(sum(alive[goal-h:goal+h]))
            if len(counts)==1:
                left=next_shift(alive,goal,-1,h)
                right=next_shift(alive,goal,1,h)
    # Product of no-prime probabilities on the right at all prefix lengths.
    free=[1.]
    for s in range(goal):
        p=(pin if s<h else pout)*alive[goal+s]
        free.append(free[-1]*(1-p))
    # Condition on each possible location of the closest prime to the left.
    empty=1.
    terms=[]
    for s in range(1,goal):
        p=(pin if s<=h else pout)*alive[goal-s]
        if s>left and p:
            terms.append(empty*p*free[max(right+1,goal-s)])
        empty*=1-p
    terms.append(empty*free[right+1])
    return counts,math.fsum(terms)*1.e13

def next_shift(alive,mid,sign,h):
    sites=range(1,h+1) if sign<0 else range(h)
    return [s for s in sites if alive[mid+sign*s]][55]

def check(root,exe):
    B=dict(offsets(root))
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('run m depth16 depth32 depth65 depth196 scaled_score relative_error'.split())
    with (HERE/'retention.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            i=int(row['run'][1:])
            m=int(row['m'])
            first=1+16384*((m-1)//16384)
            values=dump(root,exe,i,first,1,int(row['depth16']))
            hit,=values[values[:,0]==m]
            counts,mass=independent(B[i]+STEP*m,math.log(B[i]+STEP*(first+8192)))
            error=abs(hit[5]/mass-1)
            assert counts==list(hit[1:5])==[int(row[k]) for k in ('depth16','depth32','depth65','depth196')]
            assert error<1.e-10
            write([row['run'],m,*counts,f'{mass:.11g}',f'{error:.3g}'])

if __name__=='__main__':
    a=cli()
    check(a.root.resolve(),a.exe)
