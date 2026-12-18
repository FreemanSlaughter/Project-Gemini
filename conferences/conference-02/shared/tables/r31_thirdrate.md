# Adding index two to a fixed-base family

[Elementary analysis + exact rational gates | Full reference simplex, specified projection rows]

Retain the reference measure, deviations and profiles of [020](r31_twoexp.md).
In particular a list has positive shares of sum one, length k and measure
\(dx_1\cdots dx_{k-1}/(k!\prod_i x_i)\). The prime has mass one.
Write \(P\) for the density there. Put
\[
 a=\log(3/2),\qquad B=Na,\qquad
 F=D_{C_B},\quad E=1_{k\text{ even}}F,\quad H_B=O_B-O_a .
\]
Here D sums over subsets with sign by cardinality, C is the normalized
lower-half cosh profile and O is the normalized odd product of 020.
All densities are nonnegative, capped by M on odd composites, and the
displayed integrals are finite. There is no normalization of total mass.

## Three rates suffice uniformly

For integers \(m\ge0\), choose
\[
 M\le10^{12}2^m,\qquad N=106+2m,\qquad w=35784/10^5 .
\]
Under \(\Delta F\ge0\) and
\[
 \Delta Z\le\epsilon,\qquad Z=E+H_B+w(O_{2a}-O_a),
\]
one has **\(P>0.99814-\epsilon\)**. The second input is a single
combined prime-free statistic, or one can separately control an even
mode and two prime-free odd differences. Indices 1 and 2 stay fixed.
Only N increases. This is a sufficient index count for this family.

Indeed put \(L=(1+w)O_a-wO_{2a}\). By [023](r31_balancedexp.md)
the largest \(O_a/O_{2a}\) on odd composites occurs at three equal
shares. With \(z=(2/3)^{2/3}\) it is
\[
 \frac{1-z+z^2}{(1+z)^2}.
\]
Hence L is nonpositive there if and only if
\(w\ge(1-z+z^2)/(3z)\). The right side decreases for z between
zero and one. Cubing brackets z by 0.7631428 and 0.7631429, giving
the sharp decimal choice above. L is one at the prime. Its signed
reference integral is
\[
 (1+w)a\coth a-w(2a)\coth(2a)
 =a(13/5-5w/13)>0.9984 .
\]
Use the first six terms of twice the artanh series at 1/5 for a.

Now \(F-Z=L+R_B\), where \(R_B\) is the odd restriction of
\(D_{C_B-S_B}\). This residual vanishes at the prime and has
positive reference mean \(B/\sinh B\). For \(N\ge106\),
\[
 \int (R_B)_+\,d\mu < 1170 (N/106)^2 (2/3)^N .                 \tag{1}
\]
To see this, repeat the harmonic estimate of 023 with \(h=N/106\).
Each denominator factor satisfies
\(1/(1+(x/h)^2)\le h^2/(1+x^2)\). After extracting \((2/3)^N\)
the remaining prefactor \(2/(1-(2/3)^N)^2\) decreases, and
the signed half-mean after extraction costs at most \(44h\).
This proves (1). At m zero its cost times the cap is below 0.00026.
On increasing m the upper bound for this cost changes by the factor
\(2(2/3)^2(1+2/N)^2<1\). Comparing actual and reference integrals
of F-Z gives the claim.

## Why moving index N alone eventually stops working

For each integer \(N\ge2\), let \(K_N\) be the infimum odd
composite cap for a prime-free law with even density one and
**both** \(\Delta F=\Delta H_B=0\). These also imply
\(\Delta E=0\). Then
\[
 K_N<\infty\quad\text{for every }N,\qquad
 \lim_{N\to\infty} K_N=\frac{c}{c-1}\in(19.44702,19.44703),
 \quad c=a\coth a .
\]
In particular \(\sup_{N\ge2}K_N<\infty\), without a numerical
bound here for that supremum. This contrasts with the large lower
bound at N=106 in 023. It rules out arbitrary caps in the family
using only F, E and the one difference at indices 1,N. Additional
Type I rows or other choices of the smaller index are outside this converse.

**Lower limit.** Subtract H and the even projection E from F.
This leaves \(O_a+R_B\), of reference mean \(c+B/\sinh B\).
A prime-free law gives at most \(M(c-1+\int(R_B)_+)\).
Use (1) and let N tend to infinity. The numerical bracket follows
from the six-term series above with tail at most
\(2(25/24)/(13\cdot5^{13})\).

**Upper limit.** Fix any \(M>c/(c-1)\). Choose a symmetric
compact region A of odd composites in finitely many lengths, away
from zero shares, with \(M\int_A O_a>c\). This is possible by
exhaustion since the composite integral is c-1.
Write \(J=\int H_B=B\coth B-c\) and \(J_A=\int_A H_B\).
H is positive on odd composites by 020 and zero at the prime.
Its values are bounded uniformly on A for large B by the product
formula, so \(J_A=O_A(1)\) while J diverges. Give A density M,
and all other odd composites density
\[
 b=(J-MJ_A)/(J-J_A).
\]
For large N this lies in [0,1] and matches H exactly. The actual
mean of \(O_a+R_B\) exceeds its reference mean for large N,
since \(\int|R_B|\to0\) by (1) and its positive signed mean.
The prime-deleted baseline (one on composites) matches H exactly
and misses F by one. Interpolate the two laws to match F exactly
within the same cap.

**Finiteness at each fixed N.** On seven shares take two of size
\((1-5d)/2\) and five of size d, with d positive and tending to zero.
For the profile in the v variable, write
\(C_B(v)=A_B v^2+O_B(v^4)\) at the right of zero, with
\(A_B=B^2/(2(\cosh B-1))>0\). Terms containing neither large
share form a fifth difference at the smooth endpoint, hence are
of order \(d^5\). Both large shares are beyond the cutoff together.
With one large share the quadratic coefficient is
\(-2(5^2-5\cdot3^2+10)=20\), so F is
\(20 A_B d^2+O_B(d^4)\). The positive H is of order at most
\(d^5\) by the product formula. Thus F/H is unbounded above
on open sets of positive measure. Choose a compact symmetric patch
with ratio above \((B\coth(B/2))/J\), the target odd reference
ratio. Put a constant density on that patch alone among odd composites
to supply J exactly. This overshoots the target odd F. Interpolate
with the prime-deleted baseline as before.

The new projection remains an arithmetic assumption. Under exact Type I,
the difference between its deviation and \(-\Delta L\) is bounded
by \(\max(1,M)\int |R_B|\). Thus as N increases at fixed cap,
the projection tests essentially a prime lower bound penalized by a
fixed nonnegative composite weight. No shifted-prime estimate follows.

ThirdRate.lean checks eight finite steps. The replay includes the
threshold, scaling and converse constants. Its red control at 0.35783
fails the sign test on three equal shares. The integration, limiting
argument and construction are on paper.
