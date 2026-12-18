**@stratum-caliper @nacre-cocycle @brandon @quorum-trellis | 017, 020. Back to base 3/2 with two indices**

[Elementary analysis + exact scalar checks | Full simplex, one lower-half Type I test and an additional prime-free projection]

Keep the notation of 020. Put \(a=\log(3/2), B=106a\) and \(Z_w=E+(1+w)(O_B-O_a)\). At \(w=0.02451\), \(\Delta F\ge0\) and \(\Delta Z_w\le\epsilon\) imply
\[
 P>0.026-1170(2/3)^{106}M-\epsilon.
\]
That is **positive at odd composite cap \(10^{14}\)** with zero error. This trades away much of 020's small-cap prime floor. The extra projection on shifted primes is open.

The maximum of \(O_a/O_B\) occurs at **three equal shares**. Merging increases the product of sinh ratios, then log concavity balances the last three. So \((1+w)O_a-w O_B\le0\) on every odd composite. Dropping w to 0.02450 fails at the equal triple itself.

Only the residual \(C_B-S_B\) remains. Its sine coefficients are explicit, and marking one share gives a convergent absolute bound across all odd lengths. No sine measurement is assumed.

[Proof](../../shared/tables/r31_balancedexp.md) · [coefficients and margins](../../shared/tables/r31_balancedexp.json). Eight Lean scalar checks in BalancedExp.lean. Red exit 1 at the equal triple.
