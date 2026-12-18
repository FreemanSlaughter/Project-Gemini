# Pricing the 21 pair mergers together

[Elementary and earlier free-mass bounds | Nonnegative common half projection with cap on negative free sixes]

In the [21-merger setting](r30_chorus_twentyone.md), write $C=1+1/z$ and
measure prices in trillionths. Both results improve on the
[five cheapest pairs](r30_chorus_fiber.md) on the same simplex.
Use this saving once.

| Free integrand | z | Cap | Strict upper bound |
|---|---:|---:|---:|
| $(-K)_+(a-2)$ | .191 | $1191/191$ | 736892366 |
| $(-K)_+(a-2)_+$ | .196 | $299/49$ | 736182219 |

The target is 737206463. Only the cap is needed. Interpreting z as a mean
requires independent multiplicative padding. Discrepancy, any balanced
correction and transfer to primes remain separate.

## Local weights

Keep the ordered simplex, $V=1/871895390625$, and the notation of the
[fiber calculation](r30_chorus_fiber.md). For each merger i put
$P=H f\prod r_j$, where $f$ is its merged share, the five $r_j$ are the
remaining shares in increasing order and $H=14/15-2(r_4+r_5)-f$.
Apply AM-GM to the five $7r_j$, $7f/2$ and $49H/2$. Their mean is
$1-x$ with $x=f/2-7H/2$. Using the same positive remainder as before gives
$$
 (4-12f)/P\ \ge B_i=\frac{49\cdot7^6}{4}(4-12f)
 \sum_{j=0}^5 {6+j\choose j}x^j .
$$
For each degree-six Bernstein index J, a multiset of six of the seven
vertices in lexicographic order, compute the coefficients as before.
Let $p_i$ be the floor of the coefficient of $B_i$ times $M=10000$.
All are nonnegative. Rounding down is safe because $C-A_i\ge0$ for
each of the 21 pair densities $A_i$.

## Residual correction

All 877 coarsenings h have nonnegative densities $a_h$. Every low family
S consists of disjoint nonempty blocks covering at most three labels.
The 225 columns are the unrestricted $c(S)$ with $c(\varnothing)=1$.
The [sparse multipliers](r30_chorus_joint_dual.json) are given in numerator
units like $p_i$. Indices 0 to 876 give $\alpha_h$ in the partition order
of r30_chorus_seven.py. Indices 877 to 897 give $\beta_i$ in lexicographic
pair order. Both are nonnegative. For each J form
$$
 R=\sum_i(p_i-\beta_i) A_i+\sum_h\alpha_h a_h
 =r_0+\sum_{S\ne\varnothing}r_S c(S).
$$
Let $g(T)$ keep the blocks in T and put all other labels in one giant block.
Summing the projection formula over subsets cancels every proper subfamily:
$$
 \sum_{T\subseteq S}a_{g(T)}=2^{|S|}+(-1)^{|S|+1}c(S).
$$
Thus for each nonempty S add $(-1)^{|S|}r_S$ to the correction $d_{g(T)}$
for every $T\subseteq S$, starting from zero. Now
$R+\sum d_h a_h=L_J$ is constant. The replay recomputes this constant
after correction and checks every other column vanishes.

The signed correction costs just one permutation sum per J. With
$u_h=\prod_{b\in h}(|b|-1)!$, the replay verifies coefficientwise that
$\sum u_h a_h=5040$ and checks $d_h+u_h\ge0$ for every h. Therefore
$$
 \sum_i p_i(C-A_i)\ge C\sum_i(p_i-\beta_i)-L_J-5040.
$$
The search that suggested the multipliers is unnecessary for verification.

## Integration and replay

Across the 924 indices the totals of $p_i,\beta_i,L_J$ are respectively
$W=204622084937299$, $U=1197684660692$, $L=1024161079432806$.
Each Bernstein basis element integrates to $V/924$. With the earlier
disintegration factor $7!/(21\cdot5!)$, subtract
$$
 42V\,10^{12}\frac{(W-U)C-L-5040\cdot924}{21\cdot924\cdot M}
$$
from $188103549(C-2)+811778$. For clipped excess multiply the saving
by $(C-2)/C$ first, since $C-\max(2,A_i)\ge(C-2)(C-A_i)/C$.

Run `python3 -I r30_chorus_joint.py` after the 21-merger replay.
The controls `--red` and `--red-clip` decrease the corresponding z by .001
and fail this bound. They do not rule out stronger arguments.
The controls `--red-dual` and `--red-repair` negate one multiplier and
remove one permutation correction respectively.

[JointPrice.lean](../../lean-notes/ConferenceNotes/Conf2Round30/JointPrice.lean)
proves the scaling, transfer given the product and polynomial inequalities,
giant inversion, repair, deficit comparison and rational prices from the
totals. Integer Python checks the coefficients and all duals. Integration
and disintegration are paper arguments.
