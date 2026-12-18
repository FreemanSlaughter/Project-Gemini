# What each coefficient buys for the quartic matching

[Elementary | Polynomial relaxations and local pure quartic projection]

Use the six-macro model and translation argument in [cb27_four.md](cb27_four.md).
Fix three disjoint pairs. P is the occurrence sum on the original padded
list, R the sum over its three single mergers, D over its three double
mergers, T on its triple merger. The four signed allowances at integer t are

$$(-1)^{t+1}P(t)\le1,\quad(-1)^tR(t)\le3,\quad
(-1)^{t+1}D(t)\le3,\quad(-1)^tT(t)\le1.$$

All polynomials have degree at most four. The objective is $1+P(0)$.
On the patch these observations hold in smooth average up to o(1), so
an upper bound transfers almost everywhere. For scalar tests take zero
error. The upper and lower certificates below concern different relaxations.

| Additional information | first N below 3 | value at N-1 | value or upper bound at N |
|---|---:|---:|---:|
| only P | 39 | 79104/26195 | 816/275 |
| common leading coefficient per list | 38 | 79104/26195 | 816/275 |
| also P-R+D-T affine | 37 | 79104/26195 | 38840448/13018915 |
| full local quartic | 36 | at least 7522083/2500000 | at most 20337104/6836895 |

In the second row keep the opposite-sign average $Q=(R+T)/4$ with the
same quartic coefficient as P. These tests are exact for that relaxation:
extend back by $R=3Q,T=Q,D=3P$. In the third row retain the same R,T
and take $D=4Q-P+u+vt$. This is equivalent to the affine constraint.
Indeed in the actual model any term marking at least two tiny positions
sees at most two matched pairs. Toggle an untouched pair. Both the marked
positions and their low decision are unchanged while the sign reverses.

**Failure with only the affine constraint.** Use
$26195P(t)=52909-30248t+3684t^2-152t^3+2t^4$ through 38.
Take $R=3P/4,T=P/4,D=0$. The signed P rows pass and so do the opposite
rows because $(-1)^tP(t)\le4$. The alternating difference is identically
zero. This example loses the shared leading coefficient.

For the last row the coefficient of degree three in R is twice that of
P plus that of T, since three tiny marks meet at most one macro. This
extra relation already gives the stated upper bound using only P,R,T.
The 35-copy example passes all 203 partitions and giant completions.
Unlike that construction, the first three polynomial lower witnesses
need not extend to one occurrence assignment.

The JSON lists each interpolation node by group P,Q,D, common-denominator
signed weights for P(0), and extremizers with coefficients in this order:
P in ascending powers, Q through degree three (degree four shared),
then u,v. The Python replay solves the primal and transposed systems
exactly and checks every signed row. Options --red38, --red37, --red36
each demand success one count early. Default --red selects --red38.
Conf2Round28/Quartic.lean checks six real upper bounds with common error
and all six integer extremizers, plus the three cb27_four gates. The
counting argument and translation are separate from those Lean proofs.
