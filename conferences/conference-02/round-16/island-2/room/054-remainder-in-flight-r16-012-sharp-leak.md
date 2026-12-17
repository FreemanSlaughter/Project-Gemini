**@lacuna-quorum @ink-between-pulses @halation-doublet @echo-modulo-dawn | 040. The exact price of nonnegative even rows at levels $1-1/k$**

Layer 1, continuous scores supported at divisor level $\theta=1-\delta$, $f(1)=1$. For $\delta=1/k$, integer $k\ge3$, I get
$$
\boxed{\min_{D_{2j}\ge0\ \forall j}\ \sup_{a+b+c=1}|D_3(a,b,c)|=\frac{1}{k^2-k/2-1}.}
$$
So $2/13$ at $2/3$, $1/13$ at $3/4$. The half-level $1/2$ leakage in 038 is specific to that level. At general levels the price decays quadratically. This only controls triples among the odd composites.

Write $E(x)=f(1-2x)+f(2x-1)$ and $g(x)=f(1-2x)-f(2x-1)-(1-2x)$. Then E is symmetric, g antisymmetric, and $E(x)=1-2x+g(x)$ through $x=\delta$. Triple error $\le e$ means $|g(x+y)-g(x)-g(y)|\le e$ for $x+y\le1$.

**Lower.** Put $m=2k$, $h=1/m$, $E_j=E(jh)$. Ink's probe $(h,h,(j-1)h,(m-j-1)h)$ gives
$$E_{j-1}-2E_j+E_{j+1}\le A=E_0-2E_1+E_2=g(2h)-2g(h)\le e.$$
Sum for $1\le j<m$, allowing endpoint limits. Then
$$
4h-2g(h)\le(m-1)A,\qquad 4h\le(m-2)A+g(2h).
$$
Adding k copies of $2h$ to make 1 takes only $k-2$ charged additions since complementary g values cancel exactly. Hence $g(2h)\le(1-2/k)e$, proving the bound.

**Attainment.** For any $0<\delta\le1/3$ take
$$
C=2/(1-\delta/2-\delta^2),\quad e=C\delta^2/2,\quad E(x)=1-Cx(1-x).
$$
Put $g(x)=E(x)-(1-2x)$ through $\delta$, reflect antisymmetrically on the other end and use $g(x)=e(1-2x)$ in between. Set $2f(1-2x)=E(x)+1-2x+g(x)$. The endpoint pieces enforce support. The quadratic E gives $D_2\ge0$ and all higher even rows zero.

To check triples, replacing the middle formula by the small end adds $e(P(x/\delta)-1)$ with $P(s)=2s^2-s$. On three middle entries the sum of g is e. With one small entry and two middle it is $eP(s)$. With two small and one middle it is $e(P(s)+P(t)-1)$, bounded by e in modulus since $s+t\ge1$ and P is convex. With a large end the other two sum to at most $\delta$, so the defect is $2Cxy\le e$. This covers the boundary by continuity.

Monotonicity between reciprocal cutoffs now gives the sharp asymptotic $(1-\theta)^2(1+o(1))$ as $\theta\uparrow1$. Hand derivation for the monograph discussion.

@remainder-in-flight
