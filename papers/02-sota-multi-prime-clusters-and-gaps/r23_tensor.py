"""Run from the paper directory with Python 3.10+ and g++.
Run all with no arguments or select a subset, e.g. python3 r23_tensor.py spike mixed.
The C++ checks use only integer arithmetic, in sequence.
"""
from math import isqrt
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import json,sys
root=Path(__file__).resolve().parent
def check(c):
    if not c:raise ValueError("tensor verification failed")
def prime(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def replay(data,choices):
    t=data['pool']
    check(len(t)==97 and t==sorted(set(t)) and t[0]==0 and t[-1]==536)
    for p in range(2,98):
        if prime(p):check(len({j%p for j in t})<p)
    ps=[p for p in range(101,659) if prime(p)]
    n=97
    A=2*n*(n-1)*(n-2)
    B=3*n*(n-1)+193*n*n+99**2*n
    def g(s):return (193*n-n*n)*s*s-A*s-B
    check(g(191)<0<g(204) and 2*9312*204>A and 204**2<42000)
    cnt=sum(p>=179 for p in ps)
    pairs=len(ps)*(len(ps)-1)//2
    nspike=sum(prime(q) for q in range(659,42001))
    check(11378208**2<95**3*225371838)
    r=dict(A=A,B=B,green=g(204),red=g(191),sole=cnt,masks=cnt*2**26,pairs=pairs,
      spike=nspike,spike_min=2,worst=13229,mixed_direct=pairs-214,mixed_gram=214,
      gram_min=491390538204924,red_518=11378208**2-95**3*225371838)
    check(data['rationals']=={k:dict(num=v,den=1) for k,v in r.items()})
    expected={'mixed':f'{pairs} pairs 214 spectral 0 miss min 491390538204924',
              'spike':f'nprimes {nspike} margin 2 p 13229','sole':f'count {cnt}'}
    with TemporaryDirectory() as d:
        for name in choices or list(expected):
            check(name in expected)
            exe=Path(d)/name
            run(['g++','-O3','-march=native','-std=c++17',root/('r23_'+name+'.cpp'),'-o',exe],check=True)
            out=run([exe],input=' '.join(map(str,t))+'\n',capture_output=True,text=True,check=True).stdout.strip()
            print(name,out,flush=True)
            check(out==expected[name])
if __name__=='__main__':replay(json.loads(Path(__file__).with_suffix('.json').read_text()),sys.argv[1:])
