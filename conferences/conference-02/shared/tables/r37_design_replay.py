"""Sharp common caps with fixed means on the four prime-cofactor rows."""
from r37_mark_radius import setup,parts,Q,Path,json
V,w,M=setup(20)
sel=[(i,20-i) for i in range(6,10)]
def mu(v):return Q(10,v[0])
W={v:w[v]/mu(v)**2 for v in V}
P=sum(W[v] for v in sel)
def price(v,h):
 b=2*mu(v)*h
 j=int(b)
 return W[v]*j*(2*b-j-1)/4
add=sum(w[v]-price(v,1) for v in sel)
def replay(row):
 k,eps=row["k"],Q(row["eps"])
 y=list(map(Q,row["y"]))
 assert len(y)==sum(1 for i in range(k+1) for p in parts(i))
 h=dict(zip(V,map(Q,row['h']),strict=True))
 assert all(0<=t<=2 for t in h.values()) and all(h[v]==1 for v in sel)
 assert max(abs(sum(a*h[v] for v,a in m.items())-1) for m in M[:len(y)])<=eps
 p=sum(price(v,h[v]) for v in V)
 d=sum(y)-eps*sum(map(abs,y))
 for v in V:
  r=sum(m.get(v,0)*j for j,m in zip(y,M))
  b=2*mu(v)
  val,t=min((price(v,t)-t*r,t) for t in ([Q(1)] if v in sel else [Q(2)]+[j/b for j in range(int(2*b)+1)]))
  d+=val

 assert p==d and k==10
 other=p-sum(price(v,1) for v in sel)
 B=Q(249,50)
 K=other+P*B/16
 imbalance=Q(0)
 for v in sel:
  x=4*mu(v)
  j=int(x)
  assert 4<=x<=7
  K+=W[v]*(j*(2*x-j-1)-x)/16
  imbalance+=W[v]*(mu(v)-B/4)
 # Transfer half the imbalance from E to F outside the selected rows.
 assert 0<=imbalance<=2*other
 print(k,eps,'means',float(p),'raw',float(K),'halves',float(p+add),'mix',float(imbalance/(2*other)))
 for x in [p,K,p+add]:print(x)
if __name__=="__main__":
 assert add==Q(21559,216216) and 4*sum(W[v]*mu(v) for v in sel)/P==Q(38750,7363)
 for word in [(1,1,1,1),(2,1,1,1),(2,2,1,1),(2,1,2,1),(2,2,2,1)]:
  stats=[]
  for i in range(4):
   a,b,c,d=word[i:]+word[:i]
   stats.append(((a+b-c-d)**2,4*(a-d)*(b-c)))
  print(word,tuple(Q(sum(k),4) for k in zip(*stats)))
 for row in json.loads(Path(__file__).with_name("r37_design.json").read_text()):
  replay(row)
