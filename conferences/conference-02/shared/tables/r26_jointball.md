# Every short length requires many distinct companions

Use the odd grids and notation of [r26_ball](r26_ball.md). Let
$a=1+\lambda P\ge0$ be a prime-free law, with arbitrary symmetric
occurrence coefficients on lists of total below half. Suppose
$C_{126}\ge-.86-o(1)$. There is no upper density hypothesis.

Fix any sequence $1\le j=o(n)$. Set
$$A=\lceil n/(60j)\rceil-1,\quad B=\lfloor\sqrt{n/3840}\rfloor-1,\quad
 h=\lceil\sqrt{n/(1500j)}\rceil,\quad r=\lceil(6/25)\sqrt B\rceil.$$
Let D be the first $64B$ lengths excluding j. Among nonzero coefficients
marking **at least h copies of j**, count distinct squarefree restrictions
to D of cardinality at least r. Eventually their number is at least
$$64^r>2^{.18 n^{1/4}}.$$
The restriction is the entire multiset on D. Counts for different j need
not be disjoint. This concerns the expanded polynomial, not its encoding.

## Avoidance and first moments

Otherwise on a subsequence sample B lengths uniformly without replacement
from D. A specified restriction of size at least r fits with probability
at most $64^{-r}$, so there is a sample avoiding them all. Use two blocks
of labelled slots, A copies of j and this B-sample. Their combined length
is below $n/30$ since $Aj<n/60$ and $B(64B+1)<n/60$ eventually.

Use independent Walsh balls of dimensions A and B and annihilation
orders h and r as in r26_ball. Their joint probability at empty has
$$\liminf p_0\ge(1-.8/5)(1-.8\cdot6/25)/4=2121/12500>1/5.91.$$
Indeed the central interval in each binomial has at most the order
plus one entries and the peak is at most $(.8+o(1))/\sqrt{\text{dimension}}$.
Write Z for the random padding and $z=s(Z)/n$. The mean slot counts
are $O(\sqrt A),O(\sqrt B)$ by the boundary formula, so $E z=o(1)$.

For every macro list T of lengths at least $n/30$, evaluate $P(T,Z)$
formally by occurrence subsets. Each contributing term uses fewer than h
slots in the first block or fewer than r in the second. Indeed the macro
lengths are outside D and distinct from j, so the contrary would give an
avoided restriction. Hence
$$E\lambda(Z)P(T,Z)=E z\lambda(Z)P(T,Z)=0.$$
The key is the spare degree. Multiplication by the linear function z
raises each block degree by at most one. Even if the other block is
unrestricted, independence lets us annihilate in the low block.

For $s(T)\le7n/15$ the remaining giant after padding exceeds half.
Its density is $1-X$ for $X=\lambda(T)\lambda(Z)P(T,Z)$. Use
$|X|\le2-X$ with both identities to obtain uniformly
$$E|P(T,Z)|\le2,\qquad E z|P(T,Z)|\le2E z.$$

## Translation without a uniform cap

On a free list L the formal padded density has mean one. To realize a
genuine list shorten the first labelled coordinate by $nz$ before
appending Z. In the ordinary negative free integral this costs $o(1)$.
Here are the details to handle a possibly large shift.

Group by exact marked macro index set S. High sets stay above half,
and each low S has total at most $7n/15$ and misses some coordinate.
For a low S containing the first coordinate, reindex by subtracting
$nz$ there and adding it on one coordinate outside S. At the new tuple
the same formal grouped term is used. On either weight support S still
has total at most $7n/15$ and parts at least $n/30$. Thus its absolute
value is bounded by the sum of $|P(T,Z)|$ over all index subsets of S
by inclusion-exclusion. If S misses the first coordinate no shift is needed.

For $z\le\delta$ the common local oscillation of the reciprocal test
including the low-S indicator has grid integral $O(\delta+1/n)$ by
piecewise smoothness and finitely many hyperplane boundaries. Integrate
the absolute grouped term in Z first using the bound 2 on each sublist.
For $z>\delta$ use a constant envelope on this compact simplex and
$E[1_{z>\delta}|P(T,Z)|]\le2E z/\delta$. First take the grid limit and
then $\delta\downarrow0$. All estimates involve boundedly many groups.

Nonnegativity of realized densities lets us keep just the empty padding.
The negative free charge is at most 5.91 times ordinary plus $o(1)$.
This rules out escape by [r26_labels](r26_labels.md). Finally the
fourth power of the binary rate is $(6\cdot6/25)^4/3840$, strictly
between $.18^4$ and $.19^4$.

Replay python3 r26_jointball.py. The --red arm substitutes 1/4 for
6/25 in the coarse peak estimate, while --red-moment removes the spare
degree. Both fail. The 153 single-block checks include the first moments.
