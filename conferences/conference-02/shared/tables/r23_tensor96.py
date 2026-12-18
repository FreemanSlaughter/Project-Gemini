"""Exact integer verification. Run python3 r23_tensor96.py [mix96|single96|sole96 ...]."""
from math import isqrt
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import json, sys
root=Path(__file__).resolve().parent
def check(ok):
    if not ok: raise ValueError("tensor96 verification failed")
def prime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def rows(t):
    n=96
    check(len(t)==n and t==sorted(set(t)) and t[0]==0 and t[-1]==530)
    for p in range(2,n+1):
        if prime(p):check(len({j%p for j in t})<p)
    a=2*n*(n-1)*(n-2)
    b=3*n*(n-1)+90*n*n+49**2*n
    c=90*n-2*46**2
    def g(s):return c*s*s-a*s-b
    check(g(389)<0<g(400) and c*800>a)
    r=4939352**2-n**3*27815389
    check(r<0)
    ps=[p for p in range(101,1362) if prime(p)]
    pairs=len(ps)*(len(ps)-1)//2
    cnt=sum(p>=179 for p in ps)
    single=sum(prime(p) for p in range(1362,160001))
    return dict(A=a,B=b,C=c,green=g(400),red=g(389),red1361=r,
                primes=len(ps),pairs=pairs,mixed_gram=748,mixed_direct=pairs-748,
                mixed_min=96660126353124,sole=cnt,masks=cnt*2**26,
                single=single,single_gram=2809,single_direct=single-2809,
                single_min=237251113024,primitive=15630)
def replay(data,choices):
    t=data['pool']
    v=rows(t)
    check(data['rationals']=={k:dict(num=x,den=1) for k,x in v.items()})
    expected={'mix96':'{pairs} pairs {mixed_gram} spectral 0 miss min {mixed_min}',
       'single96':'primitive {primitive} primes {single} gram {single_gram} miss 0 minimum {single_min}',
       'sole96':'count {sole}'}
    with TemporaryDirectory() as d:
        for name in choices or expected:
            check(name in expected)
            exe=Path(d)/name
            run(['g++','-O3','-march=native','-std=c++17',root/('r23_'+name+'.cpp'),'-o',exe],check=True)
            def output(*args):
                return run([exe,*args],input=' '.join(map(str,t))+'\n',capture_output=True,text=True,check=True).stdout.strip()
            if name=='single96':
                check(output('1361','1361').splitlines()[0]=='miss 1361 L 4939352 S 27488472 M 27815389')
            out=output()
            print(name,out,flush=True)
            check(out==expected[name].format(**v))
if __name__=='__main__':replay(json.loads(Path(__file__).with_suffix('.json').read_text()),sys.argv[1:])
