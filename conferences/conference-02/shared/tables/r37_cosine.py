"""Run next to r37_mark_radius.py, r37_repairings.json and r37_cosine.json."""
from r37_mark_radius import Q,Path,json,setup
V,w,M=setup(20)
P=Q(7363,45045)
y=list(map(Q,json.loads(Path(__file__).with_suffix('.json').read_text())))
assert len(y)==len(M) and y[0]>0
low=sum(y)
for v in V:
 s=sum(row.get(v,0)*a for row,a in zip(M,y))
 if not w[v]:
  assert s<=0
  continue
 mu=Q(10,v[0])
 W=w[v]/mu**2
 m=4 if v in [(i,20-i) for i in range(6,10)] else 2
 e=m//2
 j=max(0,int((1+e+s*m/(W*mu))/2))
 def value(k):
  return W*k*(k-e)/m**2-s*k/(m*mu)
 assert value(j)<=value(j+1) and (not j or value(j)<=value(j-1))
 low+=value(j)
B=(Q(31,20)-low)*16/P
assert 7071**2*2<10000**2<7072**2*2
C=1-B*Q(2929,10000)
print('B upper, C lower, epsilon and T costs on C',float(B),float(C),float(Q(2929,10000)*sum(map(abs,y))*16/P),float(Q(2929,10000)*y[0]*16/(20*P)))
a=(0,5858,10000,10000)
c=(10000,7072,0,-7071,-10000,-7071,0,7072)
b=tuple(max(c[(2*i-j)%8]-a[i%4]-a[(j-i)%4] for i in range(8)) for j in range(8))
print(a,b)
for tag,rows in json.loads(Path(__file__).with_name('r37_repairings.json').read_text()).items():
 avg=0
 for i,weight in zip(range(6,10),(1287,1617,2002,2457)):
  l,r,x=rows[str(i)]['hist']
  assert sum(l)==sum(r)==sum(x)
  def dot(d,h):return sum(d[k%len(d)]*t for k,t in enumerate(h))
  avg+=(dot(a,l)+dot(a,r)+dot(b,x))*Q(weight,7363*10000*sum(x))
 print(tag,float(avg))
