"""Place beside r37_mark_radius.py, r37_quarter.json and r37_repairings.json."""
from r37_mark_radius import setup,Q,Path,json
V,w,M=setup(20)
prices=list(map(Q,json.loads(Path(__file__).with_suffix('.json').read_text())))
assert len(prices)==67 and 0<prices[0]<=20
eps=Q(1,2000)
P=Q(7363,45045)
K=Q(31,20)
def thin(j):return Q(3,4)**j
def bill(j):return j*(11-j)
def clipped(j):return max(0,bill(j))
def upper(phi):
    result=K-sum(prices)+eps*sum(map(abs,prices))
    for v in V:
        s=sum(y*r.get(v,0) for y,r in zip(prices,M))
        if not w[v]:
            assert s<=0
            continue
        mu=Q(10,v[0])
        W=w[v]/mu**2
        selected=len(v)==2 and 6<=v[0]<=9
        def cost(j):
            return W*j*(j-1)/4-s*j/(2*mu)-(W*phi(j)/P if selected else 0)
        # Ordinary unscored quadratic has no further decrease after k.
        k=max(0,1+int(s//(mu*W)))
        if selected:
            if phi==thin:
                # Beyond k, the extra negative exponential also increases.
                result-=min(cost(j) for j in range(k+1))
            else:
                a=W*(Q(1,4)-1/(40*P))
                assert a>0 and cost(2)-2*cost(1)+cost(0)==2*a
                j=max(0,1+int((cost(0)-cost(1))//(2*a)))
                assert cost(j)<=cost(j+1) and (not j or cost(j)<=cost(j-1))
                result-=cost(j)
        else:
            result-=cost(k)
    return result
top=upper(thin)
bottom=-40*upper(lambda j:-Q(bill(j),40))
print('thin upper, bill lower, prime slope, mark norm',float(top),float(bottom),float(prices[0]/20),float(sum(map(abs,prices))))
assert top<Q('.510756') and bottom>Q('19.86070')
weights=(1287,1617,2002,2457)
design=sum(Q(u,7363)*(10*Q(20,i)-Q(20,i)**2) for i,u in enumerate(weights,6))
print('design',float(design),'T',float((bottom-design)/40))
for tag,rows in json.loads(Path(__file__).with_name('r37_repairings.json').read_text()).items():
    def mean(f):
        a=0
        for i,u in enumerate(weights,6):
            l,r,x=rows[str(i)]['hist']
            assert len(l)==len(r) and sum(l)==sum(r)==sum(x)
            a+=Q(u,7363*2*sum(x))*sum((y+z)*f(j) for j,(y,z) in enumerate(zip(l,r)))
        return a
    print(tag,'thin, bill, clipped, T via clipped, T via thin',*[float(x) for x in (mean(thin),mean(bill),mean(clipped),(bottom-mean(clipped))/40,mean(thin)-top)])
