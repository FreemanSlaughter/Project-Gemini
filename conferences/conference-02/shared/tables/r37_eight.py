"""Companion of r37_seven.py. Use Python 3.10+ with assertions enabled."""
from r37_seven import Q,word,waves,product,check,lcm,combinations
def interval(j,r,n=8):
 return ''.join(str(int((i*j)%r<j)) for i in range(r))
def costs(bits):
 d=word(bits,8)
 return tuple(d[i-1] for i in [1,3,4,7,8])
W=(3,4,7,8)
def mix(words):
 return tuple(sum(Q(k)*t for k,t in zip(words.values(),v))/sum(words.values()) for v in zip(*map(costs,words)))
def test():
 for p in waves(8):
  f=p[0]
  a,b,c,d=(min(f,p[r-1]) for r in W)
  assert 41*f<=10+23*a+12*b+8*c+6*d
 v=mix({'1010100100':10,interval(2,7):7})
 assert v==tuple(Q(j,17) for j in (12,6,8,4,8))
 K=tuple(1+(x/r-v[0])/(r-1) for r,x in zip(W,v[1:]))
 assert K==(Q(12,17),Q(41,51),Q(317,357),Q(108,119))
 h=Q(4,9639)
 L=(41,-23,-12,-8,-6)
 assert sum(a*(x+r*r*h) for a,r,x in zip(L,(1,*W),v))==10
 assert mix({interval(2,7):191,interval(1,3):32,interval(3,8):104,interval(3,7):114,interval(1,2):18})==tuple(x+r*r*h for x,r in zip(v,(1,*W)))
def corners(widths,extra):
 n=len(widths)+1
 rows=[tuple(int(i==j) for i in range(n))+(0,) for j in range(n)]
 N=max(widths)
 points={tuple([v[0]]+[min(v[0],v[j-1]) for j in widths]) for v in waves(N)}
 points.update(tuple(word(w,N)[j-1] for j in (1,*widths)) for w in extra)
 for p in points:
  row=p[1:]+(1,p[0])
  scale=lcm(*(Q(v).denominator for v in row))
  rows.append(tuple(int(v*scale) for v in row))
 corners=set()
 for active in combinations(rows,n):
  mat=list(active)
  for j in range(n):
   k=next((k for k in range(j,n) if mat[k][j]),None)
   if k is None:break
   mat[j],mat[k]=mat[k],mat[j]
   r=mat[j]
   for k in range(j+1,n):
    if mat[k][j]:
     a=mat[k]
     mat[k]=tuple(x*r[j]-a[j]*y for x,y in zip(a,r))
  else:
   val=[]
   for j in reversed(range(n)):
    x=Q(mat[j][-1]-product(mat[j][j+1:-1],val),mat[j][j])
    if x<0:break
    val.insert(0,x)
   else:
    if all(product(row,val)>=row[-1] for row in rows):
     corners.add(tuple(val))
 return corners

def verify(widths,extra=()):
 prices=corners(widths,extra)
 for price in prices:
  a=dict(zip(widths,price))
  p=tuple(a.get(r,Q(0)) for r in range(2,max(widths)+1))+(price[-1],)
  assert check(max(widths),p),(widths,p)
 return len(prices)
def ten():
 words=[interval(3,10), '1010100100']
 def triple(w):
  p=word(w,10)
  return tuple(p[j-1] for j in (1,3,4,10))
 v=tuple((a+b)/2 for a,b in zip(*map(triple,words)))
 assert v==(Q(7,10),Q(3,10),Q(1,2),Q(0))
 for p in waves(10):
  f=p[0]
  a,b,c=[min(f,p[r-1]) for r in (3,4,10)]
  assert 5*f<=2+3*a+b+c
 v1=tuple(x+Q(r*r,1380) for x,r in zip(v,(1,3,4,10)))
 assert v1==tuple(sum(a*b for a,b in zip([47,10,27,8],col))/92 for col in zip(*(triple(interval(j,k)) for j,k in [(3,10),(1,3),(2,5),(1,2)])))
 assert sum(a*b for a,b in zip(v1,[5,-3,-1,-1]))==2
if __name__=='__main__':
 test()
 ten()
 print("Triples",sum(verify(w) for w in combinations(range(2,10),3)))
 print("Through eight",verify(tuple(range(2,9)),['1010100100']))
def forced():
 q='1010100100'
 eq=[]
 for i in range(1024):
  b=format(i,'010b')
  f,_,a,c=word(b,4)
  assert f-a<=Q(2,5) and 3*f-2*a-c<=1
  if f-a==Q(2,5) and 3*f-2*a-c==1:
   eq.append(f)
   assert f in (Q(3,5),Q(4,5))
   if f==Q(4,5):
    assert b in [y[j:]+y[:j] for y in [q,q[::-1],q.translate(str.maketrans('01','10')),q[::-1].translate(str.maketrans('01','10'))] for j in range(10)]
 assert len(eq)==70 and eq.count(Q(4,5))==20
if __name__=='__main__':
 forced()
