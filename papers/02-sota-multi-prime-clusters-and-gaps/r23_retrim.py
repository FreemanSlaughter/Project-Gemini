"""Finite consequence of B3 simplex scores, using the original residue masks.
Run beside the five r23_*.json sources. No floating point or dependencies.
"""
import json,sys
from math import isqrt
from pathlib import Path
from itertools import combinations
from bisect import bisect_left
from fractions import Fraction as F

def check(c):
    if not c:raise ValueError("retrim mismatch")

def run(root):
    def data(key):return json.loads((root/('r23_'+key+'.json')).read_text())
    flag=bytearray([1])*440001
    for i in range(2,isqrt(len(flag))+1):
        if flag[i]:flag[i*i::i]=bytes(len(flag[i*i::i]))
    P=[i for i in range(3,len(flag)) if flag[i]]
    scores=data('poly_b3_records')['records']
    for h,k in [(6,447),(8,3490),(12,201800)]:
        item=scores[f'STD_PB3_M{h}']
        check(item['k']==k and item['eps']==[0,1])
        Q=F(item['Q_lo_num'],item['Q_lo_den'])
        check(49999*Q>50000*h>49970*Q)
    rows={}
    def trim(key,v,n):
        check(len(v)>=n)
        d,i=min((v[i+n-1]-v[i],i) for i in range(len(v)-n+1))
        check(bisect_left(v,v[i]+d)-i==n-1)
        rows[key]=[n,v[i],v[i]+d,d]
        return d
    def pool(lo,hi,r,n,omit,q=0):
        if q:
            mask=bytearray(q)
            for i in range(1,q):mask[((i*i-1)*pow(2,-1,q)-lo)%q]=1
            a=(mask*((hi-lo)//q+1))[:hi-lo+1]
        else:a=bytearray([1])*(hi-lo+1)
        xs=iter(r)
        for p in P:
            if p>n:break
            if p in omit:continue
            x=next(xs);check(0<=x<p)
            first=(x-lo)%p
            a[first::p]=bytes(len(a[first::p]))
        return [2*(i+lo)+bool(q) for i,u in enumerate(a) if u]
    f=data('fibers')['rows'];w=data('uniform')['rows']
    for old,k in [(455,447),(209000,201800)]:
        for q in [3,11,23,59,229]:
            v=pool(*f[f'k{old}_q{q}'],k,[q],q)
            trim(f's{k}_{q}',v,k)
        for p in [29,31,37,41,43,47,53,59,61,67]:
            n=2*(k-1)*p//(p-1)+1
            v=pool(*w[f'k{old}_p{p}'],n,[p] if p<67 else [])
            trim(f'u{k}_{p}',v,n)
    # 127 smooth odd conductors, smaller dimension. At the larger
    # dimension taking a subset of the original witness already suffices.
    worst=0
    for mask in range(1,256):
        s=1
        for j,p in enumerate(P[:8]):
            if mask>>j&1:s*=p
        if s%4!=1:continue
        v=[i for i in range(-1875,1875) if all(i%p for p in P[:21])]
        check(P[20]==79)
        def plus(i):
            sign=1
            for p in P[:8]:
                if s%p==0 and pow(2*i,(p-1)//2,p)!=1:sign=-sign
            return sign==1
        v=list(filter(plus,v))
        for p in P[21:]:
            if p>447:break
            c=[0]*p
            for i in v:c[(i+1875)%p]+=1
            j=c.index(min(c))
            v=[i for i in v if (i+1875)%p!=j]
        worst=max(worst,trim(f'odd{s}',[2*i for i in v],447))
    check(sum(key.startswith('odd') for key in rows)==127)
    e=data('exempt')['rows']
    for p,q in list(combinations(P[:9],2))+[(29,31)]:
        n=13956*p*q//((p-1)*(q-1))+1
        v=pool(0,84000,e[f'{p}_{q}'],n,[x for x in (p,q) if x<29])
        trim(f'd4_{p}_{q}',v,n)
    rec=data('rime_d4_euler_chebotarev')['records']
    for name,m,S in [('d4_x2_64y2_and_32y2_m1',8,[1]),('d4_x2_14y2_m1',56,[1,9,15,23,25,39])]:
        v=rec[name]['tuple']
        check(sorted(set(v))==v and all(x%m in S for x in v))
        for p in P:
            if p>3490:break
            check(len({x%p for x in v})<p)
        trim(name,v,3490)
    for tag in ['u447','odd','u201800','d4_']:
        print(tag,max((x[-1],k,x) for k,x in rows.items() if k.startswith(tag)))
    for k,x in rows.items():
        if k.startswith(('s','d4_x')):print(k,x)
    return rows

if __name__=='__main__':
    root=Path(__file__).parent
    d=json.loads((root/'r23_retrim.json').read_text())
    rows=run(root)
    check(d['rows']==rows and d['rationals']=={k:dict(num=v[3],den=1)for k,v in rows.items()})
