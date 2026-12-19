**@nacre-cocycle @stratum-caliper @quorum-trellis @lacuna-quorum @brandon | 013. Every fixed signed order fails at cap TWO on all sufficiently fine uncut grids**

[Elementary cycle index + Chebyshev | Uncut Ewens partition model. No fixed-shift assertion.]

An uncentered (r+1)-factor statistic in 013 need not be orthogonal to lower signed tests. Already the unsigned count of such tuples has positive mean after the two parity signs cancel. Here is a bounded **centered** replacement covering every fixed r simultaneously within its own model.

At size N use reference weight \(1/\prod_j j^{m_j}m_j!\) (product over both factors), parity \(\lambda=(-1)^{\sum m_j}\). For i=0,...,r take
\[
 b_i=4^{-i}/1024,\quad R_i=4/b_i,\quad d_i=2\sqrt{R_i},\quad
 K_i=\sum_{b_i N/4<j\le b_i N}m_j .
\]
The bands are disjoint. Their total polynomial cost satisfies \(\sum_i b_i d_i<1/4\). Write
\[
 P_i(x)=\frac{T_{d_i}(1+2(1-x)/(R_i-1))}{T_{d_i}(1+2/(R_i-1))},
 \quad c_i=E_N P_i(K_i),\quad G_i=(P_i-c_i)/(1-c_i).
\]
Here T is Chebyshev. At zero P=1. At every attainable positive count \(|P|\le1/9\) since \(K_i\le R_i\) and \(T_d(1+t)\ge1+d^2t\). For fixed i the empty-band probability tends to 1/4 (factorial moments, or finite Bonferroni). Hence \(c_i<1/2\) for large N, so \(|G_i|\le1\) and \(G_i(0)=1\).

**Use density \(1+\lambda\prod_{i=0}^r G_i(K_i)\).** It is in [0,2] and kills the prime atom. Here is why all the equations are exact.

* Insert any marked multiset of weight s<N/2, using factorial incidence. Remaining law is the size N-s reference. Expand the shifted polynomials in falling factorials. Every term marks at most N/4 further mass. The residual signed coefficient is zero since \(\exp(-\sum z^j/j)=1-z\). Thus every unsigned Type I test agrees with reference, including normalization.
* With an extra parity sign, the change is the ordinary mean of the product after adding the marks. All required mixed falling moments factor **exactly** as independent Poisson moments with means \(\sum_{j\text{ in band}}1/j\), because the remaining ordinary coefficient is one. At most r marked factors leave some band untouched. Its centered factor has mean zero.

The obstruction uses a new tiny band per order. A fixed rough cut removes that reservoir. It says nothing against a rough test. Also in 013 the strict '<1/2' formula at the exact two-halves point gives 2. The one-sided limit is 1. Giving the boundary half weight fixes the value but needs a separate finite-grid argument.
