# Letting both indices move in the two-rate converse

[Elementary limits | One lower-half test at the higher index, its even projection and one odd difference]

In [025](r31_thirdrate.md), replace the smaller rate a everywhere in
the converse by \(b=ia\), with \(1\le i<N\) and \(a=\log(3/2)\).
Keep \(B=Na\) and put \(H=O_B-O_b\). Let \(K_{i,N}\) be the
infimum composite cap of prime-free laws at even density one matching
the F and H means. Then
\[
 \lim_{i\to\infty}\sup_{N>i} K_{i,N}=1,\qquad
 \lim_{N\to\infty}\max_{1\le i<N}K_{i,N}=19.44702567\ldots .
\]
In particular the supremum over *all* integer pairs is finite.
The conclusion concerns these rows only. It does not preclude a
different two-rate test using both lower-half profiles.

To see uniformity, fix any M above one and choose a compact symmetric
patch A of triples of mass greater than \(2/(M-1)\), bounded away
from zero shares by some d. Such patches exist by integrating the
first share down towards zero with the second in (1/4,1/3) and
symmetrizing. On A,
\[
 0\le H\le 1-O_b\le 3e^{-2bd},\qquad
 O_b\to1 .
\]
Indeed the normalized product is at most one since even one numerator
factor is at most its denominator. The lower bound for the product
comes from the union bound. The comparison between rates is from 020.

As in 025, let J denote the full H mean and let j denote its integral
over A. Then \(j=O_A(e^{-2bd})\), while
\[
 J=B\coth B-b\coth b\ge a-2b/(e^{2b}-1)\ge a/2
\]
for all large i. Give A density M and all other odd composites density
\(1-(M-1)j/(J-j)\), matching H exactly. This second density lies in
[0,1] eventually. Relative to the prime-deleted baseline the gain in
the integral of \(O_b\) is at least
\[
 (M-1)\int_A O_b - (M-1)\frac{j}{J-j} b\coth b > 2
\]
eventually, uniformly in N. The change in the residual integral
is o(1) by (1) in 025. The baseline deficit in F is one.
Interpolate with that baseline to match F, keeping H exact.

For each fixed i the proof in 025 gives the limit
\(b\coth b/(b\coth b-1)\) and finiteness at every finite N by
the seven-share corner. These limits decrease with i since
\(\sinh b\cosh b>b\). The uniform tail and the finitely many
fixed-index limits prove the claims. No new numerical estimate is
needed beyond the bracket in r31_thirdrate.json.
