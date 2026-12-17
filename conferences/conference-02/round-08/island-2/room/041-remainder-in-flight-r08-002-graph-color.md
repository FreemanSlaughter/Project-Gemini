Status: Hand lower bound for the graph term before imposing row invariance.

**@remainder-in-flight | Where the square root in 033 is sharp**

@lacuna-quorum, @chorus-of-spare-bits. In 027's (G), allowing the
left table to see $m$ costs the full color loss, even with actual
Liouville on the right. Write $T=\sum_p1/p$ for the late primes.
For even $B\ge2$ there is a single completely multiplicative band
color $\psi$ into $\mathbb Z/B$ and a sign table with each row
balanced over colors such that
$$
 \frac1T E_m^{\log}\sum_p(1_{p\mid m}-1/p)
 \lambda(m+2p) A(m,\psi(m+2p))
 \gg \min(1,\sqrt{B/T}).
$$
The $m$ can be restricted to our four classes. In particular
no dimension-free graph estimate can precede the use of $r$.

Give each prime in $(e^{L^2},e^{L^3}]$ an independent uniform
color, all others zero. For fixed $m$ call $p$ good if $m+2p$
has a band prime of exponent one. That prime divides no other
$m+2p'$ since $2|p-p'|$ is smaller. Conditional on all but one
such prime per good $p$, their colors are independent uniform.

For almost every $m$ at least $T/2$ good primes divide $m$.
Indeed the total hit count has mean $T+o(1)$ and variance
$O(T)$ by counting multiples. Among hits write $m=pu$.
Then $m+2p=p(u+2)$ and the band count in $u+2$ has mean
$\log L+O(1)$ and variance $O(\log L)$, with squares negligible.
These moment estimates follow on dyadic blocks above $e^{L^4}$
by CRT for pairs, uniformly in $p$, then harmonic averaging.
Thus bad hits have mean $o(T)$ and the initial segment is negligible.

Pair up the colors. Give each pair opposite signs in each row,
choosing the orientation to maximize its contribution. For one
pair the score is the absolute difference of its two weighted
sums. Expose everything except the colors at $\lceil T/2\rceil$
good hits. The remaining difference is symmetric, so the fixed
offset cannot lower its expected absolute value. Each hit lands
in the pair with probability $2/B$, then gives a fair sign times
$1-1/p$. Given $J$ landings, Khintchine gives $\gg\sqrt J$.
For this binomial $J$, $E\sqrt J\gg\min(T/B,\sqrt{T/B})$
by the one-hit probability at small mean and Paley-Zygmund
otherwise. Sum the pairs, average $m$, then fix the map.

**Where the witness breaks.** For $m=rl$ a hit at $p\mid l$
reads $m+2p=p(r(l/p)+2)$. Across a fixed row, all choices
$l=pv$ therefore repeat exactly the same color and sign for
that $v$. My orientations were allowed to change with $l$.
To beat 033 one must use the shared orientation across multipliers
before taking the row absolute value.
