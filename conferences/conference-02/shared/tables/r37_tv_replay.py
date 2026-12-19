"""Use next to r37_mark_radius.py, r37_tv_replay.json and r37_repairings.json."""
from r37_mark_radius import setup,Q,Path,json
V,w,M=setup(20)
sel=[(i,20-i) for i in range(6,10)]
mu={v:Q(10,v[0]) for v in V}
W={v:w[v]/mu[v]**2 for v in V}
P=sum(W[v] for v in sel)
def sample(tag):
 z=json.loads(Path(__file__).with_name('r37_repairings.json').read_text())[tag]
 r=[Q(0)]*24
 for v in sel:
  a,b,x=z[str(v[0])]['hist']
  assert len(a)==len(b)<=24 and sum(a)==sum(x)==sum(b)
  for i,(y,t) in enumerate(zip(a,b)):
   r[i]+=W[v]/P*Q(y+t,2*sum(x))
 assert sum(r)==1
 return r
def calc(d,phi):
 y=list(map(Q,d['y']))
 c=Q(d['c'])
 assert all(0<=x<=1 for x in phi) and c>0 and y[0]>0
 ans=sum(y)-sum(map(abs,y))/2000-c*Q(31,20)
 for v in V:
  r=sum(yi*row.get(v,0) for yi,row in zip(y,M))
  if not W[v]:
   assert r<=0
   continue
  def cost(j):
   return c*W[v]*j*(j-1)/4-r*j/(2*mu[v])
  j=max(0,int(1+r/(mu[v]*c*W[v])))
  if v in sel:
   ans+=min([cost(max(j,len(phi)))-W[v]*phi[-1]/P]+[cost(i)-W[v]*a/P for i,a in enumerate(phi)])
  else:ans+=cost(j)
 return -ans,y[0]/20
def empirical(s,phi):
 return sum(p*phi[min(j,len(phi)-1)] for j,p in enumerate(s))
if __name__=='__main__':
 data=json.loads(Path(__file__).with_suffix('.json').read_text())
 tags=['30_1','14_3']
 for d in data:
  phi=list(map(Q,d['phi']))
  if len(d['y'])>=97:
   simple=[Q(1),Q(1),Q(1,2),Q(1,4),Q(0)]
   up,c=calc(d,simple)
   print('4-2-1',len(d['y']),float(up),float(c))
   for tag in tags:
    r=empirical(sample(tag),simple)
    print(tag,float(r),float((r-up)/c))
  upper,c=calc(d,phi)
  print(len(d['y']),list(map(float,phi)),'model',float(upper),'T coefficient',float(c))
  for tag in tags:
   a=empirical(sample(tag),phi)
   print(tag,'sample',float(a),'gap',float(a-upper),'T floor',float((a-upper)/c))
