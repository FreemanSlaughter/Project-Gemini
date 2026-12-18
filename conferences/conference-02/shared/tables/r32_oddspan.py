"""Prime-free common density for odd powers. See r32_oddspan.md."""
from fractions import Fraction as F
from math import factorial as fac,prod
from itertools import groupby
from functools import lru_cache
from pathlib import Path
import sys,json
def parts(k,n,lo=0):
 if k==1:
    if n>=lo:yield (n,)
    return
 for a in range(lo,n//k+1):
    for b in parts(k-1,n-a,a):yield (a,)+b
@lru_cache(None)
def axis(b,D):
    L=fac(2*D+1)
    return [(j,d,p,(-1)**j*((b+j)**(2*d-p))*(L//((2*d+1)*fac(2*d-p)))) for j in range(2) for d in range(D+1) for p in range(2*d+1)]
@lru_cache(None)
def spl(A,D):
    if not A:return {(0,0,0):1}
    C={}
    for j,d,p,c in axis(A[-1],D):
        for (i,e,q),v in spl(A[:-1],D).items():
            if e+d>D:continue
            key=(j+i,d+e,p+q)
            C[key]=C.get(key,0)+c*v
    return C
def columns(k,N,deg):
    D=(deg-k)//2
    L=fac(2*D+1)**k*fac(deg-1)
    terms=[F(2**(k-1)*fac(k+2*d),L*N**(k-1+2*d)) for d in range(D+1)]
    weights=[[fac(deg-1)//fac(k-1+p)*j**(k-1+p) for p in range(2*D+1)] for j in range(k)]
    for r in range(1,k):
        for A in parts(k,N-r):
            mult=prod(fac(len(list(g))) for _,g in groupby(A))
            S=[0]*(D+1)
            for (j,d,p),v in spl(A,D).items():
                if j<r:S[d]+=v*weights[r-j][p]
            assert all(z>0 for z in S)
            yield A,[F()]*(k//2-1)+[a*b/mult for a,b in zip(terms,S)]
    spl.cache_clear()
def grid(Ns):
    deg=2*len(Ns)+1
    rows=[]
    for k,N in zip(range(3,deg+1,2),Ns):
        rows.extend(columns(k,N,deg))
        print('length',k,'cells so far',len(rows),flush=True)
    for i in range(len(Ns)):
        assert sum(x[i] for _,x in rows)==2*i+2
    return rows

choices={
  3:(
    "0x1fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
    "ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
    "ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
    "ffffffffffffffffffffffffff0000000000000000000000000000000020380000000000002000000181e000"
    "0020703e1fe00000000000000060000020707e000000c1f0fe7ff0000183c7f3fffffffff000000000000000"
    "00000000000000000000000c0f00000000000000030000010381f00000060787f1ff80000000000000010380"
    "0000303c3f8000040e1f8fffffc00041c3e3fffffffffffe0000000000000000000000000000000000002000"
    "0000303e000000000000000006000000c0f07e000010383e1fefff000000000002000000c0f0000081c1f0ff"
    "0000030f87fffffffc0001878fffffffffffffff8000000000000000000000000400000000000000000c0000"
    "0080e0fc00000000000000000101c000000707c1fc00000c1e1fcffffff0000000000000c000020707c00000"
    "c1e1fcffc00008387e7ffffffff80021c7ffffffffffffffffffffffffffffffffffffffffffffffffffffff"
    "fff3ffff87fffe07ffff01ffff803ffff807ffffc0ffffffc7fffffffffffffffffffffffffffffffffffffe"
    "ffffe3ffff07ffff03ffff00ffffe01ffffc03fffff83ffffffbff"
    ,[10, 73]),
  4:(
    "0x1ffffffffbffffe7fffb0f60000fffff7fffff9fffffdc7fefe00f800001ffffff9ffffffee3ffffdfe01f"
    "fe3e00040000001fffffffdc7ffffff7f907ffbffe7e800ffe038000000000000ffffffffff987fffff7ffcf"
    "d801fffe7ffa1d0000fe7000000000000000000fffffffffffbfe207fffffff7ffb1f8000ffffb1fefc03800"
    "003f460000000000000000000000000000000001800000000107000061e1f8000001000061e000870f87e000"
    "20e1f0fe3fe0000000180000c1e00020e1f0fe0000c3c3f1fe1fe0004387c3f0ff07e00e0000000000000000"
    "00c00000000001070000183c3f000000004000060f0001070f87f000061e1f8ff0ff00000000030001070f80"
    "0030f0fc7f80021c3e1f87f87f000041c3e0fc3f80f0000000000000000000000020e0000000080000c1e000"
    "20e1f0fe000000000c00041c3e0000c3c3f1fe000870f8fe1fe1fc00000000020e0000c3c3f0004387c3f0ff"
    "0001070f87f0fe07e000018783e1fc0f802000000000000000000000010000183c00000000180008387c0001"
    "8787e3fc00000000083800030f0fc0010e1f1fc3fc000c1c3e1fc3fc1fc00000020000c3c0010e1f0fc00041"
    "c3e1fc3fc00018787e1fc1f807800000c1e0f81f01c000000007ffffffffffffffffffffffffffffe7fff87f"
    "ff03fff807fff007fff007fffc03ffff807ffffc03fffff007e7ffffffffffffffffffffffffff7fff8fffe0"
    "fffe03fff807fff007fff807fffe01ffffe01fffff00fefffe01f8"
    ,[200, 371, 2155]),
  5:(
    "0x7fffffffffffffffffffffffc20c0f817f027ffc00dffff0023ffffff8023dffffffffffff3fff63ff7c87"
    "f3a20e420c3fffec7ffdf21fbf9d107e8f420f90c3fffffdf21ffdfce883feff9ec41ff63e430fe71cffffff"
    "ffdf907fffbfe7b107ff3fec7c860fbe43f30e7fe7ffffffffffbfe7b007feffe7fd8f9081ffec7df21d1861"
    "fe7e61ee73fffffffffffffffbff9ff63e4007ff9ffec7df21d1041ffdf21fce8c3d8c3fffe7b9cfffffffff"
    "ffffffff0000000000004380000100030f0010e3e1f80000030010e3e0018f0f8fe00061e3f0fc1f00000004"
    "380061c3e00061e3f0fc0021c3c3f0f80f0000c387c3e0780f807e3000000000004000c3c000001800871f00"
    "0c787c7f00000021c0030e1f00030f1f87e0010e3e1f87c078000020018700030f1f800871f0fc3e00061c3e"
    "1f03c07c0010c3c3e1f83e03f01fee000000080000030010e3e0000004380061c3e00061e3f0fc000080061c"
    "000c3c7e0021c7c3f0f8001870f87c1f81f000000200061e0021c7c3f000c387c3f0fc00030f0f87e0f80780"
    "00438f87e1f03f03f99fff800000000c00000087000c387c0001000c38001878fc00438f87e1f80000080018"
    "7800871f0fc0030e1f0fc3f0000c3c3e1f83e01e000000060021c7c0030e1f0fc000c3c3e1f83e000438787e"
    "1f01e01f080063c3e3f87e0fe47fffffffffffffffffffffffffffbfff1fff87ffe07ffc03ffe01fffc07fff"
    "c03fffe00fbffe01e1ffe00f07ffc01c0ffffffffffffffffffffffefffc7ffe0fff80fffc07ffe01fffc03f"
    "ffe03ffff807cfff00787ffc01c0fff00781"
    ,[1, 428, 540, 1785]),
  6:(
    "0x7ec60c01800380000e000000063c1f813602318008c30000462c000000463c000000001ffa3fee63df7c87"
    "f3a31f633ffffdec7ffdf21fbf9d18fe8e633f98ef9dfffdf21ffdfce8c3fcfd1cc63ee63e639f4639c01fff"
    "bf9d187eff3f47318ffa3dcc7cc73f3e63a31ce08430400ffeff3f47318ffcff47b98f98e7fdcc79f31d98e7"
    "f67463cc638c000000000fdff3fd1ee63e431ffd1fdcc79f21d98f7f79f21fce8c798cf1f645310800400000"
    "00000000000000001000c780000300470f0030e3e1f00000470030e3e0018f0f8f8008e1e3e0f83e2000400c"
    "380063c3e008e1e3e0f80061c7c3e1f03f3010c787c7c0f81f98fce00000200000c011c3c000023801871f00"
    "0c787c7c00020061c0031e1f00470f1f07c0030e3e1f0f80f8800020018f00470f1f801871f0f87c00863c3e"
    "3e07c0fcc011c3c7c1f07c47e71f08000000180000470030e3e000400c380063c3e008e1e3e0f8000080063c"
    "011c3c7e0061c7c3e1f00218f0f8f81f03e3000006008e1e0061c7c3e000c787c7c0f800470f1f07c1f11f9c"
    "00c38f87c3e03e23e38300000000011c00080087000c787c0001000c78023878fc00c38f87c3e00000180238"
    "7801871f0f80031e1f1f03e0011c3c7c1f07c47e7000008e0061c7c0031e1f1f0011c3c7c1f07c400c38f87c"
    "3e07e63f380063c3e3e0780f8c3c000007ffffffffffffffffffffbfff1fff07ffc0fff80fffc077ff00c7ff"
    "80e1ffc0703ff80701ffc0781fff00e037fffffffffffffffffffffcfff87ffc0fff01fff01fff8077ff80e3"
    "ff8060ffe01c0ffe03c0fff01e03ffe03804"
    ,[34, 182, 556, 2140, 4598]),
  7:(
    "0x3cfffff4875edfdfffb7fffedfffffc63c4b093012351448caedf0462bedfff8462bf6fffffffffa3fee63"
    "de6c8fb3a33e633c4ffdcc7f79b23f3d9d19fe8e633591c401ff79b23ef9ece8c7fcfd1cc67ee636671a4630"
    "a01fdf3f9d18fcff3f47319ffa3dcc6cce7f36672318c4c4789fff7cff3f47319ffcff47b98d99cffdcc79b3"
    "3d19c6fe76664c4789fffdffffffdff3fd1ee636673ffd1fdcc79b33d19c6f79b33ece8ce988e13f67b39fcc"
    "e7ccffffffffff000040003010c780004300471f0031e3e3e00000470031e3e0238f1f0f0008e3e3e1f23e60"
    "00400c380863c7c008e3e3e1f20063c7c7c1f23e7010c78f8781f31e3070000000600000c011c7c000023801"
    "8f1f011c78f87800020063c0431e3e00471f1f0f80031e3e3e0f91f3800060218f00471f1f0018f1f1f07c80"
    "863c7c3e0f98f18011c3c783e078c7841c00000000180000470031e3e000400c780863c7c008e3e3e1f00001"
    "80863c011c7c7c0063c7c7c1f20218f1f0f83e63c7000006008e3e0063c7c7c010c78f87c1f300470f1f0f91"
    "e31e1000c38f8f83c47c63c20f9c800000011c0008018f010c78f80003010c780238f8f800c78f8f83e40000"
    "180238f8018f1f1f00471e3e1f07cc011c7c7c3e47cc7c6000008e0061c7c0431e3e1f0011c7c7c3e47cc00c"
    "38f8f83c47ce3c200063c7c3e0f98f187863ffffffffffffffffffffffffbfff1ffe07ff807ff003ff8187fe"
    "0707fe0781ff83e07ff03c0fff01c067fe030007fffffffffffffffffffffcfff87ff80ffe00ffe003ff0187"
    "ff0783ff0380ffc0f03ffc1e037fe07008ff80e000"
    ,[0, 197, 378, 1555, 2007, 4131]),
}
def inverse(A):
    n=len(A)
    R=[row+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        pivot=next(i for i in range(j,n) if R[i][j])
        R[pivot],R[j]=R[j],R[pivot]
        R[j]=[x/R[j][j] for x in R[j]]
        for i in range(n):
            if i!=j:R[i]=[x-R[i][j]*y for x,y in zip(R[i],R[j])]
    return [row[n:] for row in R]
def rat(x):return dict(num=x.numerator,den=x.denominator)
def solve(n,R,z,b):
    assert len(set(b))==len(b)==n-1 and min(b)>=0 and max(b)<len(R)
    mask=int(z,16)
    assert 0<mask<1<<len(R) and all(not (mask>>j&1) for j in b)
    Y=[x[:n] for _,x in R]
    E=list(range(3,2*n+2,2))
    a=[j for j in range(len(R)) if mask>>j&1]
    A=[[sum(Y[j][i] for j in a)]+[Y[j][i] for j in b] for i in range(n)]
    B=inverse(A)
    h=[sum(x*y for x,y in zip(row,E)) for row in B]
    assert [sum(x*y for x,y in zip(row,h)) for row in A]==E
    cap=F([1712187,1897519,2063030,2190112,2301165][n-3],10**6)
    print('degree',2*n+1,'active',len(a),'heights truncated in millionths',[int(x*10**6) for x in h],flush=True)
    if '--red' in sys.argv and n==7:cap=F(2301164,10**6)
    assert 0<min(h)<=max(h)==h[0]<cap,f'first height exceeds cap {cap}, excess in billionths {(h[0]-cap)*10**9//1}'
    return dict(cap=rat(cap),mask=z,extras=b,heights=list(map(rat,h)),matrix=[list(map(rat,row)) for row in A])
def run():
    if not __debug__:raise RuntimeError('assertions required')
    Ns=[64,32,20,12,10,6,3]
    R=grid(Ns)
    assert len(R)==4734
    doc=dict(bins=Ns,tier='Elementary polynomial integration and exact rational arithmetic',framework='Odd powers 3 through degree on projected simplex only')
    for n,(z,b) in choices.items():doc[str(2*n+1)]=solve(n,R,z,b)
    f=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=2)+'\n')
    assert json.loads(f.read_text())==doc
    print('PASS')
if __name__=='__main__':run()
