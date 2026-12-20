"""Independently verify the optional binary prime chain with exact Python arithmetic."""
import argparse,hashlib
from pathlib import Path

BASES=(2,3,5,7,11,13,17,19,23,29,31,37)

def require(condition,msg):
    if not condition:raise ValueError(msg)

def prime(n):
    require(41<=n<2**70,'number outside the proved input range')
    if n%2==0:return False
    d=n-1
    s=(d & -d).bit_length()-1
    d>>=s
    for a in BASES:
        y=pow(a,d,n)
        if y==1 or y==n-1:continue
        for _ in range(1,s):
            y=y*y%n
            if y==n-1:break
        else:return False
    return True

def check(low,high,bound,chain,log,stride=1):
    require(10**12<=low<high<2**70 and 2<=bound<=65534 and bound%2==0 and stride>=1,'bad inputs')
    lines=log.read_text().splitlines()
    require(len(lines)>=2 and lines[0].startswith('CHAIN '),'missing header')
    first,last,threshold=map(int,lines[0].split()[1:])
    require(first<=low<high<=last and threshold==bound,'anchor error')
    require(prime(first) and prime(last),'composite anchor')
    require(not any(prime(j) for j in range(first+2,low+1,2)),'closer lower prime')
    require(not any(prime(j) for j in range(last-2,high-1,-2)),'closer upper prime')
    hits=[]
    raw=chain.read_bytes()
    first_sample=int.from_bytes(hashlib.sha256(raw).digest()[:8],"big")%stride
    count=examined=pos=0
    p=first
    while pos<len(raw):
        c=raw[pos]
        pos+=1
        if c==255:
            require(pos+2<=len(raw),'truncated escape')
            g=raw[pos]*256+raw[pos+1]
            pos+=2
            require(g>bound or bound-g>508,'unnecessary escape')
        else:g=bound-2*c
        q=p+g
        if g<2 or g%2 or q>last:raise ValueError('invalid encoded step')
        count+=1
        if (count-1)%stride==first_sample or q==last or g>bound:
            require(prime(q),f'composite endpoint {q}')
            examined+=1
        if g>bound:
            require(prime(p) and not any(prime(j) for j in range(p+2,q,2)),f'bad excess gap at {p}')
            hits.append((g,p,q))
        p=q
    require(p==last,'wrong final anchor')
    require(lines[1:-1]==[f'GAP {g} {p} {q}' for g,p,q in hits],'incorrect reported gaps')
    end=lines[-1].split()
    require(len(end)==11 and end[:2]==['DONE','through'] and end[3::2]==['links','tests','gaps','CPU'],'bad trailer')
    require((int(end[2]),int(end[4]),int(end[8]))==(last,count,len(hits)),'trailer mismatch')
    return first,last,hits,count,examined

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('low',type=int)
    cli.add_argument('high',type=int)
    cli.add_argument('bound',type=int)
    cli.add_argument('chain',type=Path)
    cli.add_argument('log',type=Path)
    cli.add_argument('--stride',type=int,default=1,help='Sample every Sth step for primality with an offset from SHA-256. Full verification uses S=1.')
    a=cli.parse_args()
    first,last,hits,count,examined=check(a.low,a.high,a.bound,a.chain,a.log,a.stride)
    print('Full verification' if a.stride==1 else 'Sampled verification')
    print('From',first,'through',last,'links',count,'tested right endpoints',examined,'excess gaps',len(hits))
