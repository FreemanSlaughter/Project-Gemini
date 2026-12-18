"""Two endpoints replace all triple boxes. --red requires a .125 kernel saving."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
assert __debug__
def load(stem):
    p=Path(__file__).resolve().with_name(stem+'.json')
    return json.loads((p if p.exists() else p.parents[2]/'shared/tables'/p.name).read_text())
def read(x):return Q(x['num'],x['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def term(t):
    z=(t-1)/(t+1)
    return 2*z*(1+z*z/3)
def loglo(t):
    j=0
    while t>=2:
        t/=2
        j+=1
    assert 1<=t<2
    return j, (j*term(Q(2))+term(t))*1000//1
ex=load('r27_excess')
chain=load('r27_pathcharge')
cub=load('r27_cubic')
rr=load('r26_reroute')
ks=[z['nodes'][-1] for z in ex['stencils'][::-1][:-1]]
uppers=[read(z['upper']) for z in ex['stencils'][::-1][:-1]]
gains=[x-y for x,y in zip([Q(2)]+uppers,uppers)]
assert min(gains)>0 and ks[-1]==40
cost=sum(Q(1,j*j) for j in range(1,11))+Q(1,10)
assert cost<Q(165,100)
def endpoint(W):
    ratios=[W]+[W/(k-1) for k in ks]
    powers,logs=map(list,zip(*(loglo(t) for t in ratios)))
    assert logs[0]>4000
    bounds=[Q(logs[0]*logs[j+1],10**6)-Q(165,100)+(k-1)/W for j,k in enumerate(ks)]
    saving=sum(z*g for z,g in zip(bounds,gains))/(W+1)
    return dict(W=rat(W),powers=powers,log_milli=logs,lower=rat(saving))
ends=list(map(endpoint,[Q(111,2),Q(62)]))
G=min(read(e['lower']) for e in ends)
print(ks,[int(g*100) for g in gains],ends)
assert G>(Q(125,1000) if '--red' in sys.argv else Q(124,1000)), 'ratio kernel gate'
f,g=Q(49,100),Q(31,1000)
R0=read(cub['R'][0])
split=read(chain['split_center'])-Q(24,1000)*R0
transfer=read(chain['transfer_center'])
assert split<f and transfer<2*g
U,D,H,L,eps=map(lambda k:read(rr[k]),('U','long','no_anchor','tail_upper','error'))
# Unroutable rows use direct split, so there is no second exceptional cost.
E1=H+(D-H)*L
price=read(chain['price'])
total=U*(f+g*D+g*E1)+eps+price
print('ceil centers in millionths, path upper in 1e-11',-(-split*10**6//1),-(-transfer*10**6//1),-(-total*10**11//1))
assert total<read(rr['target'])
obj=dict(scope='Ratio integral for nested cubic strip, using R27 014 stencils and R27 016 paths.',
         ks=ks,gain_hundredths=[int(x*100) for x in gains],ends=ends,
         **{k:rat(x) for k,x in dict(cost=cost,green=Q(124,1000),red=Q(125,1000),
         R0=R0,f=f,g=g,split=split,transfer=transfer,U=U,D=D,E1=E1,price=price,eps=eps,total=total).items()})
out=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:out.write_text(json.dumps(obj,indent=2)+'\n')
assert obj==json.loads(out.read_text())
