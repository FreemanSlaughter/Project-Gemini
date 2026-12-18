"""Universal giant projection and balanced energy. --red overstates energy threshold."""
import sys,json
from pathlib import Path
if not __debug__:raise RuntimeError
from r24_middle import Q,prod,ceil,det,bisect,shapes,tri,combinations,factorial
def cases(k):
 for index,(V,F,_) in enumerate(shapes(k,15)):
    A=list(map(sum,zip(*V)))
    K=[0]*k
    g=0
    for j in range(k+1):
        for J in combinations(range(k),j):
            if 15*sum(A[i] for i in J)<7*sum(A):
                g+=(-1)**j
                for i in J:K[i]+=(-1)**j
    def B(v):
        return 2*Q(sum(x*y for x,y in zip(v,K)),sum(v))-g
    if min(map(B,V))>=0:continue

    total=Q(0)
    for T in tri(V,F,k):
        for C in bisect(T, {6:6,8:1,10:0}[k]):
            H=[Q(sum(v)**k,prod(v)) for v in C]
            L=[max(Q(0),-B(v)) for v in C]
            vol=Q(det(C),prod(sum(v) for v in C)*factorial(k-1))
            a=sum(L)
            total+=vol*(sum(H)*(a*a+sum(x*x for x in L))+2*sum(h*x*(a+x) for h,x in zip(H,L)))/(k*(k+1)*(k+2))
    yield index,ceil(10**12*total)
def rat(q):return dict(num=q.numerator,den=q.denominator)
rows={k:list(cases(k)) for k in (6,8,10)}
assert [len(x) for x in rows.values()]==[10,5,3]
N2=Q(sum(x for row in rows.values() for i,x in row),10**12)
xi=Q(8119258550,10**12)
margin=Q(737206463,10**12)
gap=margin-xi/25
prev=json.loads(Path(__file__).with_name("r26_giant.json").read_text())
assert prev["Xi"]==rat(xi) and prev["margin"]==rat(margin)
assert N2==Q(97754390,10**12) and gap>0
small,large=Q(1740,10**6),Q(1741,10**6)
budget=large if "--red" in sys.argv else small
assert N2*budget<gap**2<N2*large,"balanced energy threshold fails"
print(json.dumps(dict(scope="Prime-free odd permutation grids, exact half census up to o(n) loss, C126 >= -.86-o(1). Positive balanced defect only.",
    fields=["ordered_cell","W_squared_upper_trillionths"],rows=rows,
    Xi=rat(xi),margin=rat(margin),delta=rat(Q(1,25)),gap=rat(gap),
    N2=rat(N2),energy=rat(budget),slack=rat(gap**2-N2*budget),
    red=rat(large),red_slack=rat(gap**2-N2*large)),indent=2))
