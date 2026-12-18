"""Frozen-bit lower witness for the one-sided split problem.
All quadrature uses directed integers. --red removes the total above Y.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def up(n,d):return -(-n//d)
def read(name):
 p=Path(__file__).with_name(name)
 return json.loads((p if p.exists() else Path('../../shared/tables')/name).read_text())
split=read('r26_split.json')
S=10**14
H=12000
# Buchstab lower enclosure, cells i/H to (i+1)/H.
w=[0]*H
v=H*S
for i in range(H,10*H):
 w.append(v//(i+1))
 v+=w[i-H]
assert min(w[9*H:])>=5614*S//10000
# D(s)=rho(s-1)/s, using split's monotone rectangles.
lo=[S]*(H+1);hi=[S]*(H+1)
l=(H-1)*S;u=H*S
for i in range(H+1,9*H+1):
 lo.append(l//(i-1));hi.append(up(u,i))
 l+=lo[i]-lo[i-H+1];u+=hi[i]-hi[i-H]
# Upper bound .68 on z averaged against D(r/30-z), for each r.
def zgate():
 g=0
 for j in range(H):
  f=100*(j+1)-68*H
  s=125*H//30-j-1 if f>0 else 126*H//30-j
  d=up(H*hi[s-H],s) if f>0 else H*lo[s-H]//s
  g+=f*d
 return g
z=zgate()
print('z',z)
assert z<0
def trial(Y):
 m=int(Y*H)
 assert Y*H==m
 # Signed small part density chi, sign (-1)^length. Cumulative integer
 # lower/upper integrals used on the subinterval common to an x-cell.
 # Endpoint fragments can have any length from zero to one cell.
 low=[0]*H;high=[0]*H
 il=iu=0
 cut=30*H
 for i in range(H,cut):
  if i<m:
   a=-up(H*hi[i-H],i)
   b=-(H*lo[i+1-H]//(i+1))
  else:
   # common cells i-m+1 through i-H-1
   if i==m:
    il=sum(low[1:i-H]);iu=sum(high[1:i-H])
   else:
    il+=low[i-H-1]-low[i-m]
    iu+=high[i-H-1]-high[i-m]
   left=il+min(0,low[i-m])+min(0,low[i-H])
   right=iu+max(0,high[i-m])+max(0,high[i-H])
   a=(-right)//(i if right>=0 else i+1)
   b=up(-left,i+1 if left>=0 else i)
  assert a<=b
  low.append(a);high.append(b)
 # For X in [49,59], bound omega((X-x)/Y) below using all arguments
 # >= (49-cell_upper)/Y and the [9,10] propagation.
 floors=[min(w[i*H:]) for i in range(1,10)]
 def prices(end):
  M=S*H*floors[min(9,49*H//m)-1]
  J=0
  for i in range(H,end):
   j=min(9,(49*H-i-1)//m)
   assert j>=2
   t=max(0,low[i],-high[i])*floors[j-1]
   M+=t
   J+=i*t
  V=M//(m*S);T=J//(H*m*S)
  assert (Y-1)*V>=T
  return V,T,(V-Q(100,1182)*((Y-1)*V-T))/S
 return prices(cut),prices(m)
L=Q(split['full_lower'],split['den'])
err=Q(1,10**12)
target=Q(16738492,10**10)
def score(c,f):
 return L*(f+(1-f)*c*10**6/561458)-err
assert L==Q(316513672,10**11)
frozen=read('r26_freeze.json')
rows=[]
for Y,g in zip([Q(25,3),Q(8),Q(7),Q(6),Q(5),Q(9,2)],[447,438,401,342,236,144]):
 (V,T,c),(_,_,cr)=trial(Y)
 f=Q(g,1000)
 other=next(t for t in frozen['rows'] if t['Y']==rat(Y))
 assert other['upper']<target*10**11
 floor=score(c,f)*10**11//1
 red=score(cr,f)*10**11//1
 assert floor>target*10**11
 rows.append(dict(Y=rat(Y),negative=other['gap'],positive=rat(f),V=V,T=T,c=rat(c),
                  lower=floor,zero_lower=score(c,Q(0))*10**11//1,red_lower=red))
print([(r['Y'],r['lower'],r['red_lower']) for r in rows])
assert rows[0]['red_lower']<target*10**11
doc=dict(model='One-sided local split constraint. Independent strip incidences only. Frozen-list bias plus parity.',mesh=H,scale=S,price_scale=10**11,target=rat(target),error=rat(err),zgate=z,zmean_upper=rat(Q(68,100)),ordinary_lower=rat(L),rows=rows)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==doc
if '--red' in sys.argv:assert rows[0]['red_lower']>target*10**11,'omitting small totals above Y loses the witness'
