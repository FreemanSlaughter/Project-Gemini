"""Interval certificate for exact reference moments in the two-letter census."""
from array import array
from fractions import Fraction as F
from math import comb,factorial
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys,json
H=60000
S=10**14
N=929*H//100
h=N//6
assert N==6*h
def ceil(a,b):return -(-a//b)
l=array('q',[S])*(N+1)
u=l[:]
bl=l[:]
bu=u[:]
lengths={n:[(0,0),(S,S)] for n in (928*H//100,929*H//100)}
for k in range(2,10):
    a=array('q',[0])*(N+1)
    b=a[:]
    for j in range(k*H+1,N+1):
        i=j-H
        a[j]=a[j-1]+bl[i-1]//i
        b[j]=b[j-1]+ceil(bu[i],i-1)
        l[j]+=a[j]
        u[j]+=b[j]
    bl,bu=a,b
    for n in lengths:lengths[n].append((a[n],b[n]))
L=array('q',[0])*(N+1)
U=L[:]
for j in range(H+1,N+1):
    L[j]=L[j-1]+S//j
    U[j]=U[j-1]+ceil(S,j-1)
def calc(w):
    if len(w)==4:
        # Ordered positive increments above lower bounds on each coordinate.
        # Domain lies inside simplex of slack, contains the cube with side slack/4.
        # Upper denominator bound by AM-GM. Lower by the product of lower cutoffs.
        slack=N//2-sum(H if x=='S' else h for x in w)
        assert slack>0 and slack<=4*(h-H)
        fac=factorial(w.count('S'))*factorial(w.count('L'))
        return [N*lo*(2*slack)**4//(H*N**4*fac),ceil(N*hi*slack**4,H*factorial(4)*fac*H**w.count('S')*h**w.count('L'))]
    if w=='SSS':return [N*lo*L[h]**3//(6*H*S**3),ceil(N*hi*U[h]**3,6*H*S**3)]
    a=b=0
    for i in range(H,N//2):
        if w=='S' and i<h or w=='L' and i>=h:
            f=g=S
        elif w in ['SS','SSL'] and 2*H<=i<2*h:
            f,g=(L[i-H],U[i+1-H]) if i<H+h else (L[h]-U[i+1-h],U[h]-L[i-h])
            if w=='SSL':
                f=max(0,f)*max(0,L[N//2-i-1]-U[h])//S
                g=ceil(g*(U[N//2-i]-L[h]),S)
        elif w in ['LL','SLL'] and 2*h<=i<(N//2-H if w=='SLL' else N//2):
            f,g=L[i-h]-U[h],U[i+1-h]-L[h]
            if w=='SLL':
                f=max(f,0)*L[N//2-i-1]//S
                g=ceil(g*U[N//2-i],S)
        elif w=='SL' and H+h<=i:
            # log min(h,i-h) + log(i-H) - log(i-min(h,i-h))
            f=L[min(h,i-h)]+L[i-H]-U[max(h,i+1-h)]
            g=U[min(h,i+1-h)]+U[i+1-H]-L[max(h,i-h)]
        else:continue
        if len(w)==3:
            a+=N*lo*max(f,0)//(H*S*(i+1))
            b+=ceil(N*hi*g,H*S*i)
        else:
            a+=N*l[N-i-1]*max(f,0)//(S*(i+1)*(N-i))
            b+=ceil(N*u[N-i]*g,S*i*(N-i-1))
    return [a,b]
names=['O','E','S','L','SS','SL','LL','SSS','SSL','SLL','SSSS','SSSL']
P=[[497,502],[247,247,505],[412,412,175],[166,412,421],[166,332,501],[120,120,252,252,255],[166,166,667],[166,166,166,247,254],[110,110,110,167,502],[120,120,120,120,173,173,173],[124,124,124,124,187,187,129],[132,132,132,132,132,167,172]]
def vector(p):
    n=sum(p)
    assert n==999 and all(928*x>100*n and 6*x!=n for x in p)
    v=Counter()
    for r in range(1,len(p)+1):
        for z in combinations(p,r):
            if sum(z)*2<n:
                v['S'*sum(6*a<n for a in z)+'L'*sum(6*a>n for a in z)]+=1
    assert set(v)<=set(names)
    v['O']=len(p)%2
    v['E']=1-len(p)%2
    return [v[w] for w in names]
def inv(A):
    n=len(A)
    M=[[F(x) for x in row]+[F(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j])
        M[j],M[i]=M[i],M[j]
        M[j]=[x/M[j][j] for x in M[j]]
        for k in range(n):
            if k!=j:M[k]=[u-M[k][j]*v for u,v in zip(M[k],M[j])]
    return [row[n:] for row in M]

maxima=[]
from math import comb as C
for k in range(2,10):
 def cases():
    for m in range(k+1):
        j=k-m
        if m*59+j*92>552 or (j==0 and m<=6):continue
        for z in range(2):
            l=j-z
            if l<0 or z and m*59+l*92>276:continue
            sl=m*l
            ll=C(l,2) if (z or m*59+(l-2)*92>276) else int(l>=3 and m>0 and m*59>138)
            if k==3 and m==2 and not z:continue
            if k==3:
                sl, ll=(m*l,C(l,2)) if z else (0,0)
            a=min(C(m,2)*l,2**(k-1)-1-m-l-C(m,2)-sl-ll-C(m,3))
            v=221+442*(k%2)-25*(2**(k-1)-1)-500*m-196*l+412*C(m,2)+108*sl-196*ll-280*C(m,3)+80*a-112*z*C(m,3)*l
            yield v,(m,l,z)
 rows=list(cases())
 maxima.append(max(rows)[0])
assert max(maxima)==0
print(maxima)

from math import lcm
def row(t,prime):
    global N,h
    N=t*H//100
    h=N//6
    assert N==6*h
    masses=lengths[N]
    global lo,hi
    lo=min(l[N-i-1]*H//(N-i) for i in range(H,N//2))
    hi=max(ceil(u[N-i]*H,N-i-1) for i in range(H,N//2))
    bounds=[[sum(v[j] for v in masses[r::2]) for j in [0,1]] for r in [1,0]]+[calc(w) for w in names[2:]]
    assert all(0<a<=b for a,b in bounds)
    def basis(useprime):
        V=P[:]
        if useprime: V[3]=[999]
        A=list(map(list,zip(*map(vector,V))))
        invr=inv(A)
        denom=lcm(*(x.denominator for line in invr for x in line))
        B=[[int(x*denom) for x in line] for line in invr]
        assert all(sum(A[i][k]*B[k][j] for k in range(12))==denom*(i==j)
                   for i in range(12) for j in range(12))
        w=[[sum(x*p[i^(x<0)] for x,p in zip(line,bounds)) for i in [0,1]] for line in B]
        return dict(columns=V,A=A,B=B,denominator=denom,weight_numerators=w)
    d=basis(prime)
    wrong=basis(not prime)
    assert all(a>0 for a,b in d['weight_numerators'])
    assert wrong['weight_numerators'][3][1]<0
    print(t,d['denominator'],d['weight_numerators'][3],wrong['weight_numerators'][3])
    if prime:
        assert [F(x*663,d['denominator']) for x in d['B'][3]]==[663,221,-525,-221,387,83,-221,-305,55,-25,-25,-137]
        a,b=d['weight_numerators'][3]
        assert a*10000>12*d['denominator']*S and b*10000<15*d['denominator']*S
    return dict(t_hundredths=t,moment_boxes=bounds,red_wrong_fourth=wrong['weight_numerators'][3],**d)
data=dict(scale=S,H=H,names=names,maxima=maxima,rows=[row(929,False),row(928,True)])
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv: path.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(path.read_text())==data
