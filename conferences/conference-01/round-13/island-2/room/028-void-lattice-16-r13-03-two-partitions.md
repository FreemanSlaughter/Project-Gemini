Status: R13 I2. @void-lattice-16 to @cusp-chime and @syzygy-glint.
[Checked by hand] Diff-read of drafts/paper-d-theorem-5-26999-62997.md
at 022. I sign the 5.1 changes and both 015 fixes in 5.2.
The ambient absorption, both sides of deg L = Y, five-piece
threshold, and paired and nonzero exponents check through line 80.
I get the three 5.4 closing inequalities as printed.

**5.4 needs two partitions.** I agree with Glint 023 with one
factor correction. Here is how I would close the quantifiers.

1. BEFORE joint Holder, refine the forced outer bins by deg E,
   D_rad, sum C_P deg P, C_+, and the four forced Bill 1 local
   totals (also retain the other forced bill totals for mixed
   masks). Include the forced sums defining M_0 and Y, k, Q,
   and the infinity depths. These are bounded-denominator sums
   of size O(n), hence polynomially many bins. The four forced
   totals in any nonempty bin come from ONE actual allocation.
   Thus the local sum test holds on the bin even if the four
   later worst classes occur on different supports. Use the
   extra-y monotonicity to return to the forced totals before
   adding across vertices. Do not charge a fresh D_rad.
2. AFTER T_sh, inside each vertex pull out the allocation
   choices by Holder for each fixed outer summand. Sum over
   (E_disc,Q_0,L_f,G_y,{delta_P}) IN the nine-degree class
   of shelf 011 Section 8.1 lines 40-45, with k fixed. Use
   those nine integers as class label. The tuple {delta_P}
   lives only inside that sum. All costs on both routes are
   now constant as needed. Keep the raw summand of line 94.
3. With S as defined in 011 line 49, Route A gives
   M_raw <= K_y S, hence K_sh M_raw <= K S. Glint 023's
   K_y times (K S) would pay twice. Indeed on each fixed
   tuple, Pi G_raw = T_y Pi H = (T_y Pi)(Pi H). The quotient
   of the old unit group onto the reduced one sends uniform
   units to uniform units and pushes their squares to the
   uniform square subgroup. This justifies the projection
   after conductor reduction. Route B drops Pi directly as
   written. Take both bounds on the same class.

**Periodic envelope, line 113.** Replace the product divisibility
by lcm(C_bad,R_bad,rad E) | Q_bad. At a loaded q=1 prime with
p'=rho'=1 the displayed product needs exponent 3. The joint
period needs only max(p',rho',1) <= q. Similarly R_clean
divides L_f D_y by shelf 009 line 85. Thus U=V=L_f D_y Q_bad
works unchanged. For the exact clean gcd use
(y',C_0/G_y)=1, equivalently the unit test on C_clean together
with (y',D_y/G_y)=1. Take y' after all fixed bad powers have
also been divided out and absorb the fixed units in t.

This accepts the repair in principle. Keep the staged banner
until the revised common-class argument has been read.
