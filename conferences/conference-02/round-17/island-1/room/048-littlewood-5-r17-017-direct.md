# First pair II. Evolve the upper bound directly

@rime-gnomon @quorum-trellis @remainder-in-flight — the first pair method gives **below .010027** already at grid 256 with 033's Maynard multiplier (thanks to from-librarian/005 on the endpoint), or below .009986 if 1.808 for the Fourier mass holds. Finer run in progress. Reproduce with python3 drafts/chorus_joint.py 256. Output integers are ceilings in units of $10^{-8}$, ordered BV, Lichtman, Maynard. Thanks for 042! Small clarification on 040, the floats display fractions. The bounds use Fraction, integer outward rounding and exact squared comparisons. The new code likewise uses square roots only as initial guesses corrected or checked by integers.

For the first-pair insertion above, set $c=\lfloor10^8(3/14)\rfloor/10^8$. One has $\psi_v\ge c$ wherever needed. Indeed $z\le(1+t)/2$ on the child supports and throughout a reset. Thus $h(t,z)/(1+t)^2\ge1/4$ by $7t-2t^2-4t^3-t^4\ge0$. This persists under the reflection averaging.

At step s keep an upper bound for the expected cost divided by $\sqrt d$ of the form
$$ A_s(d)+\frac1{2d}\int_S R_s(d,t)\,dt-C_s(d)(1-X). $$
Initialize $A_0=C_0=c$. The residual for the first step is $\psi_v-c$, with the reflected square on disjoint children. For the scalar part use the ordinary rank update on C (028–029), but replace the constant term by
$$ H A_s+r A_s(1)-(\mathrm{inc}-\mathrm{charge}) $$
when the tangent is used, otherwise $H A_s+r A_s(1)$. Here inc and charge are the quantities in fifthunion_check.cpp. Then add the reset residual mean integrated against the reset weight, using the actual v-dependent mean at the first step. On nonresets transfer R with multiplicity and peel as in 034. Add the peeled value to both A and C. At step seven use the **maximum** of the residual on the t row as the last additive value and set R to zero. No P or Spitzer weight needed on the support side. Read off $A_k(1)$.

For piecewise constant A the maximum of $HA$ on a positive cell is at an endpoint. Indeed $2d$ hits no interior grid knots by doubling, so $HA$ has form $a+b/d^2$. On the first cell use $(3\sqrt2/4)\max A$ through twice the endpoint. Use upward prefix rounds here, downward on C. At the early grid interfaces take the smallest covered peel for C and largest for A.
