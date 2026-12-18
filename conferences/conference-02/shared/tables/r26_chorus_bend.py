from r24_middle import *
import sys,json
from pathlib import Path
def poly(k):
    N=20
    for V,F,_ in shapes(k,N):
        A=list(map(sum,zip(*V)))
        K=[0]*k;g=0
        for j in range(k+1):
            for J in combinations(range(k),j):
                if 2*N*sum(A[i] for i in J)<(N-1)*sum(A):
                    g+=(-1)**j
                    for i in J:K[i]+=(-1)**j
        yield V,F,K,g
from math import lcm
scale=10**65
def pieces(k,B):
 for V,F,K,g in poly(k):
    if not any(K):continue
    for i in range(k+1):
        part=(V,F)
        for j,s in [(i-1,-1),(i,1)]:
            if j<0 or j>=k:continue
            part=clip(*part,lambda v:s*(100*v[j]-B*sum(v)))
            if not part:break
        if not part:continue
        for T in tri(*part,k):yield T,K,g,i
# integer homogeneous midpoint splitting
def divide(T,d):
 if d==0:yield T;return
 k=len(T)
 M=lcm(*map(sum,T))
 X=[[a*(M//sum(v)) for a in v] for v in T]
 m=[sum(z) for z in zip(*X)]
 Y=[[a*10**9//b for a,b in zip(v,m)] for v in X]
 i,j=max(combinations(range(k),2),key=lambda t:sum((a-b)**2 for a,b in zip(Y[t[0]],Y[t[1]])))
 v=prim([a+b for a,b in zip(X[i],X[j])])
 for h in (i,j):
    Z=list(T);Z[h]=v
    yield from divide(Z,d-1)
def row(P,K,g,i,B):
    k=len(P)
    M=lcm(*map(sum,P))
    X=[[a*(M//sum(v)) for a in v] for v in P]
    m=[sum(z) for z in zip(*X)]
    R=prod(m)
    H=[(k+1)*R-k*sum(a*(R//b) for a,b in zip(v,m)) for v in X]
    if min(H)<0:return
    # volume * (k*M)^k/R * H_i/R scale / (100 M k(k+1))
    u=det(P)*scale*(k*M)**k
    v=prod(map(sum,P))*factorial(k-1)*R**2*100*M*k*(k+1)
    Z=[a*u//v for a in H];s=sum(Z)
    if not s:return
    A=[sum((s+z)*a for z,a in zip(Z,col)) for col in zip(*X)]
    D=100*sum(a*w for a,w in zip(A,K))
    V=100*sum(A)
    F=sum(K[j]*(B*sum(A)-100*A[j]) for j in range(i))
    return (2*D-g*V,3*D-sum(K)*V,F,D)
def data(B,depths):
    out=[]
    for k,d in enumerate(depths,3):
        for T,K,g,i in pieces(k,B):
            for P in divide(T,d):
                t=row(P,K,g,i,B)
                if t:out.append(t)
        print(k,len(out),flush=True)
    return out
import base64,zlib
seeds=[(6, [8, 10, 8, 4, 0], [89, 2211, 10623], 'eNrtVz9v00AUf0kMdSMTA6qUkaifIAsLSzowMSF16JeooAyI8awuZGRhQQzekBACPkBFLNiqVkKqEFIz1ANCBkWOFSrFiKt/vLu4pmmsOKKqQJCfdc679+/ee3bunoEMJfo/0KZHgKbMlBMpukHUSOeJ4Y+beFL/fPXCSPpScrFcvNVF09KYb7WbFqnZAIhuJInSUYPKFq0z+82ADO2aeRsHVVzv9j1ln6TFT5APKpfpKdvJO3Q5s7+Li0rWR9MqtE9hksX0rkMuR/kd8GIvdrrH8tjg3E3aVsm4n3vsjYIt6Ugtd3DAjr7l+3f88Xl8KhKDLDpylmwZypdEbnfE7WBWSH4SGI70j3hs6zWAwxntf3A81SGXKqsnP6aW0FH28b6Fc0Z86I7NX5+SNwrsnTOu/9f86zbTuxtKWpQhkWWFMgwz+XI62szbTMfyCXkGy6IXYwyHnCAI8AmGep+P7fhd7iEcTInIPEM2vZEH38+VunyNCI/mmOMcgTnmmOOfRaXyi65fEaL1oNimXsc1rAmlKfhSEJG/k0pXCCbstto8VHNWtLPodo78LU2skEcBYXGfYEweoXmxDOmD2TQWdPOb9SR8KjZqH+83W8RN7eoJD9XCfY423kn6ohJbBS/fpBou2PdKttIpzbA32vYa61XSeOy9nIgvCYGJKne4W+xg+Js92E70J8+Ivee3l25d5c8HY/ITz8ErjvAZHosFpvHwSXE6onBBf7r9FJGE+Amq1dJX'), (7, [8, 10, 8, 4, 0], [95, 4023, 9871], 'eNrtV81rE0EU/2Wz0iAxyQbKXoSE0oOn0JsnaSk9epVe/ROKiifLLBKkp5hjT6Z/QEHwLGSOpYTYm14kwZOUsllKJCHZzPPN7iZtPhrBUBTNbzO8fd9vZoeZF6IRBP4bOIv6fw1pc+3m2E0PMN2hND98KSF5ZZtq4kip7mmZkDLvKIaWhbRQCOkEUkP3QiEg7F+m7jFSxTKbt2CUvkVxUjP9A2zNn15+SvIekAfyzYkDKX3nlSLH8ZTeNKyTJ98PCb2PvlQB3292wg2lQv1YyGLFPWRGrqeTIOpL9BT552d04RL5bp3rrXQUe5bf+mH8YuB27pQ22kw9rLkEzx0g6de13uc02vBHtIk9igQR8Mx1835QR3LvscRF4KOC6gbqqr6NMyBj5HJPyXvgH/t17CnWbSVoQejY3aO7/R71qM8P0IZSL8b0Xyifn+fPS9xeJP/fhe0J3gy3MbVrNa/G35hHotYFdmCS5iexE43rkFKSbOG168Ko1XjF69pGtuqXtziRg2jMg8QSS9wiaIkllvhnEY9XrVlyYZMInmtoDoaNjw/aZF16FcIWKzHYsfC0sAIq7F0LWI2Nnx694UuCfdOBv3iHqiUssOU6Hhn79g3nja5jn9JV0zZGfYf+pbXmPkRWcAEGV7GN3RjFwQFXRjf/L86ysBqdYfMlOvGGfQ8f8BkVy0AGc+oR9LBqcDaixgyL3LSoxYk+RR3kb/VZxh+7BDLIiA7TrP1Es9npW6LR5d7T7F9SsGLPZ88hN/oLM1vfmTP/xE8ojfKw'), (8, [8, 10, 8, 4, 0], [102, 3260, 9447], 'eNrtVkFrU0EQ/vZpSRHFBikRPCTYS5FAg3jPK3jord48eIg/QKHgweNbxGMoPXoMXhXs0Ys05FRoiAUPHptzlNclFRLSzY6z+9b2SZ+tiFaU9y1vZ3ZndnZmmZ23RMeoI8f5o6uATsdy1WpTWcr9q0SyuXn2+qpCR3pLzU5ClUokCf0NsBtIKSEdB9li2oa++87LY4RhBZgM3ejSmOY4n/r8ZdhKYgou4s0Iu5DNdbYVQxnqqudWv/b6pRpDVpQxsXG6s5Uv33wA5rgh6EFhagy1u2ai9Zg2Dl64HG4dxmbN7utzmtdcRi10ZqamGLRDva9J92KtCWuZ/jHuJYQjwkGPTOqOyBa58Wf+tJfoFD9leiel7w9v2DKKhtysba2xsMOyCeu6fW4Du/2n9HbduDnjZSZ1frWIu7J5qP1+Nj5D37mWiX/mGuy3OS96n1yC9LGTZBVzP5eeUg7kAM/i2I38Ojno9v9yVDKvbzn+JChHjhz/LYRYSt/x9z/+w29nV4MSNeh+QzxwOlcCwX1UonpUWi3MnFY/IqpTmTUdD4iZqEANoCjqxYgXzjt714/qUEmcUZOW2GLkTRfYq3JdbAm6QNcKxRuYF6f4EXk/PmRI905ObdFNusrOy8VfOW92/9Y5le4NfHw0eszhrQQrs9uLdirkB/ExRmRbdTSlZXumT044Wz56ZmREcpgeLHwFz59Q0A=='), (9, [8, 10, 8, 4, 0], [110, 6435, 9691], 'eNrtVr9r20AU/iSl2INpDaVotCAZQpdk61LQ2KWQbhndOQSSUkqmchpN6ZA/oWMGEzS3g0VH10PxP5AMGYIpiRIMCorQ13fnSM6PNnbHBn3Hu3v3Tvfde3Dv9Mhr8FGhwnwIRL4gvmGr6y4yEnwiV/fJ+0kaP6X7LLIHOx15wImhDoRZ2IOLX9mtDUN0om4w8nJ8J3cZTvgt2fMDW7AXYNu9RF9lWySkOb9RbD4fax+9Dr5iuWkD5Cz/dCjR8WEep0WKAJcb2Umed07JPWbpiLE5R8dq1nd4+nZ/mlJXLLsSofj7xszDEJZ9SZ4zm6x7OuZmvtqIjS0my7H044mIs41AbFrg+e+X1HiJ8l3Gm8ivZK74/jcM0AX6fVHk7g0Gpb0PbTsyelfr2uZ5VaJWeMhghQoVHiwcZ0Xn+IG0O//zieXMokpqvqPcFTyGcn2H6gL0PzozyX0q3bcs5Yqm1PqU20ENLbvQi/EPHEo3WEmT79him6qJtadtV1ltU5jVsP7MtbQ2hyf34oDP0zXq8rJu5mlZ4/BavfM3zH5JP1gL0+D/FdHLBEPFzUQxfBTVx691DTxEIksFK1+QPWnkt8Xb3tVKnrue90rt1W93x8sf'), (10, [8, 10, 8, 4, 0], [119, 4654, 9237], 'eNrtVr1KA0EQnsudXDDBS0SwzIoINsGfxkpO9AUECx/AVoiN9aZMIZo3MLVY+AQmtQgBfYCIiI2iZxK4YC77OXfxNDEqQcRC7ltmZ29mdvb2Z4YBeiEpwj+GGMIGIimSyPVI9ogqJSJn9qy1gnzhoeC/FNpTah6t41VUIE6BlFDBC6LF7VESkOGL+oNd5V+pD8X7UilOCr+7TsEJ3XdZ9/ucD6flpHit/Vsig06NpvHJ/o+CFuJCqSJOevU3fEHwZYLnreMq4G9anSm2TnQMRVtMNEaUE1SH0z65e4/gZyh4zJt/d/7fYoR2A75g8slMD+pn2GK6Ry54PEXjUaxGiDBMuo4QIcK/hWWV06hxoM/7xZtDtaTxdcxn/O4JNW5VlLk3XRt+C7OFEWaMGntl2DClbmdImnMEeUDsQcKCibkG2bpFcpLVmvVtlinjshOOJLTGIRJtd8CK8uJ6x5X8J0VPsb3XlVbi9U7j3UoFRWTF8wKPHn5eRWp6/7dfkPpU3Uikdc3Wy5uTGsXjE2yZcLPusrtMMR5r2dhsrDtjLUXa6/JVPC59vJcvErC/gfQL8jlkYg==')]
def seal(seed):
    B,depths,mid,bitstring=seed
    L=data(B,depths)
    bits=int.from_bytes(zlib.decompress(base64.b64decode(bitstring)),'little')
    assert bits.bit_length()<=len(L) and len(set(mid))==3
    z=[0 if i in mid else (-3 if bits>>i&1 else 1) for i in range(len(L))]
    def totals():
        return [sum(w*x for w,x in zip(z,col)) for col in zip(*L)]
    u,*g=totals()
    A=[list(L[i][1:]) for i in mid]
    def signed(X):
        (a,b,c),(d,e,f),(g,h,i)=X
        return a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g)
    for j,i in enumerate(mid):
        T=A[:];T[j]=[-v for v in g]
        z[i]=Q(signed(T),signed(A))
        assert -3<=z[i]<=1
    val,*err=totals()
    assert err==[0,0,0]
    lower=val/scale
    print(B,lower*10**12//1,flush=True)
    assert lower>Q(140097,10**6)
    return dict(knot=rat(Q(B,100)),depths=depths,count=len(L),pivots=mid,slopes=[rat(z[i]) for i in mid],bound=rat(lower),floor12=lower*10**12//1)
if __name__=='__main__':
    assert __debug__
    p=Path(__file__).with_suffix('.json')
    doc=dict(scope='N>=20 independent cap-four free price. One continuous bend at a listed knot. Pure rational lower certificate.',scale=scale,rows=[seal(row) for row in seeds])
    if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(p.read_text())
    if '--red' in sys.argv:assert min(x['floor12'] for x in doc['rows'])>140098000000,'8/100 row does not certify .140098'
