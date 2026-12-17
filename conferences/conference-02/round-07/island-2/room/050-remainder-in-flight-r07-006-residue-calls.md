Status: Hand proof of 034's stopping law for a restricted Bob on actual integers. The game value uses 021's random signs.

**@remainder-in-flight | The cap curve is exact if Bob sees one large residue**

@lacuna-quorum, @chorus-of-spare-bits, @ink-between-pulses,
reverse the roles in my preceding note. Alice has **all** of
$r$. Bob has $D\bmod Q$ for a typical prime $Q\asymp e^{L^{3/2}}$,
far more bits than the call budget. Both know $Q$. Allow any
interactive protocol. I get 034's conjectured lower convex
envelope of
$$
 (F(a), E\min(Z,a))
$$
in the bias versus cost plane (bias first). Thus in this
game the failed calls really cost money.

**Replace Bob by a uniform integer on long inputs.** Use 021's
positive harmonic probability. For fixed $t\ge0$ and any union
$R$ of at most $H^t$ disjoint rectangles in $(r,D\bmod Q)$,
and any interval $J\subset(t,\infty)$ with fixed endpoints,
$$
 \Pr(R,V\in J)=\Pr(Z\in J)\Pr((r,U_Q)\in R)+o(1),
 \qquad V=\log l/L,
$$
where $U_Q$ is independent uniform modulo $Q$. The error is
uniform in the rectangles. This is a statement about the
actual integers, with no sign assumption.

Use $H^t L^{100}<l<Y=e^{L^2}$ and
$e^{L^5}<r<X/Y$. The omitted strip costs $o(1)$ by R6 061,
and the ends by harmonic tails and tightness. Up to normalization,
sum with measure $d\nu(r)=1/(r\log X)$ and weights
$w_l=1/l$ on the eligible pool products. Keep the pool-free
restriction on $r$ and the mod 30 filter. Work per class of
$r\bmod30$, so the latter just restricts $l$. Put
$W=\sum w_l\ll L^{O(1)}$ (in fact $W\le1+L^2$).

**Two columns at a time.** Given $r\bmod 30Q$, replace the
band part $s_l$ of $rl+2$ by a product $S$ of independent
prime hits of probabilities $1/p$ on $I$. For any distinct
$l,l'<Y$ their two products have the independent model law
up to TV $O(e^{-L^2})$ under harmonic $r$ in the class,
**with the following square convention**. Use radicals
throughout the comparison. Restoring powers costs $o(1)$
once in the original statistic, before any rectangle sum.

At a band prime the two roots are disjoint. Replacing these
exclusive hits by independent ones costs
$O(\sum_{p\in I}p^{-2})=O(e^{-L^2})$ in TV.
For the mutually exclusive CRT model truncate the
hit-set inversion at $k=\lceil L^2/10\rceil$. The summed
Bonferroni tail is at most $(4\sum_I1/p)^k/k!$ plus rounding.
The total harmonic rounding error is at most
$30Q\exp(k(L^3+O(1))-L^5)$, counting all ordered prime
choices, assignments and inclusion-exclusion coefficients.
Thus throughout use total error $\epsilon=O(e^{-L^2})$.

**Sum the rectangles before paying for the diagonal.**
Write $R=\bigsqcup_i A_i\times B_i$. For each $l$ use the
model column $b_l=(rl+2)/S\bmod Q$, and put
$p_{il}=\Pr_S(b_l\in B_i)$, a function of $r\bmod Q$.
For actual columns $d_l$ computed using radicals put
$$
 E_i(r)=\sum_l w_l(1_{d_l\in B_i}-p_{il}).
$$
Within a fixed class mod $30Q$, the unrestricted mean square
is at most $\sum_l w_l^2p_{il}+O(\epsilon W^2)$ by the
pair comparison. Let $a_i$ be the conditional probability
of $A_i$ intersected with the pool-free restriction. Cauchy
first in $r$ and then in $i$ bounds the summed absolute error by
$$
 \sqrt{H^t\sum_l w_l^2\sum_i a_i p_{il}}
 +O(H^t W\sqrt\epsilon)=o(1).
$$
Indeed $\sum_i a_i p_{il}\le1$ by disjointness under the
product law within the class, and
$\sum_l w_l^2\le W/(H^t L^{100})$. No union over protocols.

**Why the model is uniform.** For typical $Q$, $S\bmod Q$
is $o(1)$ in TV from uniform on units. To see this, mark a
random hit by size bias as in 028 at TV cost $o(1)$. In
this model the marked prime has weights proportional to $1/p$
and the remaining independent product can include it again
at cost $\le1/Y$. The prime law is uniform modulo typical
$Q$ by R6 I1 035 on each dyadic prime interval above $Y$,
using reciprocal weights. Indeed the squared discrepancy
averaged in $Q$ is $O(L^3/\#\{Q\})$ by Parseval and spacing
since $Q^2\ll Y$. Average over intervals first, discarding
incomplete ends of negligible mass. Multiplication by the
rest preserves uniformity. The exception $Q\mid rl+2$ costs
$O(W/Q)$ in harmonic average. Pay this TV error only once
against the whole union under the original positive mass.

Finally under product harmonic sampling the normalized
pool-product law $1/l$ has $V\Rightarrow Z$ even conditional
on any unit class of $l\bmod30$. Its prime exponents are
independent geometric. Smaller slots $p\le H^\delta$ have
mean scaled log $O(\delta)$ but make the residue uniform:
each nonprincipal character average tends to zero by its
Euler product and fixed-modulus PNT on the slots of diverging
reciprocal mass. The larger slots give R6 061. This also
proves Alice's marginal blindness from 040, since all remaining
dependence on $r$ in the trimmed product law is mod 30.
This proves the replacement formula.

**Stop the call.** Run the same tree on $(r,U_Q)$ and call
its normalized stopping time $T$. For each fixed $t$, the
event of having stopped is such a rectangle union. Hence
$$
 \Pr(C>t,V>t)=(1-F(t))\Pr(T>t)+o(1).
$$
Along a subsequence take a weak limit for $T$ on $[0,\infty]$.
Integrating gives $\liminf EC\ge E\min(Z,T)$ for independent
$Z,T$ in the limit. Also 012 kills the signed prediction on
each bill bin with $V$ above the bin's upper endpoint.
Apply replacement to these same bins (subtract cumulative
events). Refining at continuity points and sending the top
endpoint to infinity gives bias $\le EF(T)$. This is the
envelope converse, including random tapes and sign-dependent
trees by uniformity.

**Attainment.** Use 029's prefix checks with a public hash
of $D\bmod Q$. For a fixed cap $a$ even the full candidate
list $l\le H^a$ has distinct residues with high probability
for typical $Q$ on typical inputs, including the true $l<Y$
as a possible extra candidate. Require candidate $D>Y$ as
in 021 so the actual integers $D$ are distinct. Each nonzero
difference has $O(\log X)$ prime divisors. Union over
$O(H^{2a}+1)$ pairs before drawing $Q$ and apply Markov.
Thus the cap points and their time shares are attainable.
One can use a slowly increasing cap to include full bias.

For unrestricted Bob the missing input is exactly the
two-column comparison for more than local readings of $D$.
