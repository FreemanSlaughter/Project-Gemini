"""Finite crosses on I=(X/2,X]. Python 3 and numpy. --generate writes JSON, --red loses repeated 5.
Use D=sqrt(X), frozen X in all bin tests, z=3. Both y=3 and 5 are forced.
E=Lambda(n-2)-S. All reported sums divided by S X/(2 log X).
"""
from math import isqrt
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import sys, json
assert __debug__
XX=[3180000,3190000,3200000,3300000,3350000,3400000]
N=max(XX); S=10**8; G=10**16
def rat(x):
    x=Q(x)
    return dict(num=x.numerator,den=x.denominator)
def logratio(a,b):
    # lower sum for 2 atanh(a/b), at a/b<=1/3. Tail after 12 terms <1/G*1200.
    assert 0<=3*a<=b
    A=a; B=b; s=0
    for j in range(1,24,2):
        s+=2*G*A//(j*B)
        A*=a*a;B*=b*b
    return s
ln2=logratio(1,3)
assert Q(2,25*3**25)*Q(9,8)*G<1200
def loglo(n):
    k=n.bit_length()-1
    assert 0<=k<=21
    return (k*ln2+logratio(n-(1<<k),n+(1<<k)))//(G//S)
# at most (k+1)*1212/G lost plus a final floor. Upper = lower+2 at scale S.
P=bytearray([1])*(N+1); P[0:2]=b'\0\0'
for i in range(2,isqrt(N)+1):
    if P[i]:P[i*i::i]=bytes((N-i*i)//i+1)
# Infinite product Sstar=2 prod_{p>2} (1-1/(p-1)^2).
# The missing loss in the product is <= sum_{k>=N} k^-2 <= 1/(N-1).
s0=s1=2*G
mang=np.zeros(N+1,dtype=np.int64)
liou=np.ones(N+1,dtype=np.int8)
for p in range(2,N+1):
    if not P[p]:continue
    if p>2:
        b=(p-1)**2
        s0=s0*(b-1)//b
        s1=s1-s1//b
    logp=loglo(p); d=p
    while d<=N:
        mang[d]=logp;liou[d::d]*=-1;d*=p
s0=s0*(N-2)*S//(G*(N-1));s1=(s1*S+G-1)//G
assert S<s0<s1<2*S
forms=[
 (931,8,4,40,dict(S=30,L=36,SS=48,SL=42,LL=36,SSS=30,SSL=42,SLL=42)),
 (933,83,37,46,dict(S=-45,SS=108,SL=63,LL=18,SSS=3,SSL=63,SLL=63)),
 (934,1218,582,0,dict(A=-1446,B=-1176,C=-636,D=-636,AA=1092,AB=822,AC=282,AD=282,BB=552,BC=12,BD=12,CC=-528,CD=-528,AAA=-1158,AAB=-618,AAC=282,AAD=147,ABB=-78,ABC=282,ACC=282,BBB=-78,BBC=282,BCC=191,AAAA=549,AAAB=12,AAAC=-636))]
def word(d,X,t,y):
    w=''
    for p in range(2,d+1):
        if d%p:continue
        if p<=y or d%(p*p)==0:return None
        if t==934:w+='ABCD'[(p**20>=X**3)+(p**6>=X)+(p**4>=X)]
        else:w+='L' if p**6>=X else 'S'
        d//=p
        if d==1:return w
    raise AssertionError
def classify(b):return '+' if b[0]>0 else '-' if b[1]<0 else '0' if b[0]==b[1]==0 else '?'
rows=[]
for X in XX:
    nums=np.arange(X//2+1,X+1,dtype=np.int64)
    nums=nums[(nums%2!=0)&(nums%3!=0)]
    l=liou[nums].astype(np.int64); E=mang[nums-2]-s0
    logX=loglo(X)
    def box(f,b=1):
        # E approximated from above by s1-s0 or below by 2.
        assert int(np.abs(E).max())*int(np.abs(f).max())*len(E)<2**63
        m=int(f@E)
        err=max(s1-s0,2)*int(np.abs(f).sum())
        vals=[Q(2*u*v,b*w*X*S) for u in [m-err,m+err] for v in [logX,logX+2] for w in [s0,s1]]
        return [min(vals),max(vals)]
    H=box(l)
    for t,c,b,default,co in forms:
        for y in (3,5):
            base=np.full(X+1,c,dtype=np.int64)
            for d in range(2,isqrt(X)+1):
                w=word(d,X,t,y)
                if w:base[d::d]+=co.get(w,0)-default
            r=base[nums]
            keep=nums%5!=0 if y==5 else np.ones_like(nums,dtype=bool)
            j=np.zeros_like(nums)
            idx=~keep
            if '--red' in sys.argv:idx=idx&(nums%25!=0)
            m=nums[idx]//5
            j[idx]=base[m]+b*liou[m].astype(np.int64)
            total=l*b+j
            rough=(l*b-r)*keep
            assert np.array_equal(total-r,rough), 'least-factor identity fails'
            B=dict(H=H,J=box(j,b),R=box(r,b),HJ=box(total,b),HJminusR=box(rough,b),
                   cofactor=box(-l*(~keep)),repeated=box(j*(nums%25==0),b))
            marks=''.join(classify(B[k]) for k in ['HJ','HJminusR'])
            print(X,t,y,marks,*('%+.6f'%(float(sum(v)/2)) for v in B.values()))
            rows.append(dict(X=X,t=rat(Q(t,100)),cut=y,natural=bool((5**t<=X**100)==(y==5)),sign=marks,
                    bounds={k:list(map(rat,v)) for k,v in B.items()}))
assert len(rows)==36 and sum(r['natural'] for r in rows)==18
assert all(r['sign']=='-+' for r in rows)
assert all(rows[i]['bounds']['cofactor']==rows[i+2]['bounds']['cofactor']==rows[i+4]['bounds']['cofactor'] for i in range(1,36,6))
out=dict(framework="Finite only. z=3, y=3 or 5, D=sqrt X. U*=Sstar X/(2 log X). sign order HJ,HJminusR.",
         singular=list(map(rat,[Q(s0,S),Q(s1,S)])),red="omit multiples of 25 after removing 5",rows=rows)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(out,indent=1)+'\n')
assert json.loads(p.read_text())==out
