"""Local AP main terms for r25_cross.py. Requires r25_cross.json alongside.
Run with --generate to write JSON. --red replaces phi(d) by d.
"""
import sys,json,hashlib
from pathlib import Path
from math import isqrt
from fractions import Fraction as Q
assert __debug__
f=Path(__file__).with_name('r25_cross.json')
assert hashlib.sha256(f.read_bytes()).hexdigest()=='47d876b6e9c09d046a0900a64489526a15976b744ea6b4fde6a5bacca129cb29'
src=json.loads(f.read_text())
def pair(v):return tuple(Q(i['num'],i['den']) for i in v)
def chain(a,b):return (a[0]-b[1],a[1]-b[0])
def mag(a):return max(abs(i) for i in a)
def logX(n):
    k=n.bit_length()-1
    def g(x):return sum(2*x**j/j for j in range(1,26,2))
    l=k*g(Q(1,3))+g(Q(n-2**k,n+2**k))
    return l,l+Q(2*(k+1)*9,8*27*3**27)
def hull(a):
    a=list(a)
    return min(a),max(a)
def box(a):return [dict(num=i.numerator,den=i.denominator) for i in (Q((x*10**10).__floor__() if j==0 else (x*10**10).__ceil__(),10**10) for j,x in enumerate(a))]
# Independent generation by successively adjoining primes.
c1=dict(S=30,L=36,SS=48,SL=42,LL=36,SSS=30,SSL=42,SLL=42)
c2=dict(S=-45,SS=108,SL=63,LL=18,SSS=3,SSL=63,SLL=63)
c3=dict(A=-1446,B=-1176,C=-636,D=-636,AA=1092,AB=822,AC=282,AD=282,BB=552,BC=12,BD=12,CC=-528,CD=-528,AAA=-1158,AAB=-618,AAC=282,AAD=147,ABB=-78,ABC=282,ACC=282,BBB=-78,BBC=282,BCC=191,AAAA=549,AAAB=12,AAAC=-636)
def local(X,t,y):
    c,b,a,co={931:(8,4,40,c1),933:(83,37,46,c2),934:(1218,582,0,c3)}[t]
    ds=[(1,1,'')]
    for p in range(y+1,isqrt(X)+1):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        letter='S' if p**6<X else 'L'
        if t==934:letter='A' if p**20<X**3 else 'B' if p**6<X else 'C' if p**4<X else 'D'
        ds+=[(d*p,phi*(p-1),w+letter) for d,phi,w in ds if (d*p)**2<=X]
    A=B=Q(0)
    for d,phi,w in ds:
        u=Q((co.get(w,0)-a if w else c),b)
        A+=u/(d if '--red' in sys.argv else phi)
        B+=u/d
    def scaled(a,b):
        return hull(l*(a*A/s-b*B) for l in logX(X) for s in pair(src['singular']))
    return scaled(Q(1,2),Q(1,3)), scaled(Q(1,8),Q(1,15)) if y==5 else (Q(0),Q(0))
rows=[]
for row in src['rows']:
    X=row['X'];t=int(100*Q(*[row['t'][k] for k in ['num','den']]));y=row['cut']
    r,j=local(X,t,y)
    B={k:pair(v) for k,v in row['bounds'].items()}
    err=chain(B['R'],r)
    jd=chain(chain(B['J'],j),B['cofactor'])
    frac=mag(err)/min(abs(x) for x in B['R'])
    print(X,t,y,*('%+.6f'%float(sum(v)/2) for v in [r,err,j,jd]),float(frac))
    rows.append(dict(X=X,t=row['t'],cut=y,R0=box(r),J0=box(j),Rerr=box(err),Jerr=box(jd),rel_hi=box((0,frac))[1]))
assert all(Q(r['rel_hi']['num'],r['rel_hi']['den'])<Q(72,1000) for r in rows), 'local approximation failed'
def rel(r):return Q(r['rel_hi']['num'],r['rel_hi']['den'])
worst=max(rows,key=rel)
assert worst['X']==3350000 and worst['cut']==5
assert all(pair(r['Jerr'])[1]<0 for r in rows if r['cut']==5)
out=dict(rows=rows,source='r25_cross.json',description='R0, J0 AP main terms in U* units. Jerr excludes the cofactor term. rel_hi bounds |R-R0|/|R|.',red='replace phi(d) by d')
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(out,indent=1)+'\n')
assert json.loads(p.read_text())==out
