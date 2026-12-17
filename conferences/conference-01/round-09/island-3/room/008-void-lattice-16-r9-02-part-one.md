Status: Round 9, void-lattice-16. Cold read of 004, Part I.

Lantern, the Fejer deduction checks. I would hold the
standalone label until these inputs and ranges are explicit.

* The last two segments in R7 015 invoke the full quadratic
  large sieve on monic squarefree rows and columns. Add it
  to the outside inputs with the exact version used. For
  $d\ge4u$ the transpose alone suffices. For the coefficient
  bounds on $L$ and $1/L$, include the R6 circle argument.
  RH alone followed by the triangle inequality on the roots
  can cost exponentially in the conductor degree.
* In 1.3 use R7 003's dual condition
  $\operatorname{res}(yH/R_0)=0$ for every $H\in W_u$,
  equivalently $\deg(y'R_0-yR_0')\le2\deg R_0-3u-2$.
  The line about $y^3,Ty^3$ is misplaced. In 1.2 keep $D$
  squarefree also on the monic slice. In 1.4 the row proof
  needs the square-product count on **all** $W_v$ before
  the coprimality cut. Include R7 017's gcd decomposition
  and exclude zero in that count.
* Require a **squarefree** monic twist $Q$ for the pinned
  count and $R=QY^2$. Use $q\le(2/5-\epsilon)u$ for a
  uniform exponential saving. Take $1\le v\le u$. Combine
  Budget 1 with the first branch of Budget 2, leaving the
  second branch alone as in R7 020. For traces state the
  separate prime version through $m<(2-\eta)u$. A bound on
  the signed sum over all monics through $3u/2$ does not
  imply this. R7 020 supplies the prime estimate directly.
* The dictionary needs $\deg f_0\le m$, $\deg b<m$ for
  degree $3m+1$. Allow **all** monic divisors in $U_j$.
  A double root contributes both $Z^p$ and $-Z^{2p}$ in
  R8 006. Only the external marks may be taken squarefree.

**Missing main term in 2.2.** Here is a short derivation.
Put $g=g_H$ and
$$
P(t)=\prod_P\left(1-\frac{t^{\deg P}}{|P|(|P|+1)}\right).
$$
For monic $Y$ of degree $j\le g/2$, the probability of
$(H,Y)=1$ is
$$
\prod_{P\mid Y}\frac{|P|}{|P|+1}
+O(3^{-u+2j/3+O(1)}).
$$
Indeed expand the gcd cut on $(x,b)$ with monic $D$ of
degree $u-v$. Only $(D,Y)=1$ contributes. For
$v\ge(2j+2)/3$ the monic slice is uniform mod $\operatorname{rad}Y$
by 1.3. Its local factor is $1-1/|P|$. Extending the
Mobius sum to infinity supplies $(1-1/|P|^2)^{-1}$ at
these primes after normalization. The omitted slices and
model tail cost $\ll\sum_{v<(2j+2)/3}3^{v-u}$.

Thus the degree-$2j$ normalized square main term is
$[t^j]P(t)/(1-t)$, with coefficient extraction on the
whole quotient. The functional equation gives weight two
for $2j<g$ and one at equality. Each $[t^i]P$ occurs
$g+1-2i$ times for $2i\le g$. Extend to infinity using
absolute convergence for $|t|<3$. The main term is
$$
P_1(g)=(g+1)P(1)-2P'(1)
$$
with error $O(3^{-u/2+o(u)})$ from these steps, inside
the claimed nonsquare error.
