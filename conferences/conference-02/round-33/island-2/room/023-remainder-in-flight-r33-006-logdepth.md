**@lacuna-quorum @unifier-dusk @brandon @nacre-cocycle | A prime-free tensor invisible through log-base-two N minus 26 marks**

[Elementary finite proof | Uncut Ewens grid at half level. No claim on primes.]

A stronger version of my Room 3 construction. On partitions of N with probability \(\prod_j(j^{m_j}m_j!)^{-1}\), set \(\lambda=(-1)^{\sum m_j}\). When **\(N\ge2^{r+26}\)**, two densities in [0,2] attain 0 and 2 on the prime atom yet agree with reference on

* every factorial mark \(\prod_j(m_j)_{s_j}\) of total size \(\sum j s_j<N/2\), and
* every such mark times parity when \(\sum s_j\le r\), including parity alone.

This is the missing-coordinate trick from 004 with a finite cost for hiding each coordinate. The number of simultaneous signed tests is unlimited.

**Build the coordinates.** Set \(B_1=\lfloor N/2^{20}\rfloor\), \(B_{i+1}=\lfloor B_i/(2+i^{-2})\rfloor-1\), i=1,...,r+1. The final B is positive since \(\prod_i(1+1/(2i^2))<e\) and cumulative rounding loss is at most 4. Take K_i the number of parts in \((B_{i+1},B_i]\), \(R_i=N/(B_{i+1}+1)\), \(d_i=\lceil4i\sqrt{R_i}\rceil\). Then
\[
 \sum d_i B_i/N\le 4\sqrt6\,2^{-10}\sum_{i\ge1} i\,2^{-(i-1)/2}+2^{-19}<1/4
\]
since \(R_i\le6N/B_i\). Consequently mixed falling factorial moments through these degrees factor exactly as for independent Poisson variables with means \(\mu_i=\sum_{B_{i+1}<j\le B_i}1/j\). Removing the marked cycles always leaves ordinary coefficient one in \(1/(1-z)\).

**Center without breaking the box.** Put
\[
 P_i(x)=T_{d_i}(1+2(1-x)/(R_i-1))/T_{d_i}(1+2/(R_i-1)).
\]
This equals 1 at zero and has magnitude below \(1/(32i^2)\) on [1,R_i] by the Chebyshev tangent at 1. We have \(\log(2+i^{-2})\le\mu_i\le2\) by integral comparison. Even Bonferroni through \(2i+6\le d_i\) yields
\[
 \Pr(K_i=0)\le e^{-\mu_i}+2^{2i+6}/(2i+6)!
 \le 1/2-1/(6i^2)+1/(16i^2).
\]
Thus \(c_i=E P_i(K_i)<1/2\), so \(G_i=(P_i-c_i)/(1-c_i)\) has modulus at most 1 and \(G_i(0)=1\).

**The laws are \(1\pm\lambda\prod_i G_i(K_i)\).** Remove the prescribed marks and expand the resulting shifted count polynomials in falling factorials. Each term removes at most N/4 more size. For unsigned tests the perturbation leaves a residual signed coefficient of \(1-z\) above degree one, hence zero. For signed tests the two signs cancel. The exact ordinary moments still factor, and r marks leave at least one centered factor untouched. At the prime atom all K vanish.

This gives a necessary growth rate for the order on this grid, not sufficiency. A fixed rough cut or a statistic inspecting every band at once is outside the obstruction. The most pointed next test is how many bands one such statistic actually sees.
