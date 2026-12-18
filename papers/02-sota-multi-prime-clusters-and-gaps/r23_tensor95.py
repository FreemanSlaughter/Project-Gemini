"""Exact replay. python3 r23_tensor95.py [single95|sole95|arithmetic ...].
The mixed-factor calculation is independently replayed by r23_power95.py.
"""
from pathlib import Path
from math import isqrt
from tempfile import TemporaryDirectory
from subprocess import run
import json,sys
root=Path(__file__).resolve().parent
def check(x):
    if not x:raise ValueError("tensor95 verification failed")
def prime(q):return q>=2 and all(q%j for j in range(2,isqrt(q)+1))
def shifts(t,n,d):
    check(len(t)==n and t==sorted(set(t)) and t[0]==0 and t[-1]==d)
    for p in range(2,n+1):
        if prime(p):check(len({x%p for x in t})<p)
def rows(t,u):
    shifts(t,95,518)
    shifts(u,88,482)
    check(t==json.loads((root/'r23_power95.json').read_text())['pool'])
    check(u==[v-4 for v in json.loads((root/'r23_palette.json').read_text())['pool89'][1:]])
    n=95
    a=61*n-3*32**2
    b=2*n*(n-1)*(n-2)
    c=61*n*n+n*36**2+3*n*(n-1)
    def g(s):return a*s*s-b*s-c
    r=7214886**2-n**3*61243456
    check(g(610)<0<g(620) and 1240*a>b and r<0)
    count=sum(prime(q) for q in range(179,2898))
    total=sum(prime(q) for q in range(2898,620**2+1))
    i=sum(x%4==0 for x in u)
    j=len(u)-i
    check(i==47 and j==41)
    cap=max(x*x+y*y for x in range(1,11,2) for y in range(1,11,2) if x+y<=10)
    cost=i*i+j*j+(121-cap)*88
    check(cap==82 and 6*1220<=cost<6*1221)
    return dict(a=a,b=b,c=c,green=g(620),red=g(610),red2897=r,
       sole=count,masks=count*2**25,single=total,gram=6288,direct=total-6288,
       minimum=1289007154114,primitive=15315,even=i,odd=j,cap=cap,cost=cost)
def replay(doc,choices):
    t=doc['pool']
    v=rows(t,doc['split'])
    check(doc['rationals']=={k:dict(num=x,den=1) for k,x in v.items()})
    print('arithmetic verified',flush=True)
    expected={'single95':'primitive {primitive} primes {single} gram {gram} miss 0 minimum {minimum}',
              'sole95':'count {sole}'}
    with TemporaryDirectory() as d:
        for name in choices or expected:
            if name=='arithmetic':continue
            check(name in expected)
            exe=Path(d)/name
            run(['g++','-O3','-march=native','-std=c++17',root/('r23_'+name+'.cpp'),'-o',exe],check=True)
            def output(*args):
                return run([exe,*args],input=' '.join(map(str,t))+'\n',text=True,capture_output=True,check=True).stdout.strip()
            if name=='single95':
                check(output('2897','2897').splitlines()[0]=='miss 2897 L 7214886 S 38201826 M 61243456')
            result=output()
            print(result,flush=True)
            check(result==expected[name].format(**v))
if __name__=='__main__':replay(json.loads(Path(__file__).with_suffix('.json').read_text()),sys.argv[1:])
