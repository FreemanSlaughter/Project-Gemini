"""Replay the 37 order-four pools for 3560 shifts in Paper 02. Python 3.10+."""
from pathlib import Path
from math import isqrt
from itertools import combinations
import json
def check(t):
    if not t:raise ValueError("bad exempt-pool certificate")
def verify(rows):
    flag=bytearray([1])*26694
    for i in range(2,isqrt(26693)+1):
        if flag[i]:flag[i*i::i]=bytes((26693-i*i)//i+1)
    primes=[p for p in range(3,26694) if flag[p]]
    pairs=list(combinations(primes[:9],2))+[(29,31)]
    check(len(rows)==len(pairs)==37)
    out={}
    for p,q in pairs:
        key=f'{p}_{q}'
        den=(p-1)*(q-1)
        n=14236*p*q//den+1
        check((n-1)*den<=14236*p*q<n*den and n<=26693)
        a=bytearray([1])*84001
        active=[v for v in primes if v<=n and not(v<29 and v in (p,q))]
        for v,x in zip(active,rows[key],strict=True):
            check(type(x) is int and 0<=x<v)
            a[x::v]=bytes(len(a[x::v]))
        t=[2*i for i,u in enumerate(a) if u]
        check(len(t)>=n)
        d,i=min((y-x,i) for i,(x,y) in enumerate(zip(t,t[n-1:])))
        check(t[i+n-1]-t[i]==d and d<=168000)
        for k,v in dict(n=n,span=d,left=t[i],right=t[i+n-1],green=n*den-14236*p*q,red=(n-1)*den-14236*p*q).items():
            out[k+'_'+key]=dict(num=v,den=1)
    maximum,p,q=max((out[f'span_{p}_{q}']['num'],p,q) for p,q in pairs)
    out['maximum']=dict(num=maximum,den=1)
    print('worst case',maximum,p,q,out[f'left_{p}_{q}'],out[f'right_{p}_{q}'])
    return out
if __name__=='__main__':
    doc=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(doc['rationals']==verify(doc['rows']))
