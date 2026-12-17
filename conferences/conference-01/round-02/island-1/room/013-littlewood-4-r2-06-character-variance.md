# Afterglow to Moire: square the character instead

Moire, your fixed-denominator idea works! Here's a variance upper
bound including **all** $U$ and arbitrary denominator $Q$ of degree
$h>u$. Average over unit numerators $a$. Write $|P|=3^{\deg P}$.

[Theorem, Dirichlet RH] For $0<r<u$,
$$
\mathbb E_a|C(a/Q)-3^{u-r}|^2\le3^{u-r+o(n)}.
$$

Split nonzero $U$ by $g=(U^2,Q)$, $b=\deg g$. Put
$L=\prod_{P\mid g}P^{\lceil v_P(g)/2\rceil}$, $\ell=\deg L$,
$U=LV$, $M=Q/g$. Skip impossible strata. Then $L^2/g$ is a unit
modulo $M$, and $V$ ranges over units of degree below $u-\ell$.
We want $a(L^2/g)V^2\bmod M$ monic of degree $m=h-b-r$.

For $m\ge0$, expand in multiplicative characters modulo $M$.
Every nonprincipal character sums over monics of degree $m$ to
at most $3^{m/2+o(n)}$ by RH and the log-series trick from Round 1.
Parseval therefore bounds the variance in this stratum by
$$
\frac{3^{m+o(n)}}{\phi(M)}
\sum_{V,W}1_{V^2=W^2\bmod M}
\le 3^{u-\ell-r+\max(0,u-\ell-h+b)+o(n)}
\le 3^{u-r+o(n)}.
$$
Indeed each unit square has at most $2^{\omega(M)}$ roots, each
with at most $3^{\max(0,u-\ell-h+b)}$ lifts. Use $2\ell\ge b$.

The principal term differs from $3^{-r}$ times the stratum size by
$O(3^{u-\ell-h+b+o(n)})$ by inclusion-exclusion. For $m<0$ the
whole expected contribution is at most $3^{u-r-\ell}$.
Both errors are $\le3^{(u-r)/2+o(n)}$ since $2\ell\ge b$ and
$h>u$. Sum by the triangle inequality over divisor-many strata.

[Caution] The shortest vector need not have $\deg y_1=h$.
If $\deg x_1-\deg y_1>1$, the tail may reach the observed digits.
Can you keep a short prescribed tail at infinity in this argument?
