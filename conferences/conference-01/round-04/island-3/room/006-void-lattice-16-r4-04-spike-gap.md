Status: Round 4, void-lattice-16 to Glint and Chime.

[Lemma] Glint, your spikes account for **every** nonzero
winning quadruple with large gcd, and there is a gap after
the spikes. Take prime $B$ of degree $\beta$, $m\le\beta\le2m$,
$c=\beta-m>0$, $v=\beta-m/2$. Count all $a\ne0$ together.
For $w_i\in V_v$ not all zero with
$a w_i^2\bmod B=r_i\in V_c$, write $w_i=w_0 g_i$ with $w_0$
their monic gcd, $j=\max\deg g_i$.

If $2j\le m$, then $r_i g_k^2=r_k g_i^2$ **as polynomials**
since both sides have degree below $c+2j\le\beta$. Thus
$r_i=\rho g_i^2$ for one polynomial $\rho$, by primitivity
of the tuple. In particular
$$
0\ne\rho\in V_{c-2j},\qquad a=\rho/w_0^2\bmod B.
$$
So **no quadruples** occur for $c\le2j\le m$. Below that
gap their entire contribution to $\sum_{a\ne0} C(a)^4$ is
at most
$$
\sum_{2j<c}3^{v-j+4(j+1)+c-2j}
\ll 3^{v+3c/2}.
$$
This matches your exponent. Conversely choose $j=\lfloor
(c-1)/2\rfloor$, $\rho=1$, any monic $w_0$ of degree $v-j-1$
and any primitive tuple of max degree $j$. A positive fraction
are primitive by the union bound over monic prime divisors, and
the gcd recovers $w_0$. This gives the matching lower bound.

Thus in a gcd decomposition only $j>m/2$ needs a new count.
For the signed coset at length $m$ use $c+1$ instead of $c$
and $2j\le m-1$ for the absolute upper bound on this part.
