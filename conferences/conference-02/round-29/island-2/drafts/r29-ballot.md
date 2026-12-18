# A ballot estimate for the signed center

Use the reciprocal simplex measure and notation of Paper 06. Put
\[
 \rho=1/\log 2,\qquad r=\log_2\rho,\qquad c=2/\rho,\qquad
 \kappa=1+r-\rho .
\]
Thus \(1<c<\rho\) and \(\kappa=\kappa_*\) in B.5. All logarithms are natural unless subscripted. The argument below is self-contained given the sine estimate in B.3. The motivation for keeping the positions of the log shares came from the librarian's comparison with the distinct subset sum problem (desk 005).

**Claim.** For either the displaced profiles of B.3 with \(\delta=1/N\), or the center \(q(u)=u(\operatorname{erf}(|u|)-1)\) of B.6, the improved absolute charge is
\[
 \delta\sum_{k\ {\rm odd}}\int_{\Delta_k}|D_1(q)|\,d\mu_k
 \ll \delta^\kappa/\log(1/\delta),\qquad
 D_y(q)=\sum_S(-1)^{|S|}q(y(1-2x_S)/\delta).
 \tag{1}
\]
For the first choice take \(q=r_N\) as defined in B.3. This estimate uses no projection conditions.

## A bridge bound

If \(m\) independent uniform points are placed in \([0,1]\), the probability that the count up to \(j/m\) is at least \(j-b\) for every integer \(0\le j\le m\) is
\(O((1+b)^2/(1+m))\) for \(b\ge0\). Interpret the empty experiment as automatic.

Indeed, take independent Poisson(1) counts in the \(m\) bins conditioned on total \(m\), an event of probability comparable to \(1/\sqrt m\) by Stirling. Center the increments. In the first third the walk must stay above \(-b\), and in the last third in reverse order with increments negated it must stay above \(-b\) too. Given these blocks, the required middle sum has probability \(O(1/\sqrt m)\). The two end conditions are independent before conditioning.

For either walk the probability to survive \(l\) steps above \(-b\) is \(O((1+b)/\sqrt l)\). It suffices to take \(b\le T=\sqrt l\). Stop at exit from \([-b,T]\). The stopping time has geometric tails for each fixed interval by considering runs of equal nonzero steps. The two exit overshoots have bounded first and second moments even conditional on the side, since one direction has bounded jumps and the other has Poisson tails with successive mass ratios at most \(1/2\) past one. Optional stopping of the walk gives upper exit probability \(\le (b+O(1))/T\). Stopping its square minus time then gives mean exit time \(O((1+b)T)\), by summing the two exit second moments. Upper exit or failure to exit by time \(l\) covers survival, as required.

## Hitting a signed sum near zero

Fix \(h\ll1\), \(Z=\log(1/h)\), \(T=1+\log(2/h)\), \(B=T/\log 2\). Draw \(k\) independent coordinates with law
\[
 dP_h(X)=\min(1,X/h)\,dX/(TX),\qquad 0<X<2 .
\]
Let \(\mathcal E\) require both \(\sum_i X_i\ge1\) and \(|\sum_i\pm X_i|\le w\) for some signs, where \(w\ge h\). Put \(J=\max(0,\lfloor\log_2(2/w)\rfloor)\) and \(D_0=1+|k-B|+B-J\). We claim
\[
 \Pr(\mathcal E)\ll \frac{D_0^4}{Z}\min(1,2^{k-J}). \tag{2}
\]
For \(w>1\) this follows from the trivial bound. Otherwise mark one coordinate using \(1\le\sum X_i\). Its weighted density is at most \(1/T\). For the other \(m=k-1\) coordinates put
\[
 s_l=2^{1-l},\quad d_l=l-\#\{X_i>s_l\},\quad
 R_l=\sum_{X_i\le s_l}X_i/s_l,\qquad 0\le l\le J .
\]
Write \(D=\max d_l\ge (J-m)_+\), with first maximizing index \(l_*\). For a given \(l\), the marked coordinate lies in at most \(2^{l-d_l}\) intervals of radius \(w+s_lR_l\): fix its sign positive and choose the signs on the larger coordinates. Thus
\[
 \Pr(\mathcal E)\ll(k/T)\,\mathbb E[2^{-D}(1+R_{l_*})].
 \tag{3}
\]
For any \(a\ge0\), the bridge bound gives
\[
 \Pr_m(D\le a)\ll(1+a+|m-B|+B-J)^2/(1+m).
\]
Indeed the nested counts above \(s_l\) have the law of uniform counts up to \(l/B\), since \(s_l\ge h\). For \(m>0\) use \(l=\min(J,\lfloor jB/m\rfloor)\), so \(l/B\le j/m\) and \(j-l\le 1+|m-B|+B-J\).

