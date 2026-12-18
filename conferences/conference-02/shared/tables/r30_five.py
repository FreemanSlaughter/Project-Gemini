"""Five projected modes admit zero prime mass below four. See r30_five.md."""
import json,sys,runpy
from fractions import Fraction as F
from math import factorial as fac,prod
from pathlib import Path
from itertools import product,permutations,combinations
assert __debug__
path=Path(__file__).resolve()
m=runpy.run_path(str(path.with_name('r30_converse.py')))
add,sub,mul,div,out,get,encode,signed,rat,p,q=[m[key] for key in
    ('add','sub','mul','div','out','get','encode','signed','rat','p','q')]
old=m['m']['old']
def I(c,k,i):
    b=F(i,32)
    # Inflate the tail from max frequency 7 to 9 by adding the full 9 error.
    u=q*9*b/2
    assert u/50<F(1,2)
    rem=2*sum(map(abs,c))*u**49/(fac(49)*(1-b))
    return add(m['giant'](c,k,b),(-rem,rem))
def det(a):
    z=(F(),F())
    for perm in permutations(range(4)):
        s=(-1)**sum(i>j for i,j in combinations(perm,2))
        t=(F(s),F(s))
        for r,i in zip(a,perm):t=mul(t,r[i])
        z=add(z,t)
    return z
T=10**22
# Positive quadrature on [0,1], checked below on all Chebyshev moments through 39.
rule=[(34357004074525376069, 88070035695760591561), (180140363610431043662, 203007149001934706655), (438827858743370470661, 313360241670545317848), (804415140888905883027, 416383707883523743624), (1268340467699246036928, 509650599086202175184), (1819731596367424872736, 590972659807592086562), (2445664990245864509978, 658443192245883134492), (3131469556422902196637, 710480546591910256646), (3861070744291774609598, 745864932363018733939), (4617367394332513331227, 763766935653629253490), (5382632605667486668773, 763766935653629253490), (6138929255708225390402, 745864932363018733939), (6868530443577097803363, 710480546591910256646), (7554335009754135490022, 658443192245883134492), (8180268403632575127264, 590972659807592086562), (8731659532300753963072, 509650599086202175184), (9195584859111094116973, 416383707883523743624), (9561172141256629529339, 313360241670545317848), (9819859636389568956338, 203007149001934706655), (9965642995925474623931, 88070035695760591559)]
def check():
    assert len(rule)==20 and sum(w for x,w in rule)==T
    moments=[F(0)]*40
    for x,w in rule:
        assert 0<x<T and w>0
        t=F(2*x-T,T)
        a,b=F(1),t
        for i in range(40):
            moments[i]+=a*F(w,T)
            a,b=b,2*t*b-a
    for i,v in enumerate(moments):
        assert abs(v-(0 if i%2 else F(1,1-i*i)))<F(1,10**17)
    rho=F(5,2)
    assert 1-3*(rho+1/rho-2)/4>F(1,4)
    assert 9*q/4*(rho-1/rho)/4<4
    bound=F(32*64*8**5*4*4**6,576)
    err=4*bound*(2*F(1,10**17)*rho/(rho-1)+4*rho**(-40)*rho/(rho-1))
    assert err<F(1,100000)
    assert 2*F(4,5)**22/fac(22)<F(1,10**21)
    assert q-p<=F(1,10**39)
    assert F(16*2*10**7*4*8**5,576*T)+1/F(T)<F(1,10**10)
    # In units of 1/T.  The rounded square differs by at most 5.
    assert q/4<F(4,5)
    e=1
    for _ in range(10):e+=1+1+5*3
    e+=10
    assert e<200
    h=4*(3*200+1)
    last,cur=200,200
    for _ in range(4):last,cur=cur,1+3*cur+h+last
    assert cur<10**7 and h<T
    assert err+F(1,10**10)<F(1,100000)
    return err
# V is ordered by decreasing number of nonzero coordinates.
regions=[(3,(2,0,3,4,1),(2,0,0,5),(8,4,8,8)),
         (3,(2,0,3,4,1),(6,4,0,6),(8,8,8,8)),
         (4,(2,1,3,4,0),(0,0,0,4),(8,8,8,8))]
