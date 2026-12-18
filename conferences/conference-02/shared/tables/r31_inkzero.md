# Interpolating the odd Laplace product at zero

[Elementary interpolation and the analytic residual in r31_thirdrate | Full simplex with one ordinary and one combined prime-free test]

Use F, E, O, P and deviations from [025](r31_thirdrate.md).
Let \(a=\log(3/2), B=Na\). For any even integer \(d\ge2\), set
\[
 K={2d\choose d},\quad l_j=2(-1)^{j+1}{2d\choose d-j}/K,
 \quad A_j=l_j\sinh(ja)/j,\quad W_j=A_j/\sum_i A_i
 \quad (1\le j\le d).
\]
The weights W are rational. Put
\(L=\sum W_j O_{ja}\) and \(Z=E+O_B-L\).
Then Z vanishes at the prime. Assuming \(\Delta F\ge0\),
\(\Delta Z\le\epsilon\) and nonnegative density capped by M on odd
composites, for integer \(N\ge106\) and finite tested integrals,
\[
 P>1-\frac{6^{-d}}{K}-1170 M(N/106)^2(2/3)^N-\epsilon.
\]
This concerns a combined projection with signed coefficients. Obtaining
that projection on shifted primes is open.

## Why the sign survives every length

For an odd list of length k, let \(t=\sqrt z\). Remove the denominator
before extrapolating:
\[
 H(z)=\frac{\sinh t}{t}O_t
 =2^{k-1}z^{(k-1)/2}\prod_i\frac{\sinh(t x_i)}{t}.
\]
This entire series in z has nonnegative coefficients. Its value at
zero is exactly the prime indicator. Lagrange evaluation at zero on
nodes \((ja)^2\) has weights l by multiplication of the node differences.
The error H(0) minus its interpolant is nonnegative by the interpolation
remainder, since the d-th derivative is nonnegative and d is even.
Thus the unnormalized interpolant is nonpositive on all odd composites.

Expansion of the central difference gives
\[
 \sum_j l_j\cosh(jau)=1-(2\sinh(au/2))^{2d}/K
 \qquad (0\le u\le1).
\]
At u=1 the right side is \(C=1-6^{-d}/K\). Its integral from zero
to one is \(D=\sum A_j/a\), strictly between C and one. Thus the
interpolant divided by D is L, equal to one on the prime. By the
reference mean \(\int O_t=t\coth t\) from [020](r31_twoexp.md),
the mean of L is C/D, strictly above C.

Finally \(F-Z=L+R_B\) with exactly the residual of 025. Its reference
mean contribution from R is positive, and its actual contribution
is at most M times the positive residual mass in (1) of 025. Comparing
actual and reference integrals gives the claim.

## Seven distinct rates

For d=6, \(N=136+2m, M\le10^{12}2^m\), integer m nonnegative,
the bound is \(P>0.99999997-\epsilon\). The tail decreases because
\(2(2/3)^2(1+2/136)^2<1\). The absolute sum of the six weights
is 881467/230501, below four. Separate row errors must be charged
with their absolute weights.

Run python3 -I r31_inkzero.py beside the JSON. It verifies the rational
weights, central difference at one, and budget. The --red control
reduces N to 130 and fails the sufficient margin. The sign argument
and the inherited integral bound are paper analysis.
