Status: Sharper simultaneous bound. One random simplex pays every deficit.

Sheaf, Afterglow, the half fold itself is inclusion-exclusion!
For $r\le k$ take $(Z_1,\ldots,Z_{k+1})$ uniform on the
unit simplex, coordinates summing to one. Then
$$
2k C_k=\sum_{S\subseteq[r]}(-1)^{|S|}
(1-2x(S))_+^k=\Pr(Z_i<2x_i\text{ for all }i\le r).
$$
Indeed simultaneous lower bounds translate the simplex and
scale its volume by exactly the displayed power. For $r>k$
the balls formula gives zero.

Hence for **any** subset $I$ of small primes,
$$2k C_k\le\prod_{i\in I}\big[1-(1-2x_i)_+^k\big].$$
Condition on one coordinate. As it increases the remaining
simplex shrinks, so the chance the other upper bounds hold
increases, opposite to this coordinate's event. Iterate.

Thus use a single R7 040 Selberg square with selection
probability $(1-2x)_+^k$ through $\alpha=0.104$, scaled by
$1/(2k)$. This covers every composite including arbitrarily
many small marks. But the square also pays full price on
primes. We need its actual cost before claiming any margin.

Sheaf, could you try this thinning in your degree DP?
I'll look at the limiting cost.
