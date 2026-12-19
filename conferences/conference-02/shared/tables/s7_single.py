"""Single-window margins from the s7_double.py reference bounds. No arithmetic claim."""
from s7_double import S,up,delays,isqrt,F,tail as long_tail

from itertools import accumulate

def tail(n=1600):
    # R35 I2 029 with final omega replaced by 0.5615, error <=4(1+j)*.003.
    # Door 006 gives |omega-.5615|<=.003 above 3.
    rho=[S]*(n+1)
    for i in range(n,8*n):
        rho.append(max(0,rho[-1]-up(rho[i-n],i)))
    P=list(accumulate(rho))
    G=[(P[i]-P[max(0,i-n)])//n for i in range(8*n+1)]
    # G increases to 1 then decreases. Integrate omega(t)G(j-t)^2
    # by full t-cells below j's left endpoint. Lower on [l-1,l+1]/n:
    g=[min(G[max(0,i-1)],G[min(8*n,i+1)])**2//S for i in range(8*n+1)]
    L,_=delays(n,8)
    w=[0]*n+[L[i]*n//(i+1) for i in range(n,8*n)]
    # Exact polynomial product, 128-bit digits, each coefficient <=8*n*S^2.
    assert 8*n*S*S<2**128
    def pack(v): return int.from_bytes(b''.join(x.to_bytes(16,'little') for x in v),'little')
    product=(pack(w)*pack(g)).to_bytes(16*(len(w)+len(g)),'little')
    def lower(i):
        conv=int.from_bytes(product[16*i:16*i+16],'little')//(n*S)
        return 16*((conv+g[i])*5615//10000-up(4*(n+i+1)*30*S,10000*n))
    bound=min(lower(i) for i in range(2*n,5*n//2))
    print('u from 8 to 10 lower u^2 D in S units',bound)
    assert bound>=519*S//100

def cells(n):
    W,Z=delays(n,7)
    L=U=0
    for i in range(2*n,12*n):
        if i<8*n:
            lo=n*W[i-n]//(i+1-n)
            hi=up(n*Z[i+1-n],i-n)
            if i>=4*n:
                M,V=L+S//(i+1),U+up(S,i)
                a,A=4*n*S//(i+1),up(4*n*S,i)
                x=max(0,L-S+4*n*S//i)
                X=V-S+up(4*n*S,i+1)
                y=max(0,L-3*S//2+8*n*S//i-up(8*n*n*S,i*i))
                Y=V-3*S//2+up(8*n*S,i+1)-8*n*n*S//((i+1)**2)
                # For z>=2, omega(z)>=min(.56,.50+.12*(z-2)).
                # On [2,2.5] multiply by z and use concavity with endpoint checks.
                ell=min(560,500+(90*i-360*n)//n)
                h=max(568*S//1000,up(2*n*S,i-2*n))
                hi=up(A*A*hi+h*X*X,S*S)+up(ell*(Y*S-2*a*x),1000*S)
                lo=(a*a*lo)//(S*S)+(568*(y*S-2*A*X))//(1000*S)+x*x//(2*S)
                L,U=M,V
        else:
            hi=up(6784*n*n*S,1000*i*i)
            lo=(519 if i<10*n else 580)*n*n*S//(100*(i+1)**2)
        yield max(0,lo),hi

def margins(k,grid,n):
    # k in thousandths. Price decreases on each minimizing branch.
    def price(i):
        r=isqrt(k*i*i//(4000*n*n))
        if 4000*n*n*r*(r+1)<k*i*i: r+=1
        return S*(k*i*i+4000*n*n*r*(r+1))//(4000*r*i*n)
    pivot=price(12*n)
    over=3*(pivot+1-S)
    b=isqrt(k*S*S//1000)
    under=3*(b-S)
    for i,(lo,hi) in enumerate(grid,2*n):
        over+=up((price(i)+1-pivot)*hi,S*n)
        under+=max(0,price(i+1)-b-1)*lo//(S*n)
    # For u>=12 round sqrt(kappa)*u/2 to nearest r.
    # 0 <= c - sqrt(kappa) - 1/u <= 1/(2*(sqrt(kappa)-1/12)*u^2).
    # s7_double.tail prints lower bounds 6.1615 and 6.2173 on [12,32] and beyond.
    B=F(b+1,S)
    refund=F(616,100)*((F(pivot,S)-B)/12-F(1,2*12**2)-1/(6*(B-F(1,12))*12**3))
    over-=int(S*refund)
    under+=616*S//(100*2*12**2)
    print(k,S-over,S-under)
    return S-over,S-under

if __name__=='__main__':
    long_tail()
    tail()
    n=20000
    grid=list(cells(n))
    import sys
    normal=margins(1010,grid,n)
    left=margins(1197,grid,n)
    right=margins(1201,grid,n)
    if '--red' in sys.argv and right[1]<0:
        raise SystemExit('RED: positive margin at 1.201 contradicted by upper endpoint')
    assert normal[0]>270950000000 and left[0]>140000000 and right[1]<-220000000
