"""Double length, quarter square. R35 I2 016, 029, 040 and door 006.
Reference calculation only. The shift-two pair hypothesis remains open.
Run with Python 3. All rounding outward, scales S and Q. No LP.
"""
from math import isqrt
from fractions import Fraction as F
from itertools import accumulate

S=10**12
def up(a,b): return -(-a//b)

def delays(n,k):
    # W(v)=v*omega(v) increases. W'(v)=omega(v-1) above 2.
    lo=[S]*(2*n+1)
    hi=lo.copy()
    for i in range(2*n,k*n):
        lo.append(lo[-1]+lo[i-n]//(i+1-n))
        hi.append(hi[-1]+up(hi[i+1-n],i-n))
    return lo,hi

def tail(n=1600):
    # R35 I2 029 with final omega replaced by 0.5615, error <=4(1+j)/10000.
    # Door 006 gives |omega-.5615|<=.0001 above 4.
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
        return 16*((conv+g[i])*5615//10000-up(4*(n+i+1)*S,10000*n))
    for a,b,c in [(5,6,58),(6,16,61)]:
        low=min(lower(i) for i in range(a*n//2,b*n//2))
        print('u from',2*a,'to',2*b,'lower u^2 D in S units',low)
        assert low*10>c*S
    # For j>=8 replace the final omega by its LIMIT (>=.5614),
    # then keep j-t in [0,4], where t>=4. Error <.0001:
    # oscillation on [l,l+1] <= .0002*5!/l! by delay averaging
    # for l>=5, with l=floor(2j-1)>=15 and j<(l+2)/2.
    low=16*(sum(g[:4*n])*5614**2//(n*10**8)-S//10000)
    print('u above 32 lower u^2 D in S units',low)
    assert low*10>61*S

def test(n=30000):
    W,Z=delays(n,7)
    # k in thousandths. c=min_r (kappa*u/r+(r+1)/u)/2 is decreasing.
    def price(i,k):
        r=isqrt(k*i*i//(1000*n*n))
        if 1000*n*n*r*(r+1)<k*i*i: r+=1
        return S*(k*i*i+1000*n*n*r*(r+1))//(2000*r*i*n)
    pivot=price(12*n,1480)
    over=3*(pivot+1-S)
    b=isqrt(1490*S*S//1000)
    under=3*(b-S)
    L=U=0
    for i in range(2*n,12*n):
        if i<8*n:
            lo=n*W[i-n]//(i+1-n)
            hi=up(n*Z[i+1-n],i-n)
            if i>=4*n:
                # B and C increase. Use B,C at left and right with log brackets.
                M,V=L+S//(i+1),U+up(S,i)
                a,A=4*n*S//(i+1),up(4*n*S,i)
                x=max(0,L-S+4*n*S//i)
                X=V-S+up(4*n*S,i+1)
                y=max(0,L-3*S//2+8*n*S//i-up(8*n*n*S,i*i))
                Y=V-3*S//2+up(8*n*S,i+1)-8*n*n*S//((i+1)**2)
                # negative singleton cofactor in [ell,.568], double in [.5,h].
                ell=560 if 3*i>=14*n else 500
                h=max(568*S//1000,up(2*n*S,i-2*n))
                hi=up(A*A*hi+h*X*X,S*S)+up(ell*(Y*S-2*a*x),1000*S)
                lo=(a*a*lo)//(S*S)+(568*(y*S-2*A*X))//(1000*S)+x*x//(2*S)
                L,U=M,V
        else:
            hi=up(6784*n*n*S,1000*i*i)
            lo=0
        over+=up((price(i,1480)+1-pivot)*hi,S*n)
        under+=max(0,price(i+1,1490)-b-1)*max(lo,0)//(S*n)
    # On u>=12 refund c(12)-c(u) with density >=6.1/u^2.
    # Nearest integer to sqrt(kappa)*u gives c<=b+1/(2u)+1/(8*(b-1/24)*u^2).
    B=F(isqrt(1480*S*S//1000)+1,S)
    refund=F(61,10)*((F(pivot,S)-B)/12-F(1,4*12**2)-1/(24*(B-F(1,24))*12**3))
    over-=int(S*refund)
    # On u>=10 charge at least 1/(2u) above sqrt(kappa).
    under+=58*S//4000
    print('lower margin at 1.480, upper margin at 1.490 in S units',S-over,S-under)
    return S-over,S-under
if __name__=='__main__':
    import sys
    tail()
    lower,upper=test()
    if '--red' in sys.argv:
        # False claim: the margin remains positive through 1.490.
        if upper<=0: raise SystemExit('RED: the upper margin at 1.490 is already negative')
    assert lower>230000000 and upper< -1400000000
