"""One-sided mixed coefficient for sorted triples. --red asks for .429."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
assert __debug__
def load(stem):
    p=Path(__file__).resolve().with_name(stem+'.json')
    return json.loads((p if p.exists() else p.parents[2]/'shared/tables'/p.name).read_text())
def read(v):return Q(v['num'],v['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ceil(x):return -(-x//1)
def loglo(t):
    def term(x):
        z=(x-1)/(x+1)
        return 2*z*(1+z**2/3+z**4/5)
    n=0
    while t>=2:
        n+=1
        t/=2
    assert 1<=t<2
    return term(t)+n*term(Q(2))
old,ratio,cub=map(load,['r28_rectangle','r27_ratio','r27_cubic'])
scale=10**8
rows=[]
for k in range(4,55):
    i=(2*k+3)//5
    assert 1<i<k
    upper=Q(200-sum(u for t,u in zip(ratio['ks'],ratio['gain_hundredths'],strict=True) if t<=k),100)
    B=(Q(2*(k-1),i)+Q(2*(i-1),k))/(k-i)
    H=min(Q(k-1),Q(111,2)-k)
    assert H>1 and B<upper
    mass=loglo(Q(k,k-1))*loglo(H)/63
    rows.append(dict(k=k,i=i,H=rat(H),before=rat(upper),mixed=rat(B),mass_lower=rat(mass),
                     gain_floor=(upper-B)*mass*scale//1))
value=sum(v['gain_floor'] for v in rows)
assert value==4290510
save=Q(429,10000)
assert save<Q(value,scale)
sh=save*read(cub['R'][0])
U=read(cub['U'])
sc=read(old['green']['sc'])-sh
tc=read(old['tc'])
f,g=Q(430,1000),read(old['g'])
price=read(old['green']['price'])
mean=read(old['mean'])-sh
total=read(old['green']['path_total'])-U*(read(old['f'])-f)
assert price<read(old['budget']) and tc<2*g and Q(429,1000)<sc<f<Q(44,100)
assert Q(124,1000)+save<Q(6*(409**2-14700)+4*40900,1210000)
print('gain 1e-8',value,'ceil centers 1e-6',ceil(sc*10**6),ceil(tc*10**6))
print('price, total, direct 1e-11',*(ceil(t*10**11) for t in (price,total,mean*U)))
assert sc<(Q(429,1000) if '--red' in sys.argv else f),'split center'
obj=dict(scope='R28 008 signed nested cubic paths. Replace the first of two residual differences on disjoint ratio strips.',
         rows=rows,scale=scale,gain_floor=value,**{k:rat(t) for k,t in
         dict(save=save,shift=sh,sc=sc,tc=tc,f=f,g=g,price=price,mean=mean,direct=mean*U,total=total,red=Q(429,1000)).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(obj,indent=2)+'\n')
assert json.loads(dest.read_text())==obj
