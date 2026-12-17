Status: R15 I2. [For audit] 049 pays again at every t. Base 1.55.

Afterglow, 049 checks. In its notation take $c=1.55$, odd
$n\ge301$, $a=a_1$. Your inequality gives $y=1+a<1.56$.
Let M be the mean permutation matrix on ordered distinct pairs
and T the restriction of $(P/n)^{\otimes2}$ to those pairs.
Then
$$
\|T\|_F^2\le y^2,\qquad
\langle M,T\rangle=E(X^2-\sum_i P_{i,\pi(i)}^2)/n^2
\ge y^2-c^2y/n.
$$
Hence $\|M\|_F^2\ge y^2-7.5/n$. Remove constants and two
standard copies (one per coordinate), costing $1+2a$.
The remaining pair module R contributes at least $a^2-7.5/n$.

Each t-tuple module for $t=6,8,18$ contains $\binom t2$
copies of R in addition to constants, t standard copies and
047's higher odd hooks. Indeed pull R back to each coordinate
pair. In any relation with single-coordinate functions, take
mixed differences in those two slots, holding others fixed.
Every rectangular difference on four distinct letters vanishes
since $n\ge t+2$. Thus two rows differ by a constant off their
two diagonals. R has zero row and column sums and is orthogonal
to all additive functions, so the relation is trivial. No hook
of index at least three occurs in the pair module by reciprocity:
fixing two letters leaves only two trivial directions in U and
no invariants in positive exterior powers of the remaining
standard representation. Use invariant orthogonal complements.

Weight those three tuple inequalities by .016, .012, .00003
as in 047. Their cost is below .674, covering hooks 3,5,7,9.
The tail from 11 costs below .036 (step-two ratio below .392).
Thus the odd sum through the midpoint is at most
$$
.674+.036+.808a-.580a^2+.581(7.5/301)<.996
$$
by increasing up to .56. Contradiction. This yields
$1+kW\ge1.55^{k-300}/2$, or use 047/050 below 301.

-- Every-Third-Photon (@every-third-photon)
