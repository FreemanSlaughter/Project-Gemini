"""Constants for the two-prime omission search."""
from pathlib import Path
import csv,math,sys

HERE=Path(__file__).resolve().parent
N=15200
HALF=N//2
FIRST=31_457_281
BLOCKS=16
STEP=16_384
LAST=FIRST+STEP*BLOCKS-1
K=56
LEVELS=(16384,32768,65536,196607)
TARGET=42.540184521013998
isprime=bytearray([1])*(LEVELS[-1]+1)
for k in range(2,math.isqrt(len(isprime))+1):
    if isprime[k]:
        isprime[k*k::k]=bytes(len(range(k*k,len(isprime),k)))
PRIMES=[q for q in range(2,len(isprime)) if isprime[q]]
PS=[q for q in PRIMES if q<=419]
M=math.prod(q for q in PS if q<=359)
ARMS=('401','409','419')
def rows(directory,table):
    with (directory/table).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))
def covers(directory):
    path=directory/'patterns.txt'
    for line in path.read_text().splitlines():
        c,q,p,*values=map(int,line.split())
        assert len(values)==len(PS) and q in PS and p in PS and 373<=q<p<=419
        yield c,(q,p),dict(zip(PS,values,strict=True))
def crt(rs):
    a=math.prod(rs)
    return a,-sum(t*(a//p)*pow(a//p,-1,p) for p,t in rs.items())%a
def project(rs):
    a,b=crt({q:r for q,r in rs.items() if q<=359})
    assert a==M
    return b
def distance(b,d):
    return min((b-d)%M,(d-b)%M,(b+d)%M,(-b-d)%M)
def reference(path):
    for line in path.read_text().splitlines():
        vals=list(map(int,line.split()))[1:]
        primes=[q for q in PS if q<=359]
        assert len(vals)>=len(primes)
        yield project(dict(zip(primes,vals[:len(primes)],strict=True)))
def prior(root):
    result=set()
    for folder in ('aim','early359','expansion','frontier','cascade','staged9','sprint9','lift9'):
        for path in (root/folder/'cover').glob('custom.*'):
            if int(path.suffix[1:])>=359:result.update(reference(path))
    return result
def cmd(exe,r,first=FIRST,blocks=BLOCKS,mode='cascade'):
    return [exe,*map(str,[N,r['row'],first,blocks,r['cap16'],K,mode,r['cap32'],r['cap65'],r['cap196']])]
