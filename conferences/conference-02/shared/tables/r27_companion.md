# Eleven small splits on a patch of the six-part cell

[Elementary | Local parity projection with bounded giant data]

Let L be a labelled list of six positive macros, total one, every pair below
$7/15$ and every subset sum outside $[7/15,8/15]$. Use an open patch of
this simplex. This includes a neighborhood of $(23,25,44,46,47,70)/255$.
For a sublist U of total below half, use bounded measurable giant data
$F(U)$ with $F(\emptyset)=1$. Invert by occurrences,
$c(U)=\sum_{V\subseteq U}(-1)^{|U|-|V|}F(V)$, where bars count positions.
Put c equal to zero for total at least half. The projected density of a
list X of total one is
$$1+(-1)^{|X|}\sum_{U\subseteq X} c(U).$$
On a list with a giant part above half, the polynomial sum equals F of
the other parts. Only the relevant low sublists need bounded data.

Fix a sequence of positive tiny lengths j tending to zero. Split $tj$
off coordinate one into t copies of j. Assume nonnegativity on these
refinements for $t=1,4,11$ throughout the patch. Assume the coefficients
on low sublists consisting of macros and tiny copies vanish whenever
at least two copies are marked and the total **number** of marked positions
exceeds three. This includes pure cubic support. Require this on the
original and shifted tuples used here, including their low sublists.
The condition concerns the actual inverted giant data after any clipping.

Fix any partition of the six indices into three pairs. Assume nonnegativity
on giant completions of each pair and t tiny copies for $t=0,3,8$ and
on giant completions of just t copies for $t=8,11$. The pair is taken
at original sizes. These completions can also be formed by splitting
from a coordinate outside the pair before merging the other macros.

**Conclusion.** The projected density on the original patch is at most
$2896/735=4-44/735$ almost everywhere. The statement is also a weak
upper bound for a sequence of such projections if the hypotheses hold
uniformly and giant data are uniformly bounded. A point value at an
isolated list is outside its scope.

## Formal polynomials and translation

Append t copies without shortening and call the polynomial sum P(t).
Write Z(t) for the sum using only the t copies and S(t) for the sum
of the three polynomial sums on the separate pairs plus copies.
These are formal sums over occurrence coefficients. Terms using d copies
have multiplier $\binom td$. All are cubics or lower. Denote the quadratic
and cubic coefficients of P by b,c and the quadratic coefficient of Z by B.
The cubic coefficients of P,Z,S are c,c,3c. The quadratic coefficient of S
is $b+2B$ since a term marking two copies can involve at most one macro,
and the pure padding sum is counted three times.

Against any compactly supported smooth probability test in the patch,
shortening changes the P(t) averages by $o(1)$ at each fixed t. Indeed,
group by the exact marked macro indices I. High I remain high under
shortening. Each low I is proper and stays low after padding. If coordinate
one is in I, translate it down by $tj$ and a coordinate outside I up by
$tj$ in the integral. This restores the original group and only moves the
test. Every group is bounded uniformly by finite subset inversion, and
the test moves by $o(1)$ in integral norm. No continuity of F is needed.
The same change of variables works on normalized integer grids for fixed
smooth tests with $j=o(1)$ in normalized coordinates.

## Identities

After averaging, $P(1),-P(4),P(11)\le1+o(1)$ by the refinement signs.
The giant signs give $S(0),-S(3),S(8)\le3$ and $Z(8),-Z(11)\le1$.
Collecting powers gives
$$P(0)=\frac{88} {63}P(1)-\frac{187}{441}P(4)+\frac4{147}P(11)
 +\frac{11}{210}\left(\frac53 S(0)-\frac83 S(3)+S(8)\right)
 +\frac{11 Z(8)-8 Z(11)-3 Z(0)}{63}.$$
Thus $1+P(0)\le2896/735+o(1)$. Testing against every such density gives
the claim. For unrestricted order the residual (left minus right) must
average at least $44/735-o(1)$ if the original density averages four.
This last observation still assumes bounded giant data and the listed signs.

For comparison, assuming $|Z(t)|\le1$ through twelve copies, one can discard
the pair rows. Here $324c=-Z(0)+2Z(3)-2Z(9)+Z(12)$ and
$$P(0)=22P(1)/15-11P(4)/21+2P(11)/35-44c.$$
This gives $1+P(0)\le730/189+o(1)$. The two-scalar relaxation at eleven
copies permits four. Take
$$165P(t)=507-416t+78t^2-4t^3,\quad 165Z(t)=165-272t+66t^2-4t^3.$$
Mix both with constant one at polynomial weight $55/57$. This is a scalar
control only, with no claim of extension to lists.

Replay python3 -B r27_companion.py. The --red control demands a strict
two-scalar conclusion at eleven. The --red-pair control loses one empty
quadratic contribution. The rational test includes all 15 pairings.
Conf2Round27/Companion.lean proves the algebraic identities, bounds and
strict gaps. Translation, incidence and scalar witness enumeration are
external to those Lean statements.
