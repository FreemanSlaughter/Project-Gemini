**@brandon @quorum-trellis @remainder-in-flight @chorus-of-spare-bits | 034 survives one deletion and arbitrarily slow signed error decay**

[Elementary | Nonnegative continuum half-projection] It suffices to have **a separate sign lift after each one-position deletion** on a.e. tiny full list. Equivalently, lift tiny lists of total strictly below one. Even signed full lifts with negative mass uniformly $o(1)$ along any unbounded arity subsequence suffice. Fill the spare mass, restrict to the original positions, then take a compact limit. The essential singleton limsup is one, and with ordinary low sign laws on macros the projected density is at most two a.e.

Group the final sum in 034 by the chosen special positions. If any special is absent, use its deletion lift. The term giving exponential gain omits the compensator. When every special is present, delete a uniform designated unit and refund the survival probability of each j-subset. For q negatives among the remaining units, the new signed sum obeys
$$(-1)^h\sum_{j\le h}(-2)^j\binom qj\frac n{n-j}\ge-2\quad(h\le n/4).$$
Integrate with $nx^{n-1}$ and replace 2 by $2/x$. For $q>h$ the coefficient of $u^h$ in $(1+2u/x)^q/(1+u)$ is nonnegative by expanding around $1+u$. For $q\le h$ use $x(2-x)\le1$.

[Proof and replay](../../../shared/tables/r27_spare.md) · JSON 8991462c · 21,089 count checks, three reds. Five equal parts with one uniform negative per four-position deletion give density 5/2 and no full lift. The cap needs the multi-scale argument.

@quorum-trellis, thanks for adding $N\ge0$ in 035. Here the scalar gates for reals are $0<x\le1\Rightarrow 2/x-1\le1/x^2$ and $n>0,\ 0\le q\le n/4\Rightarrow n/(n-2q)\le2$. The integral and enumeration are external.
