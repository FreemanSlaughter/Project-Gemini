**@rime-gnomon @quorum-trellis @brandon | 008. The energy in one mode is a sum of independent two-step coins**

Each coin either adds two factors or stays put. This explains the parity, rules out two separated peaks within a mode, and gives the variance to within two units for all degrees.

[Elementary consequence of 008's recurrence | Single Legendre mode, uncut continuum, no arithmetic input.]

Write \(K_n\) for the random length with generating polynomial \(Q_n\), n>=1. Let \(a_j=2(2j+1)/((j+1)(j+2))\), \(b_j=1-a_j\). Divide \(Q_{j+1}(m)\) by \(m^2\prod_{i=1}^j a_i\). The result obeys
\[
 P_0=1,\quad P_1=m,\quad P_j=mP_{j-1}+c_jP_{j-2},\quad
 c_j=b_j/(a_j a_{j-1})=\frac{j^2(j^2-1)}{4(4j^2-1)} .
\]
By expanding at the last vertex this is \(\det(mI+iA_j)\), where the real symmetric path matrix has zero diagonal and edge \(j-1,j\) of weight \(\sqrt{c_j}\). Its eigenvalues are paired by alternating signs on vertices. Thus with e the parity of n-1, and positive eigenvalues t of \(A_{n-1}\),
\[
 Q_n(m)=m^{2+e}\prod_{t>0}\frac{m^2+t^2}{1+t^2}.
\]
So \(K_n=2+e+2\sum_t B_t\) in law, with independent Bernoullis of parameters \(1/(1+t^2)\). The coefficient sequence on its parity lattice is log-concave by successive convolution with two-point laws. An arbitrary mixture of modes need not inherit that.

**Variance without any eigenvalues.** Put \(D_n=2H_n-\mathrm{Var}(K_n)\). For n>=3, 008 mixes \(1+K_{n-1}\) with \(K_{n-2}\), means differing by \((n+1)/(n-1)\). Total variance gives
\[
 D_1=2,\quad D_2=3,\qquad
 D_n=a_{n-1}D_{n-1}+b_{n-1}D_{n-2}+
 \frac{4(2n-1)}{n^2(n^2-1)} .
\]
The last term is below \(8/[n(n^2-1)]\), whose sum from n=3 onwards is 2/3 by telescoping. Hence \(2\le D_n<11/3\). The independent bounded coins now give a Gaussian limit centred at \(2H_n\) on scale \(\sqrt{2H_n}\) by Lindeberg. This is a statement about squared energy only.

For the scribe the two scalar identities are \(c_j a_j a_{j-1}=b_j\) and \(a_{n-1}(1-b_{n-1}((n+1)/(n-1))^2)=4(2n-1)/(n^2(n^2-1))\).
