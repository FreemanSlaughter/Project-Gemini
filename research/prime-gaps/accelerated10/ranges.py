"""Prove disjointness of this campaign's window intervals, including non-primorial pilots."""
from groups import HERE,ROOT,GROUPS,PREVIOUS
from pathlib import Path
import csv,math,sys
from collections import Counter
from functools import lru_cache
sys.path.insert(0,str(ROOT/'pursuit'))
from review import PRIMES

@lru_cache(None)
def weights(primes):
    step=math.prod(primes)
    return step,[step//q*pow(step//q,-1,q) for q in primes]

def crt(values):
    step,coefs=weights(tuple(q for q,r in values))
    origin=-sum(w*r for w,(q,r) in zip(coefs,values,strict=True))%step
    assert all(0<=r<q and (origin+r)%q==0 for q,r in values)
    return step,origin

def standard(directory,p,n,row):
    path=directory/'cover'/f'custom.{n}.{p}'
    _,*values=map(int,path.read_text().splitlines()[row-1].split())
    return crt(list(zip([q for q in PRIMES if q<=p],values,strict=True)))

def mixed(directory,mode):
    path=directory/'patterns.txt'
    for i,line in enumerate(path.read_text().splitlines(),1):
        count,*v=map(int,line.split())
        if mode=='swap409':
            q,r,*vals=v
            pairs=[(p,x) for p,x in zip([p for p in PRIMES if p<=419],vals,strict=True) if p not in (q,r)]
        else:
            pairs=[(p,x) for p,x in zip([p for p in PRIMES if p<=541],v,strict=True) if x>=0]
        a,b=crt(pairs)
        ok=bytearray([1])*15200
        for p,x in pairs:ok[x::p]=bytes(len(range(x,15200,p)))
        assert sum(ok)==count
        yield i,a,b

def table(path):
    with path.open() as f:return list(csv.DictReader(f,delimiter='\t'))

def past():
    for folder in PREVIOUS:
        for r in table(ROOT/folder/'counts.tsv'):
            name=r['run']
            n,p=int(r['window_length']),int(r['primorial_bound'])
            yield folder+'/'+name,n,*standard(ROOT/folder,p,n,int(name[1:])),int(r['first_m']),int(r['last_m'])
    for i in range(1,5):
        yield f'window7/{i}',13600,*standard(ROOT/'early359',359,13600,i),200000000,201048575
    for i in range(1,169):
        yield f'lift9/{i}',15200,*standard(ROOT/'lift9',409,15200,i),1,7*16384

def current():
    for tag,p,n,m0,blocks,k,cuts in GROUPS:
        for i in cuts:
            step,base=standard(HERE,p,n,i)
            bits=517 if p==367 else 569 if p==401 else 621
            assert (step*(m0+blocks*16384)+base+n).bit_length()<=bits
            yield tag+str(i),n,step,base,m0,m0+blocks*16384-1
    for i in range(1,129):
        yield f'opt409/{i}',15200,*standard(ROOT/'opt409',409,15200,i),1,7*16384
    followup=table(ROOT/'select10/plan.tsv')
    assert sorted(int(r['row']) for r in followup)==list(range(17,129))
    for r in followup:
        i=int(r['row'])
        yield f'select10/{i}',15200,*standard(ROOT/'opt409',409,15200,i),114689,376832
    for r in table(ROOT/'beyond10/rows.tsv'):
        p,i=int(r['wheel']),int(r['row'])
        yield f'beyond10/{p}/{i}',15200,*standard(ROOT/'beyond10',p,15200,i),1,int(r['next_m'])-1
    extension={int(r['row']) for r in table(ROOT/'swap409/rows.tsv') if r['arm'] in ('401','409')}
    assert len(extension)==40
    for name,first in [('swap409',31457281),('high10',10485761)]:
        for i,a,b in mixed(ROOT/name,name):
            blocks=24 if name=='swap409' and i in extension else 16
            yield f'{name}/{i}',15200,a,b,first,first+blocks*16384-1

    for r in table(ROOT/'broad10/rows.tsv'):
        # Each matched pair shares a center, so compare only the larger interval.
        if r['mode']!='scaled':continue
        p,n,i=map(int,(r['wheel'],r['width'],r['row']))
        a,b=standard(ROOT/'broad10',p,n,i)
        c,d=standard(ROOT/'broad10',p,15200,i)
        assert a==c and b+n//2==d+7600 and n>=15200
        yield f'broad10/{p}/{i}',n,a,b,1,262144

def audit():
    prior=list(past())
    size=len(prior)
    totals=Counter()
    ns=Counter()
    tests=0
    for key,n,a,b,l,u in current():
        assert a>=n and l<=u
        label=key.split('/')[0] if '/' in key else 'production'
        ns[label]+=1
        totals[label]+=u-l+1
        for other,w,c,d,m,e in prior:
            tests+=1
            if b+a*l>c*e+d+w-1 or b+a*u+n-1<c*m+d:continue
            g=math.gcd(a,c)
            if (b-d)%g<w or (d-b)%g<n:raise ValueError(f'Possible overlap {key} vs {other}')
        prior.append((key,n,a,b,l,u))
    print('campaign rows windows')
    for key in ns:print(key,ns[key],totals[key])
    print('total',sum(ns.values()),sum(totals.values()))
    print('Earlier rows',size,'interval comparisons',tests)
    # A rejected 401# design was also scanned. Report exactly why it is excluded.
    a,b=standard(HERE,401,15200,2)
    c,d=standard(HERE,409,15200,1)
    assert c==409*a and d==b+105*a
    count=(47366144-105)//409
    print('Excluded b2 common windows with opt409/1 and c1',count,7*16384,count-7*16384)
if __name__=='__main__':audit()