def quad(region):
    r,order,lo,hi=region
    V=[old['cells'][r][i] for i in order]
    L,terms,_=old['form'](V)
    assert sum(map(abs,terms.values()))<=16
    assert all(0<=t<=L for z in terms for t in z)
    cols=list(zip(*[[a*L//sum(v) for a in v] for v in V]))
    for col in cols:
        assert sorted(col,key=bool,reverse=True)==list(col)
        assert all(x==0 or L<=8*x<=4*L for x in col)
    assert [sum(x>0 for x in col) for col in cols]==[5,5,4,3,1 if r==3 else 2]
    # Use only integer arithmetic at each node, scaling cosines by T.
    B=8*T
    den=L*B**4
    pi=int(p*T)
    norm=prod(h-l for h,l in zip(hi,lo))*old['weights'][r]
    axes=[[(l*T+(h-l)*x,w) for x,w in rule] for l,h in zip(lo,hi)]
    total=[0]*5
    co=[(-1)**i*(T//fac(2*i)) for i in range(11)]
    # Multiplying by the common nodal denominator cancels all factors of B.
    for (a,wa),(b,wb),(c,wc),(d,wd) in product(*axes):
        y0,y1,y2,y3,y4=a*b*c*d,(B-a)*b*c*d,(B-b)*c*d*B,(B-c)*d*B**2,(B-d)*B**3
        s0=s1=s2=s3=s4=0
        for (v0,v1,v2,v3,v4),mult in terms.items():
            z=pi*(v0*y0+v1*y1+v2*y2+v3*y3+v4*y4)//(4*den)
            u=z*z//T
            w=co[-1]
            for i in range(9,-1,-1):w=co[i]+w*u//T
            h=4*(w*w//T)-2*T
            w3=h*w//T-w
            w5=h*w3//T-w
            w7=h*w5//T-w3
            w9=h*w7//T-w5
            s0+=mult*w;s1+=mult*w3;s2+=mult*w5;s3+=mult*w7;s4+=mult*w9
        D=prod(v0*y0+v1*y1+v2*y2+v3*y3+v4*y4 for v0,v1,v2,v3,v4 in cols)
        J=wa*wb*wc*wd*b*c**2*d**3*den**5//B**6
        for i,v in enumerate((s0,s1,s2,s3,s4)):total[i]+=v*J//D
    return [F(v*norm,8**4*96*120*T**5) for v in total]
def moment(j,cells):
    c=[-1,0,0,0,0]
    c[j]=1
    if j in [1,4]:c=[-x for x in c]
    v=signed(c)
    E,S3=[get(v[key]) for key in ('E','3')]
    A=add(add(sub(S3,I(c,3,15)),sub(I(c,5,16),I(c,5,13))),I(c,7,12))
    for row in cells:
        value=sum(a*b for a,b in zip(c,row))
        error=F(1,100000)
        A=add(A,(value-error,value+error))
    B=sub(I(c,3,7),I(c,3,6))
    C=sub(I(c,3,15),I(c,3,14))
    D=sub(I(c,5,13),I(c,5,12))
    return list(map(out,(A,B,C,D,E)))
def solve(cells):
    rows=[moment(j,cells) for j in range(1,5)]
    den=det([r[:4] for r in rows])
    numer=[det([[r[4] if i==j else r[i] for i in range(4)] for r in rows]) for j in range(4)]
    boxes=[out(div(z,den)) for z in numer]
    for row in [*rows,boxes]:
        print([(int(a*10**8),int(b*10**8)) for a,b in row])
    cap=F(39,10) if '--red' in sys.argv else F(4)
    assert all(0<a<=b<cap for a,b in boxes),'five-mode cap violation'
    result=dict(rows=[list(map(encode,r)) for r in rows],weights=list(map(encode,boxes)),cap=rat(cap),
                quadrature=[list(map(rat,r)) for r in cells],error=rat(check()),det=encode(den))
    f=path.with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(result,indent=1)+'\n')
    assert json.loads(f.read_text())==result
    print('PASS')
if __name__=='__main__':
    check()
    cells=[quad(region) for region in regions]
    solve(cells)
