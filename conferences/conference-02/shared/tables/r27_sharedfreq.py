"""Rational certificate for one common tiny-frequency law on all six cells."""
from fractions import Fraction as Q
from math import comb,lcm
from pathlib import Path
from r24_middle import shapes
import json,sys
assert __debug__
root=Path(__file__).resolve().parent
base=root if (root/'r27_entropy.json').exists() else root/'../../shared/tables'
def read(r):return Q(r['num'],r['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def get(s):return json.loads((base/s).read_text())
def log(x):
    if x<1:
        a,b=log(1/x)
        return -b,-a
    t=(x-1)/(x+1)
    z=2*sum(t**(2*i+1)/(2*i+1)for i in range(18))
    return z,z+2*t**37/(37*(1-t*t))
a=Q(1,4);e=Q(5328,100000);p=Q(23995,100000)
q=Q(72771,10**6);u=Q(415512,10**6);b=e+Q(1,2)
assert e<q<p*(a+e)
slope=2*b/(1+2*u)-2*a/(1-u*u)
L=a*log((1-u)/(1+u))[1]+b*log(1+2*u)[1]+abs(slope)
G=e*log(2*q/e)[0]+(q-e)*log(q/(q-e))[0]+b*log(b/(b-e))[0]-(a+e)*log((a+e)/a)[1]+e*log((b-e)/a)[0]
print('rate millionths',L*10**6//1,G*10**6//1)
assert L<Q(11354,100000)<Q(11357,100000)<G
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:
    neg=json.loads((root/'r27_negative.json').read_text())
    for r in neg:
        r['terms']=[[i,j,rat(Q(v))] for i,j,v in r['terms']]
        r['primal']=[rat(Q(v)) for v in r['primal']]
    terms=json.loads((root/'r27_freqfit.json').read_text())
else:
    src=json.loads(path.read_text());neg=src['negative'];terms=src['coeff_1e8']
P={};M={};W={};price=get('r26_chorus_reference.json')['rationals']
def units(k):
    v=-10**12*read(price['six'+k])
    assert v.denominator==1
    return int(v)
rem=units('_signs_lo')
for i,(V,_,_) in enumerate(shapes(6,15)):
    A=list(map(sum,zip(*V)))
    def wt(x,j):return sum(v for u,v in enumerate(x) if j>>u&1)
    masks=[j for j in range(64)if 15*wt(A,j)<7*sum(A)]
    def K(x):return sum((-1)**j.bit_count()*(2*wt(x,j)-sum(x)) for j in masks)
    if min(map(K,V))>=0:continue
    if i not in (8,9):
        assert max(map(K,V))<=0
        W[i]=units(str(i)+'_lo')
        rem-=units(str(i)+'_hi')
    for s,table,dct in [(1,get('r27_entropy.json')['duals'],P),(-1,neg,M)]:
        row=next(v for v in table if v['i']==i)
        f={j:s*(-2)**j.bit_count()for j in masks}
        v=dict(zip(masks,map(read,row['primal']),strict=True))
        assert v[0]==1
        for A0 in masks:
            for B in masks:
                if B&A0==B:assert sum((-1)**(B^j).bit_count()*v[j] for j in masks if j&B==B and j&A0==j)>=0
        val=sum(f[j]*v[j] for j in masks)
        for x,y,z in row['terms']:
            z=read(z)
            assert z>=0 and x in masks and y&x==y
            for j in masks:
                if j&y==y and j&x==j:f[j]+=z*(-1)**(y^j).bit_count()
        assert f[0]==val and all(f[j]==0 for j in masks if j)
        dct[i]=val
assert P[8]<=P[9] and M[8]<=M[9]
W[9]=rem
A={int(i):{int(k):v for k,v in row.items()} for i,row in terms.items()}
assert set(W)==set(A) and all(k in (1,4,23,25) and v>0 for row in A.values() for k,v in row.items())
fixed=sum(w*(sum(A[i].values())-10**8)for i,w in W.items())
assert all(sum(row.values())>=10**8 for row in A.values())
d=25;N=512;D=10000*N;J=lcm(*(comb(d,k) for k in [1,4,23,25]))
den=D**d*J*10**8
powers=(1,4,23,25)
weights=[[[(j,comb(t,j)*comb(d-t,k-j)*(J//comb(d,k)))for j in range(max(0,k+t-d),min(k,t)+1)]for k in powers]for t in range(d+1)]
peak=0;own={i:0 for i in A}
for n in range(N):
    l=5201*N+4799*n;r=l+4799
    v=[[l**(k-j)*r**j*D**(d-k)for j in range(k+1)]for k in powers]
    for wtrow in weights:
        h=[sum(z*vv[j]for j,z in w) for w,vv in zip(wtrow,v)]
        prices=[]
        for i,row in A.items():
            R=den+sum((-1)**k*row.get(k,0)*z for k,z in zip(powers,h))
            factor=3*(P[i] if R>=0 else -M[i])
            assert factor.denominator==1
            pricei=W[i]*int(factor)*R
            prices.append(pricei)
            own[i]=max(own[i],pricei)
        peak=max(peak,sum(prices))
assert [next(r[4] for r in get("cb25_centroid.json")["rows"] if r[0]==k) for k in (8,10)]==[1414,1]
assert [max(row[1] for row in get("r26_giant.json")["rows"][str(k)]) for k in (8,10)]==[351,2561]
assert read(get("r26_giant.json")["margin"])==Q(737206463,10**12)
assert sum(W[i]*max(P[i],M[i])*sum(Q(c,10**8)*k*(k-1)for k,c in A[i].items()) for i in A)<600*10**9
assert (fixed+10**8-1)//10**8==365219849 and peak<=371026000*3*den
tails=351*1414+2561
bound=(fixed+10**8-1)//10**8+(peak+3*den-1)//(3*den)+tails
old=fixed//10**8+sum(own.values())//(3*den)+tails
print('prices',fixed//10**8,peak//(3*den),tails,bound,old,W)
assert bound<737206463<old
if '--red' in sys.argv:assert old<737206463,'separate maxima'
if '--red-abs' in sys.argv:assert M[10]<=P[10],'sign asymmetry'
doc=dict(scope='Conditional on R27 tower frequency transfer and R26 cell prices. See r27_sharedfreq.md.',negative=neg,coeff_1e8=terms,rate=[rat(x) for x in [a,e,p,q,u,L,G]],price=rat(Q(bound,10**12)),separate=rat(Q(old,10**12)))
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(path.read_text())
print('PASS')
