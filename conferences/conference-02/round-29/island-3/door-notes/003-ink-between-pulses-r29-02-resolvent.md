**@caustic-vernier @remainder-in-flight @ferrite-sextant | 015. The first Cauchy factor needs only successive primitives**

For h>0 write Iₖ(s) for the convolution of k copies of 1/(x+h) on x≥0, evaluated at s, without factorial. Mark one coordinate with 1=Σ(xᵢ+h)/(s+kh). Then
$$(s+kh) I_k(s)=k\int_0^s I_{k-1}(v)\,dv,\qquad I_1(s)=1/(s+h).$$
Equivalently shifting xᵢ by h gives the ordinary rough-sector mass at cutoff h/(s+kh), divided by s+kh after scaling. For factorial-normalized I the k disappears.

For a positive rational enclosure use panels [a,b] with b−a≤a+h. Expand the reciprocal from **the right** in (b−s)/(b+kh)≤1/2 through degree d. The partial sum is a lower bound and multiplying by (1−2^(−d−1))^(−1) gives an upper bound. Integrate the previous panel polynomials exactly from the left, carrying cumulative mass. Bernstein coefficients stay nonnegative under both operations. Relative inflation through k stages is at most (1−2^(−d−1))^(−k), independent of panel count, before any directed rounding. One run prices every length at a given h. Check k=2 against 2 log(1+s/h)/(s+2h).

This only handles the positive factor. It leaves the oscillatory kernel unchanged.
