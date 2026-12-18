"""Linear mark on the free even-length cells. Requires r24_middle.py alongside or in PYTHONPATH."""
from r24_middle import Q, shapes,tri,det,rat,bisect,combinations,prod,factorial,ceil
import sys,json
def solve(k):
    total=Q(0)
    count=0
    for V,F,_ in shapes(k,15):
        A=list(map(sum,zip(*V)))
        K=[0]*k
        g=0
        for j in range(k+1):
            for S in combinations(range(k),j):
                low=15*sum(A[i] for i in S)<7*sum(A)
                for v in V:
                    u=15*sum(v[i] for i in S)
                    assert (u<=7*sum(v) if low else u>=8*sum(v))
                if low:
                    g+=(-1)**j
                    for i in S:K[i]+=(-1)**j
        assert g==0
        for T in tri(V,F,k):
            for P in bisect(T,12 if k==4 else 4 if k==6 else 0):
                vals=[2*Q(sum(x*y for x,y in zip(v,K)),sum(v)) for v in P]
                L=[max(h,-3*h) for h in vals]
                H=[Q(sum(v)**k,prod(v)) for v in P]
                vol=Q(det(P),prod(sum(v) for v in P)*factorial(k-1))
                total+=vol*(sum(L)*sum(H)+sum(l*h for l,h in zip(L,H)))/(k*(k+1))
                count+=1
    print(k,count,ceil(total*10**9),file=sys.stderr)
    return total
cost={k:solve(k) for k in range(4,15,2)}
tot=sum(cost.values())
print('total',ceil(tot*10**9),file=sys.stderr)
def overlaps(x):
    n=sum(x)
    assert len(x)%2 and len(x)>1 and 15*min(x)>=n
    hits=[]
    low=Q(0)
    for j in range(len(x)+1):
        for S in combinations(range(len(x)),j):
            y=sum(x[i] for i in S)
            if 15*y<7*n:
                low+=(-1)**j*Q(2*y-n,n)
            elif 2*y<n:
                hits.append((S,(-1)**j*Q(n-2*y,n)))
    assert len(hits)==2 and low==sum(v for _,v in hits)
    return dict(parts=x,lower_hits=[dict(indices=S,value=rat(v)) for S,v in hits],K=rat(low))
cancel=overlaps([14,16,18,22,30])
add=overlaps([15,18,19,20,28])
assert cancel['K']==rat(Q(0)) and add['K']==rat(Q(1,10))
out={str(k):ceil(v*10**9) for k,v in cost.items()}
bound=Q(sum(out.values()),10**9)
assert tot<=bound<Q(1,10)
if '--red' in sys.argv:
    assert sum(abs(hit['value']['num']) for hit in cancel['lower_hits'])==0, 'absolute hits destroy cancellation'
data=dict(tier='Exact geometry only',framework='CB24 012 linear weight, N=15, ordered free even cells. Integrate product of two barycentric majorants.',depths={'4':12,'6':4,'other':0},outward_billionths=out,rationals={**{'k'+str(k):rat(v) for k,v in cost.items()},'total':rat(tot),'outward':rat(bound),'credit':rat(1-bound)},examples=[cancel,add],red='--red discards the sign of each lower hit in the cancellation example')
print(json.dumps(data,indent=1))
