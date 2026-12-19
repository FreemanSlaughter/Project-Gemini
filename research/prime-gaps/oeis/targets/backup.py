"""Presieve complementary lower offsets for strong primorial starting points.

Run prepare.sh before this script. Output files marked # use primorials.
Model scores assume independent outcomes and need experimental verification.
"""
import bisect
import math
from pathlib import Path
import sys
import subprocess
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from compare import terms, compare_catalogs

records = HERE.parent.parent/'records'
combined = set.union(*compare_catalogs(records))
merit = {}
for line in (records/'allgaps.sql').open():
    if line.startswith('INSERT INTO gaps '):
        c = line[24:].split(',')
        merit[int(c[0])] = float(c[7])
for row in (records/'merits.txt').open():
    g,m = row.split()[:2]
    merit[int(g)] = max(float(m), merit.get(int(g),0))

isprime = bytearray([1])*300001
isprime[:2]=b'\0\0'
for i in range(2,550):
    if isprime[i]:
        isprime[i*i::i]=b'\0'*len(isprime[i*i::i])
primes = [q for q,b in enumerate(isprime) if b]
theta = [0.0]
for q in primes:
    theta.append(theta[-1]+math.log(q))

def estimate(n,upper,logn,prim):
    center = str(n)+('#' if prim else '')
    file = HERE/f'{center}.txt'
    if prim:
        with file.open('w') as out:
            subprocess.run([str(HERE/'factorial'),str(n),str(upper),'10000000','300000','primorial'],check=True,stdout=out)
    p = math.exp(.5772156649)*math.log(1e7)/logn
    new=improved=0.
    with (HERE/f'{center}.eligible').open('w') as out:
        for i,row in enumerate(file.open(),1):
            q,gap = map(int,row.split())
            assert gap == q + upper
            prob = p*(1-p)**(i-1)
            if gap not in combined:
                new += prob
            elif merit[gap]+0.00005 < gap/logn:
                improved += prob
            else:
                continue
            print(q,gap,i,merit.get(gap,0),f'{gap/logn:.7f}', file=out)
    print(center, upper, int(logn/math.log(10))+1,round(1/p), f'{new:.5f}',f'{improved:.5f}',f'{new+improved:.5f}',f'{1000*(new+improved)*p*(20000/logn)**2.4:.5f}', flush=True)

print('center k digits E_tests P_unlisted P_improve P_any cost_score', flush=True)
for v,n in sorted(((v,n) for n,v in terms('A033932').items()),reverse=True)[:5]:
    estimate(n,v,math.lgamma(n+1),False)
upper=terms('A005235')
exceptions=set(terms('A014545').values())|set(terms('A057704').values())
for n in (3614,3662,3726,4051,4091,4358,4810,4874,5149):
    assert n not in exceptions
    estimate(primes[n-1],upper[n],theta[n],True)
