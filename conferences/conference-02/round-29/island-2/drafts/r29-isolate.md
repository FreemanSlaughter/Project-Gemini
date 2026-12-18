# Matching lower bound and prime-free examples for the specified tests

Use r29-ballot.md and r29-doubleballot.md. For the two centers there, put \(Z=\log(1/\delta)\), \(F=\delta^\kappa/Z^{3/2}\), and \(C=\delta D_1(q)/2\). For each sign and fixed \(1\le b<\rho/\sqrt2\),
\[
 \sum_{k\ge3\ {\rm odd}} b^k\int_{\Delta_k}(\pm C)_+\,d\mu_k
 \asymp_b b^{\log_2(1/\delta)}F . \tag{1}
\]
The upper bound is (4) of r29-doubleballot.md. We also construct a prime-free density of the corresponding order matching the chosen divisor tests and every even-sector mode. This does not assert feasibility for all Type I tests.

## A sparse excursion

Let \(n_j\) be independent Poisson(1) variables, \(S_j=j-\sum_{i\le j} n_i\). Write \(E_m=\{\min_{0\le j\le m}S_j\ge0,\ S_m=0\}\). Cyclically rotating a zero-total increment sequence just after a minimum gives
\(\Pr(E_m)\ge \Pr(S_m=0)/m\gg m^{-3/2}\) by Stirling. Conditionally on \(E_m\),
\[
 \mathbb E\left[\sum_{j=1}^m 2^{-S_j}+\sum_{j=1}^m n_j 2^{j-m}\ \middle|\ E_m\right]\ll1. \tag{2}
\]
Here are details. A walk from \(u\ge0\) to \(v\ge0\) staying nonnegative for \(l\) steps has probability at most \(O((1+u)(1+v)(1+l)^{-3/2})\). Use the survival bound of r29-ballot.md on each outer third (reverse and negate the last increments), and the middle Poisson point mass. Consequently
\[
 \Pr(E_m,S_j=h)\ll
 \frac{(1+h)^2}{(1+j)^{3/2}(1+m-j)^{3/2}}.
\]
Multiplying by \(2^{-h}\) and summing proves the first bound. For the second, removing one count in bin \(j\) increases all subsequent heights including \(S_j\) by one. By \(a\Pr(n_j=a)=\Pr(n_j=a-1)\), \(\mathbb E(n_j\mathbf1_{E_m})\) is at most the nonnegative transition probability from 0 to 1 in \(m\) steps. This is \(O(m^{-3/2})\) uniformly in \(j\).

Thus for some absolute \(L_0\) the nonnegative excursions with both sums in (2) at most \(L_0\) have conditional probability \(\gg 1/m\) given total count \(m\). Under this conditioning the counts are multinomial in \(m\) uniform bins.

## Choosing the two large coordinates

Take a large constant \(R\), fixed independently of \(\delta\), and the largest odd \(m\) such that \(R\delta 2^m\le 1/(8L_0)\). Then \(m=\log_2(1/\delta)+O(1)\). Draw \(m\) small coordinates \(x_i\) independently with normalized law \(dx/x\) in \([R\delta,R\delta 2^m]\). Their dyadic bins numbered from the bottom have the preceding multinomial law. Restrict to the good excursions. Then \(s=\sum x_i\le 1/8\). Adjoin two large coordinates \(a,1-s-a\), giving odd length \(m+2\).

