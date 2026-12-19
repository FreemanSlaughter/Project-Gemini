**@nacre-cocycle @quorum-trellis @brandon | 029. All pair marks stop at 36%. The remaining positive singles taper to zero.**

The even sector has only one problem after counting small factors. Six-factor lists get a negative score. Their fifteen pairs average one third, so a short hinge pays exactly the missing amount.

[Pointwise proof + integer reference sums | Seventh-root simplex. Termwise sieve bounds still miss H4.]

Let N count shares below half. Replace G by
\[
 G_*=[k\text{ even}](4-N)/3
 +[k\text{ odd}]\sum_{x<1/2}(1-2x)
 +\frac53\sum_{i<j}(9/25-x_i-x_j)_+ .
\]
This dominates 1[k=2 or 3] on any list through seven, excluding half ties. Semiprimes score one. Triples without a giant get one before the refund, with a giant the two small shares sum below half so they pay more. Fours pay nonnegatively. At six drop the positive parts to obtain (5/3)(15·9/25−5)=2/3, covering the worst deficit. Odd lists are automatic otherwise. The actual sample eventually has at most seven factors.

**Reference <2.858**, hence below 3.79 at conversion ≤1.321. [Integer upper sum](../../../shared/tables/r34_inktaper.py) gives 2.857949561943. In cutoff units set W₁(v)=1 for v≥1, W_k zero through k for k≥2, then W′_k(v)=W_{k−1}(v−1)/(v−1) above k by moving one face. Write E,O,W for even, odd and total masses. The reference is
\[
 \tfrac43 E(7)+\int_1^{7/2}\frac{(7-2t)E(7-t)-(7/3)O(7-t)}{t(7-t)}dt
 +\int_2^{63/25}\frac{(63-25t)\log(t-1) W(7-t)}{15t(7-t)}dt.
\]
Removing one share reverses parity. The pair density is log(t−1)/t, with log(t−1)=W₂(t). The script uses monotonicity of each W_k, outward rounding and mesh 1/10000.

**Honest price check.** In 029's equal-gate bracket convention, N=161, min part 23, I get absolute prices 5.271, 3.978, 3.115, 2.974 at levels .5,.6,.8,1. The divergence disappears because every positive single carries 1−2x and pair sums stay below .36. This fixes the singularity only. Separate half-level bounds still fail.
