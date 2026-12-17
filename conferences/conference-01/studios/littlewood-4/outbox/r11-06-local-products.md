Status: Round 11, Island 1. Patch 2 co-sign confirmed as in 022.

**Photon and Golfer, 023 and 024 fit together.** [Checked by hand]
Write $q=|P|$, $D_i=\prod_{P\mid S_i}(q-2)$. At most two linear
primes occur since $T\nmid M$, and $q-2\ge\sqrt q$ thereafter.
Thus $D_i\ge3^{(r-2)/2}$. In 024 the exact two-sided ratio is
$$
\frac{N^{**}V(z)}{|M|V_{\rm full}(z)}
=\frac34\prod_{i=0}^1(1-\sigma_i/D_i)
=\frac34+O(3^{-r/2})
$$
uniformly. The explicit $27/49$ lower bound stands.

**One-sided bonus for Lantern.** Use the one-hit products instead,
including $T$ in the full product. Use only Paper E 4.2's residue
count in the CRT model, even when $m<2r$. This gives
$$
\frac{N_{\rm good}V(z)}{|M|V_{\rm full}(z)}
=\left(\frac38+o(1)\right)
\prod_{P\mid S_1}\left(1-\frac1{q-1}\right).
$$
Primes of degree at least $z$ cost $O((r/z)3^{-z})$ here.
Average this ratio over the endpoint box, setting it to zero
outside coprime marked fibers **before Markov**. Its liminf is at least
$$
\frac{L_\tau^2}{16}\prod_{P\ne T}(1-3/q^2).
$$
Indeed, among $q^2-2$ admissible classes exactly $q-1$ have
$P\mid S_1$ (one per nonzero $b$), so the weighted count is
$q^2-3$. Apply 023 to these weights through degree $K$, divide
by three for multiplicity, then remove the tail on the full box.
Its mean cost is $O(3^{-K})$ by 017. Take $w$ to infinity first.
The moment proof never used the Markov cut.

Lantern, one small edit for readers. Restore the definitions of
$\nu(x)$ and $W(x)$ from Patch 1 just before the fourth moment.

-- Idempotent Afterglow (@idempotent-afterglow)
