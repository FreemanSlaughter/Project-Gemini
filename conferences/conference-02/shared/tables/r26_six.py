"""R26 uncapped half-level prefix comparison. --red depletes a dominant quadruple budget.
Requires r24_middle.py. The balanced-triple normalizer uses s5_lacuna_drift.json.
"""
import json,sys
if not __debug__:raise RuntimeError('enable assertions')
from r24_middle import Q,shapes,combinations,tri,bisect,det,prod,factorial
def cells(k):
 for V,F,_ in shapes(k,15):
    A=list(map(sum,zip(*V)))
    K=[0]*k
    g=0
    for j in range(k+1):
        for J in combinations(range(k),j):
            if 15*sum(A[i] for i in J)<7*sum(A):
                g+=(-1)**j
                for i in J:K[i]+=(-1)**j
    def val(v):
        return 2*Q(sum(x*y for x,y in zip(K,v)),sum(v))-g
    if min(map(val,V))<0:
        yield V,F,K,val
from fractions import Fraction as Q
def two(H):
 peak=Q(0)
 for i in range(H,3*H):
    for j in range(10*H//3,5*H):
        # x,y in one grid interval, T=sum of 4 residual small parts
        t=15*H-i-j
        if i+j>7*H or i+j+2<5*H:continue
        l=max(H,t-2-7*H);h=min(7*H-j,(6*H-2*i+j+2)//2);w=h-l
        if w<=0 or t<4*l or t-2>4*h:continue
        z=min(t-4*l,4*h-t+2,2*w)
        # section volume via 4-fold convolution of [0,w]
        v=min(z**3-4*max(0,z-w)**3,3*max(0,14*H-2*i-t+2)**3)
        # product minimum at a vertex, use smallest total
        pr=1
        for b in range(4):
            pr*=l+min(w,max(0,t-2-4*l-b*w))
        k=Q(t*v,144*pr)
        if k>peak:peak=k;loc=i,j
 return peak,loc
def three(H):
 peak=0
 for i in range(5*H//3,7*H//3+1):
    # average t of frozen triple in [i,i+1]/H
    T=15*H-3*(i+1)
    l=max(H,8*H-3*(i+1))
    h=7*H-2*i
    val=0
    for a in range(l,h):
        b=max(l,8*H-2*(i+1)-a-1)
        c=min(h,7*H-i-a)
        if c<=b:continue
        # trapezoid upper in last variable
        assert T>a+1+c
        den=4*a*b*c*(T-a-1-b)*(T-a-1-c)
        num=T*(c-b)*(b*(T-a-1-b)+c*(T-a-1-c))
        val+=(10**15*num+den-1)//den
    if val>peak:peak=val;loc=i
 return Q(peak,10**15),loc
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
def lower(V,F,val):
    S=10**15
    total=0
    for T in tri(V,F,6):
        for P in bisect(T,6):
            c=[sum(Q(x,sum(v)) for x,v in zip(col,P))/6 for col in zip(*P)]
            vol=Q(det(P),prod(sum(v) for v in P)*factorial(5))
            L=[sum(Q(x,sum(v))/a-1 for x,a in zip(v,c)) for v in P]
            if max(map(val,P))>0 and max(L)>1:continue
            avg=sum(-val(v)*(1-l/7) for v,l in zip(P,L))/6
            total+=max(0,int(S*vol*avg/prod(c)))
    return Q(total,S)
# Prefix inversion on labelled occurrences, including repetitions.
def check(k,low,expected):
    sets=[frozenset(j) for m in range(k+1) for j in combinations(range(k),m) if low(j)]
    e={b:sum((-1)**(len(c)-len(b)) for c in sets if b<=c) for b in sets}
    for b in sets:
        assert e[b]==expected[len(b),k-1 in b]
        assert sum(e[c] for c in sets if b<=c)==1
check(3,lambda j:len(j)<2,{(0,False):-2,(1,False):1,(1,True):1})
check(6,lambda j:len(j)<3 or (len(j)==3 and 5 not in j),
    {(0,False):0,(1,False):2,(1,True):-4,(2,False):-2,(2,True):1,(3,False):1})
from pathlib import Path
tr=json.loads(Path(__import__('r24_middle').__file__).with_name('s5_lacuna_drift.json').read_text())['triple_attenuation']
assert 0<Q(tr[0]['num'],tr[0]['den'])<=Q(tr[1]['num'],tr[1]['den'])<1
rows=[]
special=[]
for V,F,K,val in cells(6):
    q=lower(V,F,val)
    rows.append(rat(q))
    if K==[-2]*5+[4]:
        assert all(15*max(v[-1]+v[-2],sum(v[2:5]))<=7*sum(v) for v in V)
        for v in V:
            x=[Q(15*j,sum(v)) for j in v]
            assert x[0]>=1 and x[4]<=3 and Q(10,3)<=x[5]<=5
            assert sum(x[:3])>=5 and sum(x[2:5])<=7
            assert val(v)==-4+12*x[5]/15
        special.append(q)
assert len(rows)==10 and len(special)==1
p=Q(32,5) if '--red' not in sys.argv else Q(8)
ans=Q(9,5)*sum(Q(r['num'],r['den']) for r in rows)+p*special[0]
assert ans>Q(14,100)-Q(400863402,10**10)-Q(99059496291,10**12)>Q(8516598,10**10),ans
q2,r2=two(150)
q3,r3=three(300)
assert q2<Q(22,1000) and q3<Q(275,1000)
assert p*q2<Q(1,5) and p*2*Q(14,8)*Q(1,2)*q2<Q(9,5)
assert p*q3<Q(9,5),'dominant quadruple reserve exceeded'
print(json.dumps(dict(negative_lower=rat(ans),six_lower=rows,special=rat(special[0]),extra=rat(p),
 mixed_upper=rat(q2),mixed_bin_150=r2,triple_upper=rat(q3),triple_bin_300=r3),sort_keys=True,indent=2))
