"""Rank two design pools and check overlap against the catalogue and prior searches."""
from pathlib import Path
from math import gcd,prod
import argparse
import csv
import sys

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('root',type=Path,nargs='?',default=Path(__file__).resolve().parent.parent)
parser.add_argument('--next',type=Path)
parser.add_argument('--choose',action='store_true')
args=parser.parse_args()
root=args.root.resolve()
sys.path.insert(0,str(root/'pursuit'))
from review import expand,PRIMES,cutoff
ps=[p for p in PRIMES if p<=401]
A=prod(ps)
width=15200
blocks=2891
cover=Path('cover/custom.15200.401')
size=20

def start(residues,qs):
    mod=prod(qs)
    return -sum(r*(mod//p)*pow(mod//p,-1,p) for p,r in zip(qs,residues,strict=True))%mod

def distance(a,b,mod):
    return min((a-b)%mod,(b-a)%mod,(a+b)%mod,(-a-b)%mod)

cat=[]
for line in (root/'records/allgaps.sql').open():
    if not line.startswith('INSERT INTO gaps VALUES('):continue
    row=next(csv.reader([line.partition('(')[2].strip()[:-2]],quotechar="'"))
    if 164<=int(row[8])<=172:
        cat.append(expand(row[9]))

def previous(prime,paths):
    qs=[p for p in ps if p<=prime]
    vals={start(map(int,line.split()[1:]),qs) for path in paths for line in path.read_text().splitlines()}
    return prod(qs),vals

prior=[(A,cat)]
prior.append(previous(359,[f for d in ('aim','early359','expansion') for f in (root/d/'cover').glob('custom.*.359')]))
prior.append(previous(367,[root/'expansion/cover/custom.13800.367',(args.next or root/'next8')/'cover/custom.13800.367']))

def separations(b,seen):
    return [min((distance(b,z,m) for z in pool),default=m) for m,pool in prior+[(A,seen)]]

def choose():
    candidates=[]
    for name,src,score in [('210','raw','scores'),('210r','alt','ascore')]:
        lines=Path(f'build/{src}.txt').read_text().splitlines()
        scores=Path(f'build/{score}.txt').read_text().splitlines()[1:]
        assert len(scores)==len(lines)==768
        candidates.extend((name,l,s) for l,s in zip(lines,scores))
    candidates.sort(key=lambda t:-float(t[2].split()[-1]))
    seen=[]
    used=set()
    print('row','pool','pool_row','origin','changes','offsets','cutoff','fraction','predicted','rate',sep='\t')
    with cover.open('w') as out:
        for name,line,score in candidates:
            i,n,c,mean,sd,rawp,cut,frac,kept,sel,rate=score.split()
            origin,_,_,_,count,*values=line.split()
            assert count==c and int(n)==width
            vals=list(map(int,values))
            changes=tuple(p for p,r in zip(ps,vals,strict=True) if p>7 and int(origin)%p!=r)
            assert 1<=len(changes)<=2
            if changes in used:continue
            b=start(vals,ps)
            if min(separations(b,seen))<=10**6:continue
            used.add(changes)
            seen.append(b)
            print(count,*vals,file=out)
            print(len(seen),name,i,origin,'+'.join(map(str,changes)),count,cut,frac,sel,rate,sep='\t')
            if len(seen)==size:break
    assert len(seen)==size

def audit():
    minimum=[A]*4
    seen=[]
    for line in cover.read_text().splitlines():
        c,*vals=map(int,line.split())
        b=start(vals,ps)
        assert all(0<=r<p and (b+r)%p==0 for p,r in zip(ps,vals,strict=True))
        assert c==sum(gcd(b+j,A)==1 for j in range(width))
        assert (b+(1+blocks*16384)*A+width).bit_length()<=569
        assert (b+(1+(blocks+1)*16384)*A+width).bit_length()>569
        minimum=list(map(min,minimum,separations(b,seen)))
        seen.append(b)
    assert min(minimum)>10**6 and len(seen)==size
    print('Bits, floor((2^569-1)/401#), complete blocks from m=1')
    print(A.bit_length(),(2**569-1)//A,blocks)
    print('Checked rows',size,'interval width',width,'inclusive multipliers',1,blocks*16384)
    print('Minimum winning gaps at outer window edges',cutoff(A+min(seen))[0],cutoff(blocks*16384*A+max(seen)+width-1)[0])
    for (_,pool),label,dist in zip(prior+[(A,seen)],['catalogue starts','359# starts','367# starts','401# starts'],minimum):
        print('Minimum separation from',len(pool),label,dist)

if __name__=='__main__':
    choose() if args.choose else audit()