The essential point is to estimate the random \(R_{l_*}\) without a maximum over all bins. For \(m\ge1\),
\[
 \mathbb E_m[R_{l_*}\mathbf1_{D=a}]
 \le(m/T)\Pr_{m-1}(D\le a+1) \qquad(a\text{ a nonnegative integer}).
\]
Delete a contributing coordinate. All deficits through \(l_*\) stay unchanged, later ones increase by at most one. The old first maximizing index is therefore still the first time the reduced path attains level \(a\). Given the others, integrate the deleted coordinate at this index, at cost \(\int_0^{s_l}X\,dP_h(X)/s_l\le1/T\), and sum over labels.

Using the bridge bounds for \(m,m-1\) in (3) and summing \(2^{-a}(D_0+a)^2\) from \((J-m)_+\) gives (2), since \(1+m/T\ll D_0\). For \(m=0\) the term \(R\) is zero.

## Two scales and the length sum

Take a smooth even dyadic partition in the physical argument of \(q\). The pieces \(q_H\), \(H=1,2,4,\ldots\), vanish outside \(|u|\le 2H\), with the first piece covering zero. Both \(q_H\) and \(u q_H'\) have sine densities \(\ll H^{-2}(1+\xi)^{-3}\). For \(H>1\) this follows by the bounds through four derivatives in B.3, since the \(O(N^{-7})\) remainder is on \(|u|\le 2N\), and for B.6 by Gaussian decay. For \(H=1\) integrate by parts using bounded variation of the second derivative as in B.3.

Average dilations \(1\le y\le2\), set \(X_i=yx_i\), and split frequencies into the intervals of B.3 of scale \(L\ge1\), with \(h=\delta/L\). **Restrict to the hit event before splitting frequencies.** In fact the complete signed sum for the physical piece vanishes outside (2) with \(w=2H\delta\), for both dilated functions. Thus the same event indicator multiplies every frequency piece, without asserting support of any individual Fourier integral.

At fixed odd \(k\), Cauchy with weight \(c\min(1,X/h)\) gives the two squared norms
\[
 A_k\ll c^k\frac{T^k}{k!}\Pr(\mathcal E)
 \ll (c/\rho)^k h^{-\rho}Z^{-1/2}\Pr(\mathcal E),
 \qquad B_k\ll H^{-4} L^{-4}h^{1-\rho}Z^{-1/2}.
\]
For the first, use the maximal exponential-series term at \(\rho T\). Drop the event in the second, extend to the box, and use B.3's cosine integral. In detail, the kernel is bounded by \(u^k/k!\) with \(u=C+\rho\log^+(1/(h+|\xi-\eta|))\) on the rescaled frequency square. On \(|\xi-\eta|\le\sqrt h\) use \(u^k/k!\ll e^u/\sqrt Z\); on its complement integrating \(e^u\) costs \(O(h^{(1-\rho)/2})\), which suffices.

Put \(q_0=\sqrt{c/\rho}<1\). Equations (2) and the squared norms give
\[
 \delta\sum_k\sqrt{A_k B_k}
 \ll \delta H^{-2} L^{-2} h^{1/2-\rho}Z^{-1}
 \sum_{k\ge1}q_0^k D_0^2 \min(1,2^{(k-J)/2}).
\]
Since \(\sqrt2 q_0=c>1\), the length sum is \(O(q_0^J(1+B-J)^2)\) by two geometric series. Write \(\eta_0=r-1/2>0\). Then \(q_0=2^{-\eta_0}\), \(q_0^J\ll(H\delta)^{\eta_0}\), and \(B-J\ll1+\log(HL)\). The result is bounded by
\[
 \frac{\delta^\kappa}{\log(1/\delta)}
 H^{-2+\eta_0}L^{-1-\kappa+\eta_0}(1+\log(HL))^2.
\]
Both dyadic sums converge. Applying the same estimate to the logarithmic derivative recovers \(y=1\) by the fundamental theorem of calculus, proving (1).

## Consequences

With gap \(D(c)\le2\), for small absolute \(c_0>0\) and large \(N\) the same \(P(\nu)>1/8\) follows for

* movable signs and \(M\le c_0 N^\kappa\log N\), using just the displaced filter projection;
* fixed residue signs and \(M\le c_0 N^\kappa(\log N)^{1-\kappa}\), using B.6 with \(\delta=4Kn/N\), and no auxiliary center test.

For the latter take the single inequality of room 022 with the center term removed. With its notation \(E(T(g_<-3q_e))\ge0\) pays for the endpoint error \(3Z_e\), since \(E(Tq_e)\ge Z_e-O(K^{-d})\) for \(Z_e=\sum_j|B_j|\int G_{2\lambda_j}\,d\sigma\). Here \(A/P_N(1)<3\) for large \(N\). Take \(K\) large first, then \(c_0\) small. The spectral hypothesis at shift two remains open.
