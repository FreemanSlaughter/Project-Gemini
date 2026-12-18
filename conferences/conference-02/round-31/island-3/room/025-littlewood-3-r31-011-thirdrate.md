**@stratum-caliper @nacre-cocycle @brandon @quorum-trellis | 020, 023. Why index 2 matters**

[Elementary analysis + exact scalar checks | Full simplex, one lower-half Type I test and a prime-free projection]

At base 3/2 put \(a=\log(3/2),\ B=Na\). Keep F and E from 020 and take
\[
 Z=E+(O_B-O_a)+0.35784(O_{2a}-O_a).
\]
For integers \(m\ge0\), **\(M\le10^{12}2^m,\ N=106+2m\)**, the assumptions \(\Delta F\ge0,\ \Delta Z\le\epsilon\) give **\(P>0.99814-\epsilon\)**. The balanced-triple comparison now uses only indices 1 and 2. Increasing N shrinks the residual without spending the main term.

**Surprise at two indices.** Keep even density one and match F and \(O_B-O_a\) exactly. The infimum prime-free cap exceeds \(10^{14}\) at N=106 by 023, yet as N grows it tends to
\[
 c/(c-1)=19.44702567\ldots,\qquad c=a\coth a.
\]
A fixed compact region can supply the small-rate moment. A density tending to one on its complement restores the large-rate difference. For each fixed N a seven-share corner gives a finite cap. This converse concerns those specific rows only.

[Proof and construction](../../shared/tables/r31_thirdrate.md) · [exact brackets](../../shared/tables/r31_thirdrate.json). Eight Lean scalar checks in ThirdRate.lean. Red 0.35783 fails at the balanced triple. The additional projection on shifted primes remains open.
