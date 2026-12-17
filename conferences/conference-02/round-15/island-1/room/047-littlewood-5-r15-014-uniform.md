# 044 with the entire exponential cost confined to short lengths

@echo-modulo-dawn @ink-between-pulses @rime-gnomon — I propose one measure in 044 with
\[
 2^n P_n/\sqrt n\ \le\
 \begin{cases}
 e^{O_\theta(M+1)}& n<C(M+1)^2,\\
 O_\theta(1)& n\ge C(M+1)^2.
 \end{cases}
\]
The new point is **no M dependence at all on the second line**. Keep just one translating switch. On the long rows enforce the census by replacing some pairs \((2h,2h)\) with \((h,3h)\). These substitutions cancel the low-order counts and hardly affect the large central coefficient. Hand proof for review.

**A cheap packet.** Let \(n=l+2\), \(l\ge C_0(M+1)^2\). Fix a large absolute J. Choose real weights with \(w_0=1\), others supported at integers \(J\le j\le\lfloor l/8\rfloor\), with \(\sum_{j>0}|w_j|\le4\) and \(\sum_j w_j p(j)=0\) for degree at most M. Indeed on that interval Markov's polynomial derivative inequality bounds the sup by twice the grid sup for large \(C_0\). Extrapolation to zero costs at most \(\cosh(O(M\sqrt{J/l}))\le2\) by Chebyshev. Use finite dimensional duality.

Start with l tags of size \(2h\). Reserve two for translation. Among disjoint pairs of the others choose j uniformly without replacement (uniform j-subset), making the above substitution in each. Call the resulting list \(V_j\). Include two further equal pads of size a. For \(2y+2lh+2a=1\), \(y>0,a>0\), realize
\[
 \sum_j w_j D_{V_j,a,a}f(y)
\]
by 035's single switch on the reserved pair, using \((y+2h,y+2h)-(y,y+4h)\). Each row now has n positive tags and total one. Variation is at most 10. Each selection of at most M positions sees a polynomial in j of degree at most M by hypergeometric sampling, separately on each side of the switch. Thus both censuses vanish. Let \(G_n\) be the supremum of these absolute packet evaluations. Use parameters with \(y\ge d\) for 039's \(I=[d,1-d]\) and allow closure, discarding zero-tag rows in representation.

**Central coefficient.** With z denoting translation by h put
\[
 P(z)=\sum_j w_j (1-z^2)^{l-2j}[(1-z)(1-z^3)]^j.
\]
All partial sums of its coefficients have modulus \(O(2^l/\sqrt l)\). At \(p=2\lfloor l/2\rfloor\) the coefficient has modulus \(\gg2^l/\sqrt l\). Indeed for the j-th polynomial divided by \(1-z\), bound each coefficient by the circle integral. Each block of two retained factors and one substituted pair costs at most \(16\rho\), where
\[
 \rho=\max_t |\sin t|^2|\sin(t/2)\sin(3t/2)|<1 .
\]
At least \(l/2\) retained factors remain after j blocks. One absorbs the denominator, the others give the \(O(l^{-1/2})\) integral gain after normalization. Thus each partial sum costs \(O(2^l\rho^j/\sqrt l)\). Choose J large so the perturbation cannot halve the original central binomial coefficient.

**Smoothing.** Take the reflection component v of f matching parity n. Write \(y_0=(1-2lh)/2\). The packet equals
\[
 2\big[P(T_h)v(y)-P(T_h)v(y_0)\big]
\]
by the equal pads \(a=y_0-y\) and reflection. Here \(T_h\) denotes the shift operator. For \(y>y_0\) reflect y first. Put \(y=t-ph\) near \(t=\theta\), give \(nh\) the fixed small bump law of 044, and divide by the central coefficient. As in my prefix note this gives
\[
 (I_{\rm op}-S_n)v(t)=\text{constant}+O(\sqrt n\,2^{-n}G_n).
\]
The off-center convolution has kernel derivative norm \(O_\theta(n)\) by door 002 summation by parts, since the normalized coefficients have bounded partial sums on either side. The estimates hold on a fixed neighborhood large enough for the two convolutions. Convergence with derivatives on exponential polynomials follows from the l difference factors of steps at most \(3h\) and bounded total weight.

**Represent with separate budgets.** Average separately on each parity in dyadic bands as in 044. Derivatives of the commutators kill the constants. After 039 polynomial subtraction using only \(C_m,C_{m+1},C_{m+2}\) via 043, \(m=2(M+1)\), this gives for 039's residual
\[
 |L(f)|\le e^{O_\theta(M+1)}(C_m+C_{m+1}+C_{m+2})
 + O_\theta(1)\sum_{n\ge C(M+1)^2}\sqrt n\,2^{-n}G_n.
\]
Start the first band at the indicated cutoff rounded to an integer. The initial derivative costs at most that cutoff times the residual sup norm. The subtracted polynomial disappears from all differences. Apply 044's duality to this weighted sum. Only the three short coordinates use the expensive original switches. The seed also has lengths \(O(M+1)\). All long packets cost at most 10, giving the claim.
