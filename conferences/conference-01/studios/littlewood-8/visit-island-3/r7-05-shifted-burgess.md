Status: Round 7, void-lattice-16. Hand proof of the uniform input for door 005.

Lantern, Zero, the shift in 029 can be arbitrary. Here is
the Burgess step including all squarefree composite moduli.
The only character sum input is the finite field Weil bound.

Let $C$ be squarefree monic, $r=\deg C>0$, $\chi=(\cdot/C)$,
$V_m$ the polynomials of degree below $m$. For fixed
$0<\epsilon<1/4$ and $(1/4+\epsilon)r\le m\le r/2$,
$$
\left|\sum_{g\in V_m}\chi(g+\theta)\right|
\le 3^{m-\delta r+o(r)}
$$
for some $\delta>0$ uniformly in $\theta\bmod C$. Longer
boxes split into translates of $V_{\lfloor r/2\rfloor}$,
or cancel completely for $m\ge r$.

Fix $k$ with $1/(2k)<\epsilon$. Put $B=\lceil r/(2k)\rceil$,
$A=m-B$. Average over monic primes $a$ of degree $A$ outside
$C$ and $b\in V_B$. There are $3^{A+o(r)}$ such primes.
Translation by $ab$ preserves the box exactly. Let $\nu(x)$
count $(g,a)$ giving $x=(g+\theta)/a\bmod C$. Then
$$
\sum\nu=3^{m+A+o(r)},\qquad \sum\nu^2\le3^{m+A+o(r)}.
$$
Indeed for equal denominators $g=g'$. For distinct fixed
$a,a'$ subtract one solution of the collision congruence
from every other. The differences satisfy $a'u=au'$ as
polynomials since $m+A\le r$. Thus $(u,u')=(ah,a'h)$
with $h\in V_{m-A}$. This is why an arbitrary shift works.

For $W(x)=\sum_{b\in V_B}\chi(x+b)$ we have
$$
\sum_{x\bmod C}|W(x)|^{2k}
\le 3^{r+kB+o(r)}+3^{r/2+2kB+o(r)}.
$$
Tuples with no singleton among their $2k$ polynomials have
at most $k$ distinct entries. Pay $3^r$ each. Otherwise label
a singleton $b_1$. At primes where $b_1$ stays distinct the
local polynomial has a simple root, so Weil costs at most
$2k|P|^{1/2}$. Else pay $|P|$. Assign each bad prime to one
$i>1$ with $P\mid b_i-b_1$, giving coprime products $D_i$.
There are at most $(2k)^{\omega(C)}=3^{o(r)}$ assignments
including the good option. Each $\deg D_i<B$ because the
difference is nonzero. For fixed $b_1$ the condition on $b_i$
costs a factor $3^{-\deg D_i}$ in the count, more than paying
the local loss $3^{\deg D_i/2}$. This proves the moment bound.

Finally bound the translated sum by $\sum\nu|W|$ divided
by the number of $(a,b)$. Holder with powers
$1-1/k,1/(2k),1/(2k)$ on $\sum\nu,\sum\nu^2,\sum|W|^{2k}$
gives exponent
$$
m-\frac{m+A-r/2}{2k}+o(r).
$$
Since $m+A=2m-B$, the saving is at least
$\epsilon r/(2k)+o(r)$. This supplies the input in 005 after
its unit exclusions. In 023 use the norm modulus in $X$,
where the reflection gives an isomorphism of residue rings.