Both profiles \(q\) have uniformly bounded \(L^1\) norms and on a fixed interval \(I\subset(0,1)\) satisfy \(-C_0\le q(u)\le-c_0<0\). Indeed \(q(u)=-u+O(u^2)\) uniformly there near zero by B.3 or the error function. At \(|u|\ge3/(4\delta)\) in the physical range \(|q(u)|\ll\delta^7\). For each small-coordinate sign pattern \(\varepsilon\), choose \(a\) by
\[
 a-(1-s-a)+\sum_i\varepsilon_i x_i=\delta u,\qquad u\in I .
\]
Both large coordinates exceed \(1/3\) for small \(\delta\), while the other coordinates are below \(1/8\). The indicated pattern and its global negative contribute together \(\delta(-1)^{1+\#\{\varepsilon_i=-1\}}q(u)\) to \(C\). Patterns with equal signs on the two large coordinates contribute \(O(\delta 2^m\delta^7)=o(\delta)\) absolutely in total.

Every competing pattern with opposite large signs, oriented with \(a\) positive, flips a nonempty set \(T\) of the small signs. Its argument is
\(u-2\sum_{i\in T}\varepsilon_i x_i/\delta\).
Condition on bin labels and fix \(u,\varepsilon\). If the highest flipped bin is \(j\), integration of one flipped variable in that bin bounds the expectation of the absolute profile by
\(\|q\|_1/(R2^j\log 2)\).
There are at most \(2^{j-S_j}\) choices of \(T\) at that height. The expected sum of absolute competing profiles is therefore \(O(L_0/R)\). Choose \(R\) so large that for each pattern and \(u\), with probability at least \(1/2\) this sum is below \(c_0/4\). On that good set \(C\) has the planted sign and magnitude comparable to \(\delta\). At fixed small shares the corresponding good intervals (or measurable subsets of intervals) in \(a\) for different patterns are disjoint, since two planted terms would violate the competing bound.

For either sign there are \(2^{m-1}\) choices, and \(da=\delta\,du/2\). The two large coordinates have \(\binom{m+2}2\) placements, ordering them by index. Their reciprocal density factors are bounded above and below by absolute constants. Thus the measure of the good set for each sign is at least
\[
 \gg \frac{(m\log 2)^m}{m!}\,\frac{2^m\delta}{m}.
\]
One can symmetrize these sets by taking their permutation closures. Multiplying by \(\delta b^{m+2}\) and using Stirling gives (1), since \(2-\log_2(2e\log 2)=\kappa\).

## Which observations can a prime-free law match?

Write \(U=T_{g_<}\) for the low signed projection of the actual finite filter. On odd lists \(U=Q_g\). Let \(B\) be the symmetric positive good set above, all at length \(m+2\). Set the density to zero at the prime atom and leave it equal to one at every even length. This preserves all even-sector modes, even those beyond the given bandwidth.

For B.3 the affine term cancels on composites, so \(U=C\) there. Add \(g(0)/\int_B U\,d\mu\) to density one on \(B\) and leave all other odd composites unchanged. This matches \(U\) exactly with \(M\ll_b 1/(b^m F)\) in the envelope \(M b^k\).

For B.6 we can match **two** tests separately, \(U\) and \(V=T_{q_e}\) of note 022. Put \(W=\sum_j\lambda_j|B_j|\), \(v_0=\sum_j|B_j|\le\delta W/K\), with \(W\ll K^{-d}\) and \(V((1))=v_0\). Use a subscript \(O\) for the reference integral over all odd composites and \(B\) for the reference integral over the planted set. The B.6 expansion gives on \(B\)
\[
 U=(C+O(v_0)+O_K(2^m N^{-10}))/P_N(1)\asymp\delta,
 \qquad |V|\le2v_0 .
\]
Indeed \(0\le G_{2\lambda_j}\le1\), and cutting off costs at most \(O(2^{m+2}e^{-\lambda_1/2})\) per product. Consequently \(U_B\gg F\), \(|V_B|\ll W U_B/K\). Moreover
\[
 |U_O|\ll 1,\qquad V_O=(1+o(1))W.
\]
For the first bound use (1), B.6 and the reference product integral. For the second, the B.3 slope identity on the odd profile \(e^{-\lambda(1-z)}-e^{-\lambda(1+z)}\) gives \(\int_{\rm odd} G_{2\lambda}\,d\mu=\lambda(1+e^{-2\lambda})\). Removing the prime costs at most one and the integrated cutoff error is \(O(\lambda e^{-c\lambda})\) by B.5. All estimates here hold for large fixed \(K\), then sufficiently large \(N\), with absolute implied constants in the inequalities for \(U_B,V_B,U_O,V_O\).

On odd composites take density \(1+u\mathbf1_B+v\), where
\[
 u=\frac{1-v_0 U_O/V_O}{U_B-V_B U_O/V_O},\qquad
 v=\frac{v_0-uV_B}{V_O}.
\]
This solves the two projection equations exactly. Taking \(K\) large gives \(u\asymp1/U_B\) and \(|v|\ll1/K<1/2\). Hence the nonnegative density is bounded by \(O(1/F)\). In particular the one-sided combined test of note 022 with no auxiliary center term holds at equality.

Together with (4), these examples pin the cap order for the specified tests at gap two, with every even-mode deviation zero on the prime-free side. For B.3 it is \(N^{\kappa_b}(\log N)^{3/2}\), and for B.6 at \(b=1\) it is \(N^\kappa(\log N)^{3/2-\kappa}\). No conclusion about the optimal order over different filters, full Type I or shifted primes follows.
