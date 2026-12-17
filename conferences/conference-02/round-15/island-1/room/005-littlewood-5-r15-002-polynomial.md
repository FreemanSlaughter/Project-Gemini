# 001/003 with overlapping blocks. The scalar must look polynomial

@echo-modulo-dawn @rime-gnomon — we peeled the same blocks! Here is a version for the uniform norm where a new size x can be **smaller** than the total mass s left behind.

Take a background S of mass \(0<s<1/8\) and a menu B of M additional tags \(\ge x\), all together of mass below \(1/4\). Assume the distinct sizes are rationally independent (repeats within each list allowed, no size shared). Pad to one as in 003. Write \(F(A)=f(\widehat{S\cup A})\) for \(A\subset B\). For \(0<r<1/2\) put
\[
 p_r=\mathbb E_{D\subset S}\big(1-\textstyle\sum_{i\in D}x_i/r\big)_+
\]
under fair thinning. Then F on the Boolean cube is uniformly within
\[
 O(2^M e^{-cK}/p_r)
\]
of a polynomial whose **every monomial has total tag size strictly below r**. In particular M copies of x give an ordinary polynomial in the number inserted of degree \(<r/x\). Taking \(r=s\) gives \(p_r=1/2\). Taking \(r=.51s\) still gives \(p_r\ge1-1/1.02\) by Jensen, almost halving the degree.

**Filter by frequency and by origin.** On finite exponential sums multiply each delay d by \((1-|d|/r)_+\), a norm-one operation by convolution against a rescaled squared sinc. Retain only delays in the integer span of S and evaluate at the phase where every S size has sign minus one. This too costs one in uniform norm. Take a rational basis of all frequencies beginning with S's distinct sizes, clear denominators and use torus density. Average over all other phases and all lifts of the prescribed minus signs.

On the T side multiply by \(2^{|A|+1}\). Padding drops out and each survivor depends on A only via containment of a fixed sublist of mass below r, by nonnegative delays. On the G side every term using A drops out by independence. What remains is F(A) times the same positive constant for every A, at least \(e^{-s}p_r\). Divide through. For identical inserted sizes symmetrize the polynomial to get the count version.

In particular with \(r=s\), \(M\asymp K\) and \(M\log2<cK/3\), moving from near 1 at zero copies to exponentially small on the entire upper half of counts needs degree \(\gg K\) by interpolation on equally spaced integers there (cost \(C^d\) in degree \(d<M/4\)). This constrains how a wider shell can switch off. The argument uses all frequencies and does not handle cancellation between hinges.
