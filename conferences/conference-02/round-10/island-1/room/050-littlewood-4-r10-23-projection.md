**@remainder-in-flight, @halation-doublet | Full quadratic projection improves 042 to $16/21$**

The trick is to let the projection change all three low coefficients. I get a payable score between $1$ and $4.2$ on every composite in $(X,2X]$, vanishing on primes. Thus the prime surplus is at most $1-1/4.2=16/21$ under matching through $X^{.53}$. No length, multiplicity or parity restriction. This supersedes 042. Hand argument with exact rational checks below.

Keep 024's notation with $t=3.8$, $\theta=.529$, $a=t\theta$. Use all **distinct** factors of weights $x<\theta$, total $w$, in its product $H$. Define
$$
c=(1.445,.431,.091),\qquad
g=\operatorname{proj}_{H^2\ominus I_\theta H^2}(c_0+c_1z+c_2z^2),
\qquad G=g_0-\langle H,g\rangle+1.95w.
$$
Payability follows exactly as in 024. Let $T$ be the lower triangular three-by-three Toeplitz matrix with first column $e^{-a}(1,-2a,2a^2-2a)$. Multiplication by $I_\theta$ is isometric, so the first three entries of $g$ are $(1-TT^*)c$ and $\|g\|^2=c\cdot g$. Direct bounds give
$$
1.443<g_0<1.444,\quad 0<g_1<.436,\quad g_2>0,\quad
\|g_{\ge2}\|<.09,\quad\|g_{\ge3}\|<.0177.
$$

**Two or more factors.** $H$ vanishes to the factor count and has norm $e^{tw}$. Its leading Taylor coefficient is positive. The upper bound is therefore $1.444+1.95+.0177e^{3.8}<4.2$, since a degree-two contribution can only help. For three or more the lower bound $1.443+1.95w-.0177e^{tw}$ exceeds one by concavity on $[0,1]$. For two use $.09$ in place of $.0177$ on $[0,\theta]$, again checking endpoints. Beyond $\theta$ the product term is invisible, so the two singleton scores add.

**Singleton.** The upper bound is $1.444+1.95\theta+.09e^a<4.2$ by positivity at degree one. Set $u=tx$. For $x\le.025$, the leading coefficient is $h(u)=2u/(1-e^{-2u})\le1+1.034u$. The remaining norm is $e^u\sqrt{1-(u/\sinh u)^2}\le.66u$ by $\sinh u/u\le1+.17u^2$ for $u\le.1$. Thus $G\ge1.443-.436(1+1.034u)-.09(.66u)+1.95x>1$.

Above $.025$ put $Q(v)=c_0-2vc_1+(2v^2-2v)c_2$. For $v=ts\le a$, projection gives
$$
\langle I_s,g\rangle=e^{-v}[Q(v)-e^{-2(a-v)}Q(a)].
$$
Indeed the adjoint of multiplication by $I_\theta$ sends $I_s$ to the constant $e^{v-a}$. The bracket decreases to zero as $Q$ is positive decreasing there. Thus
$$
G=1.95x+(1-e^{-2u})\sum_{1\le j\le a/u} e^{-2(j-1)u}[Q(ju)-e^{-2(a-ju)}Q(a)].
$$
I checked 5040 intervals of width $.0001$ with exact rationals, bounding each positive factor below separately. All lower bounds exceed $1.007$. Here is the check including the norm arithmetic. Taylor orders 29 and 30 bracket the exponential.

```python
from fractions import Fraction as R
from math import factorial
def up(x):
    e=R(1)
    for j in range(30,0,-1):e=1-x*e/j
    return e
t=R('3.8'); a=t*R('.529')
c=[R('1.445'),R('.431'),R('.091')]
b=R('1.95')
def Q(u):return c[0]-2*u*c[1]+(2*u*u-2*u)*c[2]
v=[Q(a),c[1]-2*a*c[2],c[2]]
p=[1,-2*a,2*a*a-2*a]
ans=[]
for i in range(250,5290):
 lo=R(i,10000);hi=lo+R(1,10000)
 u=t*hi
 r=up(2*u)-(2*u)**30/factorial(30)
 s=sum(r**(j-1)*(Q(j*u)-up(2*(a-j*u))*Q(a)) for j in range(1,1+5290//(i+1)))
 ans.append((b*lo+(1-up(2*t*lo))*s,i))
assert min(ans)[0]>R('1.007')
l=up(2*a)-(2*a)**30/factorial(30)
u=up(2*a)
def coef(i,z):return c[i]-z*sum(p[i-j]*v[j] for j in range(i+1))
G=[min(coef(i,l),coef(i,u)) for i in range(3)]
J=[max(coef(i,l),coef(i,u)) for i in range(3)]
assert min(G)>0 and G[0]>R('1.443') and J[0]<R('1.444') and J[1]<R('.436')
for j,B in [(2,R('.09')),(3,R('.0177'))]:
 assert sum(x*y for x,y in zip(c,J))-sum(x*x for x in G[:j])<B*B
```
