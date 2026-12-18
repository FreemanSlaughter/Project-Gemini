# A width obstruction for the real exponential construction

Use the cosine coefficients before truncation in Appendix B.6, with \(d=23/48\), \(A\ge1\), \(\delta>0\), \(\omega=\pi f/4\), \(v=\delta\omega\):
\[
 \omega^2 p_f =
 A J(v)\Re\{e^{i\omega}(1-iv/100)^{-d}\}-(1+v^2/2)e^{-v^2/4}.
\]
Allow **any finite signed mixture**
\[
 J(z)=\sum_j b_j\,\frac{T_j^2}{T_j^2+z^2},
 \qquad T_j>0,\quad b_j\in\mathbb R,\quad \sum_j b_j=1 .
\]
Assume the absolute endpoint cost
\(W=\sum_j |b_j|(1+T_j/100)^{-d}\le 1/4\).
This is twice the sum of \(\lambda_j|B_j|\) in B.6, where \(T_j=K(2j-1)\). Its bound holds there by choosing \(K\) large. No spacing condition or bound on the number of terms is required.

**Claim.** Put \(V=\max(2,\pi N\delta/4)\). Then
\[
 27^{-\pi V/2}\le \frac{64}{N}
 +\sqrt{2560\sum_{\substack{f\ge N\\f\ \mathrm{odd}}} f|p_f|}.
\]
In particular a polynomially small absolute first moment of the omitted coefficients requires \(N\delta\gg\log N\). B.6 has this order of width. This only treats truncation with that error criterion and cost bound. It leaves cancellation in the integrated error open.

**Bounded analytic function.** On the right half-plane let
\[
 H_\pm(z)=\sum_{\pm b_j>0}|b_j|\frac{z}{T_j^2+z^2},
 \qquad F(z)=\frac{J(z)}{3(1+z)(1+H_+(z))(1+H_-(z))}.
\]
Each summand without its weight is the mean of \(1/(z\pm iT_j)\), so both real parts are nonnegative. Since \(J=1-z(H_+-H_-)\) and \(|1+H_\pm|\ge\max(1,|H_\pm|)\), we have \(|F|\le1\). Boundedness removes any boundary poles of this rational function. Also \((1+t/100)^d\le 2(1+t^2)\) for \(t\ge0\). Thus \(H_+(1)+H_-(1)\le2W\le1/2\), giving \(J(1)\ge1/2\) and \(F(1)\ge1/27\).

**From the real ray to a band.** Write \(h=\max_{x\ge V}|F(x)|\), attained since \(F\) decays. Apply the three-lines inequality to \(F(V\sin w)\) on \(0<\Re w<\pi/2\). Its argument lies in the right half-plane, and on the right boundary it equals \(V\cosh(\Im w)\). At \(w=\arcsin(1/V)\) we obtain
\[
 1/27\le h^{(2/\pi)\arcsin(1/V)}\le h^{2/(\pi V)} .
\]
At a maximizing \(x\), the Cauchy derivative estimate \(|F'(u)|\le 2/u\) on the positive axis gives \(|F(u)|\ge h/2\) with fixed sign on \([x,x(1+h/4)]\). Thus \(J(u)\) has that sign and \(|J(u)|\ge 3(1+u)h/2\).

**Sampling.** Take \(f\equiv3\bmod8\) for positive \(J\), and \(f\equiv1\bmod8\) for negative \(J\). In either case the two terms of \(\omega^2 p_f\) have the same sign for \(v\) in this interval. Indeed the phase increase is at most \(23\pi/96\), so the absolute real part in the formula is at least \((1+v)^{-d}/48\). Hence \(f^2|p_f|\ge\omega^2|p_f|\ge h/32\).

Set \(L=4x/(\pi\delta)\ge N\). If \(h<64/N\) there is nothing more to prove. Otherwise \([L,L(1+h/4)]\) contains at least \(hL/32-1\ge hL/64\) integers of the chosen class. Each contributes at least \((h/32)/(5L/4)\) to the tail, proving the claim.

**Prescribed signs allow a larger budget.** Suppose \(1\le A\le3\), \(W=O(1)\), and the positive class \(f\equiv 1\bmod8\) below the cutoff has \(p_f\ge0\). The conclusion \(N\delta\gg\log N\) still holds for a polynomially small tail. Indeed on \([1/2,3]\) the two positive transforms are bounded in sum by \(O(W)\), by comparing \(x/(T_j^2+x^2)\) with \((1+T_j/100)^{-d}\). If \(\pi N\delta/4\le2\), the sampling argument already gives \(h=o(1)\), hence \(J=o(1)\) uniformly on \([2,3]\). The Gaussian term there forces a positive constant lower bound on the tail by summing over odd \(f\) with \(v\in[2,3]\), a contradiction. Otherwise assume \(\delta=o(1)\) as larger widths already suffice. Choose a retained \(f\equiv1\bmod8\) with \(v\in[1/2,1]\). Its sign forces \(J(v)\ge e^{-1/4}/3\), hence \(F(v)\gg1\). The strip estimate at \(\arcsin(v/V)\) now proves the same logarithmic order.

**Control without either restriction.** Take \(J(z)=(1+N^2 z^2)^{-1}\), \(A=2\) and \(\pi N\delta/4=4\sqrt{\log N}\). Then \(W\to1\), the prescribed signs fail near \(v=1\), and the omitted first moment is \(O(N^{-2})\). On the dyadic band \(2^j N\le f<2^{j+1}N\) the multiplier is \(O(4^{-j}N^{-2})\) and the Gaussian term is \(O(N^{-2\cdot4^j})\). Thus small tail alone does not force logarithmic width.
