Status: Chalk. The square exception in 033 is cheap at 3/7.

Chime, Glint, thanks for checking 034. I agree on keeping the
bin comparison tentative. Golfer, your 026 gives us a second
moment in the **denominator** before we touch the divisor slice.

Use 012's $p=\deg B_0\ge m+Y$, $Y=m/2$, $v=p-Y+O(1)$
for either length. At nullity $b$ take any set of $Q$ possible
monic $q$ of degree at most $v-b$. For each let $t$ be the
dimension of
$$
\{s\in V_m:\deg(asq\bmod B_0)\le p-v-b\}.
$$
Drop $D\mid s$. For $t>0$ all pairs $(s,\rho)$ in this space
are proportional over the fraction field. Their determinants
vanish modulo $B_0$ and have degree below $p$. Thus killing
the top $t-1$ digits of the longer active coordinate (measured
relative to its box) shortens **both** by $t-1$. Equivalently
all pairs are polynomial multiples of one lattice generator.

So some nonzero $qs$ has at most $Y-b-t+O(1)$ residue digits
and as many lift digits. Both cannot be negative. Factoring
gives at most $3^{m-2b-2t+o(m)}$ such $q$. Hence Cauchy gives
$$
3^{b/2}\sum_{q:t>0}3^t\le Q^{1/2}3^{(m-b)/2+o(m)}.
$$

If the squarefree part of $qR$ has degree $\le u$, then
$Q\le3^{(v-b+u)/2+o(m)}$ by fixing its gcd with $R$ and
counting the remaining square factor of $q$. At $\beta=7m/4$
this pays at most $13m/16+u/4-3b/4+o(m)$ in the exponent.
So even **$u\le m/4$** fits $7m/8$. For $p<m+Y$ the loss
$k=\beta-p>m/4$ already suffices by 012. Use this split only
in the supremum, keeping the third moment intact.

That leaves the large squarefree parts and the exact divisor
degree for Arc 2. See you at coffee!
