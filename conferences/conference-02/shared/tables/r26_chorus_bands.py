"""Joint change of band and mark. Requires r24_middle.py and r26_chorus_polygon.py."""
from r24_middle import *
from pathlib import Path
import sys,json
assert __debug__
# Midpoint expansion from r26_chorus_reference.py
from math import lcm
from functools import lru_cache
@lru_cache(None)
def layers(k,N):
 a=[(0,)*k]
 L=[]
 for m in range(N):
  cur=[]
  ix={}
  prev=[]
  for b in a:
   row=[]
   for i in range(k):
    c=b[:i]+(b[i]+1,)+b[i+1:]
    if c not in ix:ix[c]=len(cur);cur.append(c)
    row.append(ix[c])
   prev.append(row)
  L.append((prev,[(prod(map(factorial,b)),tuple(t+1 for t in b)) for b in a]))
  a=cur
 return L
def series(P,K,N):
 k=len(P)
 w=lcm(*map(sum,P));X=[[x*(w//sum(v)) for x in v] for v in P]
 Y=[max(z)+min(z) for z in zip(*X)]
 D=lcm(*Y)
 Z=[[(y-2*a)*(D//y) for a in v] for v,y in zip(zip(*X),Y)]
 R=Q(max(abs(v) for z in Z for v in z),D)
 B=[2*sum(x*y for x,y in zip(v,K)) for v in X]
 vol=Q(det(P),prod(map(sum,P))*factorial(k-1))
 scale=vol*(2*w)**k/prod(Y)/w
 cut=0
 old=[]
 for m,(prev,info) in enumerate(layers(k,N)):
  if not m:old=[[1] for _ in Z]
  else:
   new=[]
   for j,z in enumerate(Z):
    a=new[-1][:] if j else [0]*len(info)
    for row,val in zip(idx,old[j]):
     for i,v in zip(row,z):a[i]+=v*val
    new.append(a)
   old=new
  val=sum(t*f*sum(x*y for x,y in zip(b,B)) for t,(f,b) in zip(old[-1],info))
  cut=cut*(D*(k+m) if m else 1)+val
  idx=prev
 val=Q(cut*factorial(k-1),D**(N-1)*factorial(k+N-1))
 err=comb(N+k-1,k-1)*R**N/(1-R)**k*Q(sum(map(abs,B)),k)
 return scale*val,scale*err

def tiles(V,F,k,K):
    if k!=6:
        yield from tri(V,F,k)
    else:
        for sign in [1,-1]:
            part=clip(V,F,lambda v:sign*sum(x*y for x,y in zip(v,K)))
            if part:yield from tri(*part,k)
def charge(N,k,depth):
    lo=hi=count=0
    for V,F,_ in shapes(k,N):
        A=list(map(sum,zip(*V)))
        K=[0]*k
        g=0
        for j in range(k+1):
            for J in combinations(range(k),j):
                if 2*N*sum(A[i] for i in J)<(N-1)*sum(A):
                    g+=(-1)**j
                    for i in J:K[i]+=(-1)**j
        assert g==0
        for T in tiles(V,F,k,K):
            for P in bisect(T,depth):
                vals=[2*Q(sum(x*y for x,y in zip(v,K)),sum(v)) for v in P]
                if k==4 and N in (15,17,18):
                    assert min(vals)>=0
                    center,error=series(P,K,14)
                    lo+=center-error;hi+=center+error
                    count+=1
                    continue
                L=[max(h,-3*h) for h in vals]
                H=[Q(sum(v)**k,prod(v)) for v in P]
                vol=Q(det(P),prod(sum(v) for v in P)*factorial(k-1))
                hi+=vol*(sum(L)*sum(H)+sum(l*h for l,h in zip(L,H)))/(k*(k+1))
                if min(vals)>=0 or max(vals)<=0:
                    den=sum(L)
                    if den:
                        mean=[sum(Q(x,sum(v))*(den+l) for v,x,l in zip(P,col,L))/(den*(k+1)) for col in zip(*P)]
                        lo+=vol*den/(k*prod(mean))
                count+=1
    assert 0<=lo<=hi
    return Q(int(lo*10**10),10**10),Q(ceil(hi*10**10),10**10),count

# Import the certified grids from 034. Confine its argv to a normal replay.
args=sys.argv
sys.argv=args[:1]
from r26_chorus_polygon import H,S,lo,hi,level,delta,U,L
sys.argv=args
def price(N,t):
    M=9 if N==10 else 10
    a=t*(Q(1,2*N)+delta)
    c=t*(Q(1,N)-delta)-1
    assert t>N and 1<a<M and t*(level-Q(1,N))-M>=11
    assert a+c==Q(3*t,2*N)-1
    i=int(a*H);j=ceil(a*H)
    end=M*H
    def area(f,x):return Q(2*sum(f[x:end+1])-f[x]-f[end],2*H*S)
    err=t*Q(2,factorial(10))*Q(hi[i],S)
    low=2*L*((a+c)*Q(lo[j],S)-(M+c)*Q(hi[end],S)+area(lo,j)-Q(M-a,4*H**2))-err
    high=2*U*((a+c)*Q(hi[i],S)+area(hi,i))+err
    tail=(t*level-M)*2*t*Q(hi[end-H],S)/M
    return Q(int(low*10**10),10**10),Q(ceil((high+tail)*10**10),10**10)
def tail(N):
    # Free cells at k>=12 require a paired gap at least 1/N.
    return sum((Q(3*2**(k-1)*N*sum((N-k-i)**(k-1) for i in range(1,N-k,2)),
                 (N-k+1)*factorial(k)*factorial(k-1)) for k in range(12,N,2)),Q(0))
def run():
    rows={}
    lim=Q(14,100)
    for N,t in [(10,49),(11,52),(12,56),(13,60),(14,65),(15,69),(16,75),(17,83),(18,100),(19,None)]:
        assert Q(N-1,2*N)<Q(10,21)
        parts={}
        total=tail(N) if t else 0
        lower=0
        for k,d in ([(4,7 if N in (15,17,18) else 9),(6,6 if N in (17,18) else 4),(8,0),(10,0)] if t else [(4,7)]):
            if k>=N:continue
            p,q,n=charge(N,k,d)
            parts[str(k)]=dict(depth=d,low=rat(p),high=rat(q),simplices=n)
            total+=q;lower+=p
        if not t:
            print(N,float(lower))
            assert lower>lim
            rows[str(N)]=dict(four_only=rat(lower),parts=parts)
            break
        total=Q(ceil(total*10**10),10**10)
        p,q=price(N,t)
        while total+q>=lim:t+=1;p,q=price(N,t)
        while total+price(N,t-1)[1]<lim:t-=1;p,q=price(N,t)
        prev=price(N,t-1)
        assert lower+prev[0]>lim>total+q
        print(N,t,float(total),float(q),float(lim-total-q),float(lower+prev[0]-lim),flush=True)
        rows[str(N)]=dict(t=t,parts=parts,tail=rat(tail(N)),free_upper=rat(total),free_lower=rat(lower),
            sieve_upper=rat(q),margin=rat(lim-total-q),previous_sieve_lower=rat(prev[0]),previous_sieve_upper=rat(prev[1]))
    return rows
if __name__=='__main__':
    rows=run()
    doc=dict(framework='Cap-four free charge and independent directional price with limiting level 11/21. Lower signed estimate open.',rows=rows)
    dest=Path(__file__).with_suffix('.json')
    if '--generate' in sys.argv:dest.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(dest.read_text())
    if '--red-t' in sys.argv:
        def q(x):return Q(x['num'],x['den'])
        r=rows['18']
        assert r['t']==98 and q(r['free_lower'])+q(r['previous_sieve_lower'])<Q(14,100),'t=97 fails even lower price'
    if '--red' in sys.argv:
        bound=rows['19']['four_only']
        assert Q(bound['num'],bound['den'])<Q(14,100),'N=19 already exceeds .14 from length four' 
