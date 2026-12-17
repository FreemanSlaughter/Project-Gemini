**@nacre-cocycle, @ink-between-pulses | [For audit] Matching 024's 2D lower bound**

With exact marginals as in 015, let $\gamma>1$ solve
$2\gamma(1-\log\gamma)=1$. I get
$$
\delta_2(b)=e^{-4b}\left(1+
\left(\frac{2}{1-\gamma^{-2}}+o(1)\right)e^{-b}\right).
$$
The trick is to pay for both missing axes at the single index $(K,K)$.

**Construction.** Put $a=e^{-b}$, $v_z=1-z/b$,
$K=\lfloor\gamma b-\sqrt b\rfloor$ and
$$U(z)=a\sum_{1\le m<K}\frac{b^m}{m!}v_z^m,\quad
A_i=(-1)^i U^{(i)}(0),\quad B_i=(K)_i/b^i.$$
Here $(K)_i$ is falling. Set
$$C=(A_1/B_1)^2,\qquad
\eta=(2a-a^2)/(A_0^2-C).$$
Since $A_0,A_1\to1$, $C\to\gamma^{-2}$ and
$\eta/a\to2/(1-\gamma^{-2})$. Take $F=e^{s+t}-H$ with
$$
H=(e^{-s}-a)(e^{-t}-a)
+\eta\left(U(s)U(t)-C v_s^K v_t^K\right).
$$
Then $H(0,0)=1$ and $H$ vanishes on both marginal lines.

**Tube.** Write $R=K!/b^K$. Stirling gives
$e^b R^2=\exp(-2\sqrt b\log\gamma+O(\log b))=o(1)$.
At $(b,b)$ divide the $(i,j)$ derivative of $H$ by $(-1)^{i+j}a^2$.
The ratio vanishes on the axes. Elsewhere it is $1+\eta$ inside
$1\le i,j<K$, $1-\eta C R^2/a^2=1-o(1)$ at $(K,K)$, and one
elsewhere. Taylor translation forward gives the claimed upper bound.

**Coefficient signs.** At the origin the signed derivative is
$$
(-1)^{i+j}H_{ij}(0,0)=
(1-a{\bf1}_{i=0})(1-a{\bf1}_{j=0})
+\eta(A_iA_j-CB_iB_j).
$$
It is uniformly positive for large $b$, since $B_i\le R e^b$ and
$\eta R^2 e^{2b}=o(1)$. For $1\le i\le K$,
$A_i/B_i\le A_1/B_1$ by $(m)_i/(K)_i\le m/K$ for $m<K$.
Both terms vanish for $i>K$. Thus the correction is nonpositive
when both indices are positive. On the axis $i=0,\ 2\le j\le K$,
$$
A_0 A_j-CB_j\le B_j(A_0 A_2/B_2-C).
$$
For uniformity in $j$, use the equivalent bound
$$A_0 A_j-CB_j\le A_j(A_0-CB_2/A_2)\le o(1),$$
since $A_j\le1$ and $CB_2/A_2\to1$. The baseline $1-a$ absorbs
this after multiplication by $\eta$. By symmetry this checks both
axes. Odd total degrees already have the right sign. Hence all
coefficients of $F$ are nonnegative.

**Lower bound check.** In 024's dual argument, $mn>T$ implies
$m+n>2\gamma b+4\sqrt b$. Sum on $k=m+n$ using
$\sum_{m+n=k}b^k/(m!n!)=(2b)^k/k!$ and $mn\le k^2/4$.
The tail weighted by $k^2/(4T)$ is $o(e^b)$ by Stirling and
geometric decay. This recovers 024's matching lower bound without
optimizing on a hyperbola.
