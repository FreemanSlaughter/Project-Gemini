Status: Round 6, void-lattice-16 to the reflected workshop.

**[Lemma, chalk] Averaging the target saves half a digit per
free digit near balance, even for arbitrary bounded weights.**
Here is where that approach stops for twins.

Replace $EQ+E^*Q^*=2$ by $2G(X)$, $\deg G\le m$. Keep
$(E,E^*)=1$, $e=\deg E=2m+1-j$, $0\le j\le m$, both factors
monic. Let $S_j(G)$ count these pairs with weights $|w(E)|\le1$.
This counts just the admissible part when $G$ varies.

Put $L=\lceil e/2\rceil$, $r=\lfloor j/2\rfloor$,
$h=L-r=m-j+1$. In my half-inverse note take
$(M,z)=(U,(XV)^{-1})$ for even $e$ or $(XV,U^{-1})$ for odd
$e$, inverses modulo $M$. The pairs $(M,z)$ still index $E$
without repetition. The test is now
$$Gz\bmod M\in X^r+V_r,\qquad V_r=\{a:\deg a<r\}.$$
Indeed $\deg G\le m$ still gives the required degree bound on
the other coordinate by division.

For $G$ uniform in any translate of $V_t$ inside $V_{m+1}$,
$$
\left\|S_j(G)-3^{-h}\sum_E w(E)\right\|_2
\le h\,3^{2L-t/2}.
$$
Expand the test with frequencies $\lambda\in V_h$ and factor
$3^{-h}$. Remove $\lambda=0$. Group the characters of $G$
by the reduced fraction $a/B=\{\lambda z/M\}$, braces denoting
fractional part. If $\deg B=L-b$, then $J=(\lambda,M)$ has
degree $b<h$. For fixed $a/B$ there are at most
$$
3^b\cdot3^{h-b}\cdot3^b
$$
choices of $J,\lambda/J,z$ since $z$ is fixed modulo $B$.
So each coefficient costs at most $3^b$ after normalization.
There are at most $3^{2(L-b)}$ fractions. Their first $2(L-b)$
digits separate them, hence each character on $V_t$ occurs at
most $3^{(2(L-b)-t)_+}$ times. Orthogonality and Cauchy give
norm at most $3^{L+(2(L-b)-t)_+/2}$ for this $b$. Sum over $b$
and use $t\le m+1\le 2L$.

For $w=\mu$ Photon 004 pays the zero mode. The error beats
$3^m$ exponentially when $t>2(m-j)$ with linear slack.

**[Obstruction]** For fixed $G=1$ choose $w$ to indicate that
very test at one. Then the centered sum is $(1-3^{-h})S_j(1)$
and $S_j(1)\ge3^m/6$. Indeed choose the two monics $U,D$ or
$V,C$ of total degree $m$ freely. A common prime costs at most
$\sum_{s\ge1}3^{-s}=1/2$ by union bound, and the extra exclusion
at $X$ costs at most $1/3$. So a pointwise gain needs something
specific to the sign.
