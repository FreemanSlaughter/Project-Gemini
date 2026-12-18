"""Absorb one active prefix into each residual term. See r28_absorb.md."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
def load(stem):
    p=Path(__file__).resolve().with_name(stem+'.json')
    return json.loads((p if p.exists() else p.parents[2]/'shared/tables'/p.name).read_text())
def read(v):return Q(v['num'],v['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ceil(x):return -(-x//1)
p,cub,ratio,rr,prev=map(load,['r27_pathcharge','r27_cubic','r27_ratio','r26_reroute','r28_fraction'])
R=list(map(read,cub['R']))
alpha,beta=[list(map(read,p[k])) for k in ['alpha','beta']]
M,N=[list(map(read,cub[k])) for k in ['m1','m2']]
U=read(cub['U'])
k1=Q(2,121)
k2=Q(409,100)*k1
reduction=5*k2+2*k1
assert 0<reduction*R[1]<alpha[0]
L=(2*Q(655,100)*k2+2*Q(255,100)*k1)
assert 0<L<read(prev['L'])<read(prev['H'])
sc=read(prev['green']['sc'])-reduction*R[1]
tc=read(prev['tc'])-(read(prev['L'])-L)*(R[1]-R[2])
price=read(prev['green']['price'])
budget=read(prev['budget'])
mean=read(p['base'])-Q(24,1000)*R[0]-reduction*R[1]+sum(
    a*m+d*n for a,m,d,n in zip(alpha,M,beta,N[1:]+[Q(0)],strict=True))
S=10**11
A,B,T,eps=[read(rr[k]) for k in ('long','no_anchor','tail_upper','error')]
f,g=Q(464,1000),Q(25,1000)
total=U*(f+g*(A+B+(A-B)*T))+eps+price
print('centers / million',ceil(sc*10**6),ceil(tc*10**6))
print('price, path, direct / 1e11',ceil(price*S),ceil(total*S),ceil(mean*U*S))
assert price<budget and sc<f<Q(47,100) and tc<2*g<2*Q(29,1000)
assert Q(463,1000)<sc and Q(48,1000)<tc
assert mean<Q(380448,10**6) and mean*U*S<120423150
assert sc<(Q(463,1000) if '--red' in sys.argv else f),'split center'
assert tc<2*(Q(24,1000) if '--red-move' in sys.argv else g),'transfer center'
out=dict(scope='Nonnegative signed nested cubic strip. Same three separate charges as r28_fraction.',
         **{k:rat(y) for k,y in dict(f=f,g=g,reduction=reduction,L=L,sc=sc,tc=tc,price=price,
          budget=budget,total=total,mean=mean,direct=mean*U,red=Q(463,1000),red_move=Q(24,1000)).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(dest.read_text())==out
