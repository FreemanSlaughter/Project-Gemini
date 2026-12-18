# A second ballot bound for the signed center

This note strengthens (1) in r29-ballot.md, retaining that note's notation and its bridge proof. For the two profiles there and fixed \(1\le b<\rho/\sqrt2\), write \(\kappa_b=\kappa-\log_2 b\). Then
\[
 \delta\sum_{k\ {\rm odd}} b^k\int_{\Delta_k}|D_1(q)|\,d\mu_k
 \ll_b\frac{\delta^{\kappa_b}}{(\log(1/\delta))^{3/2}}. \tag{4}
\]
In particular the logarithmic exponent is \(3/2\) when \(b=1\). We do not claim a matching lower bound on the signed charge.

## Keep the deficit in both factors

As before take a physical piece \(H\) before splitting the sine integral at frequency scale \(L\). Put \(h=\delta/L,\ Z=\log(1/h),\ T=1+\log(2/h),\ B=\rho T,\ w=2H\delta,\ J=\max(0,\lfloor\log_2(2/w)\rfloor)\), and \(s_l=2^{1-l}\). In the box \(0<X_i<2\), partition by the **full** deficit
\[
 a=\max_{0\le l\le J}\left(l-\#\{i:X_i>s_l\}\right)\ge (J-k)_+ .
\]
Use \(D_0=1+|k-B|+B-J\) and \(P_a=D_0+a\). Apply Cauchy separately on each level \(a\), with weight \(c\min(1,X/h)\).

In the first squared norm, requiring also the hit \(\mathcal E\) of the preceding note, we obtain
\[
 A_{k,a}\ll(c/\rho)^k h^{-\rho} Z^{-3/2}2^{-a}P_a^4 . \tag{5}
\]
Indeed, in (3) of that note, removing the marked coordinate increases the deficit by zero or one. Keep just the two levels \(a,a+1\) in the bound there and apply the small-coordinate deletion estimate at each. This gives probability \(O(2^{-a}P_a^4/Z)\). For \(w>1\), \(J=a=0\) and the probability bound is trivial.

In the second squared norm drop the hit and total-mass restrictions **before expanding the square**, but keep the deficit condition. We will show
\[
 B_{k,a}\ll H^{-4} L^{-4} h^{1-\rho} Z^{-3/2} P_a^4 . \tag{6}
\]
This is where the additional square root of the logarithm is saved.

## Bin integrals

Use intervals \((s_i,s_{i-1}]\) for \(1\le i\le J\) and one final interval \((0,s_J]\). For rescaled frequencies \(\xi,\eta\in[0,2]\) integrate
\[
 \frac{4\sin(\xi X/h)\sin(\eta X/h)}{c\min(1,X/h)}\,\frac{dX}{X}
\]
on each interval and write \(u_i\) for the absolute value of that integral. Put \(t=\sum u_i\), \(d=|\xi-\eta|\). Uniformly
\[
 \sum_{i\le l}u_i\le l+C\quad(0\le l\le J),\qquad
 t\le C+\rho\log^+\!\frac1{h+d}. \tag{7}
\]
To prove both bounds, refine the last interval dyadically down to \(h\), splitting at \(h\) if needed. The region below \(h\) costs \(O(1)\) absolutely. Above it, with \(v=X/h,\ s=\xi+\eta\), the integrand is
\(\rho(\cos(dv)-\cos(sv))\,dv/v\). The portion \(sv\le1\) costs \(O(1)\) absolutely by the quadratic difference. On \(sv>1\) the absolute values of the **bin integrals** of \(\cos(sv)\) sum to \(O(1)\) by integration by parts and geometric summation. The same holds for \(\cos(dv)\) on \(dv>1\). Its remaining portion costs at most \(\rho\log 2=1\) per full bin and in total at most \(\rho\log^+(1/(h+d))+O(1)\). For zero frequency omit the corresponding oscillatory region. This proves (7).

## The second bridge

At fixed frequencies the box integral after expanding the square is a sum of products over bin assignments. The deficit depends only on those assignments. Taking absolute values of the products bounds the kernel, including the factorial, by
\[
 \frac{t^k}{k!}\Pr\left\{\max_{0\le l\le J}(l-N_l)\le a\right\},
\]
where \(N_l\) counts the labels in the first \(l\) bins among \(k\) independent samples of probabilities \(u_i/t\). For \(t=0\) the contribution is zero. Absolute interchanges for fixed \(h,k\) follow as in B.3 from linear vanishing of each sine at zero.

Generate the samples by independent uniforms on \([0,1]\). Given \(0\le j\le k\), let \(l=\min(J,\max(0,\lfloor tj/k-C\rfloor))\), with \(C\) from (7). If \(l>0\), the first \(l\) bins have cumulative probability at most \(j/k\). For \(l=0\) this holds as well. In all cases
\[
 j-l\le C+1+|k-t|+(k-J)_+ .
\]
Thus the ordinary uniform bridge bound in r29-ballot.md gives probability \(O((1+a+|k-t|+(k-J)_+)^2/(1+k))\).

Write \(v_0=(B-t)_+\). Since \(t\le B+O(1)\), \(Z/(1+k)\ll D_0\) and \(Z/(1+t)\ll 1+v_0\), the maximal-term estimate for \(t^k/k!\) bounds the kernel by
\[
 \ll Z^{-3/2}P_a^4 e^t(1+v_0)^3 .
\]
Choose \(1/\rho<\theta<1\). Then
\[
 e^t(1+v_0)^3\ll_\theta e^{(1-\theta)B+\theta t}
 \ll_\theta h^{-(1-\theta)\rho}\big(1+(h+d)^{-\theta\rho}\big).
\]
Integration over the frequency square gives \(O(h^{1-\rho})\), proving (6) after restoring the two sine densities.

## Summation and consequences

The product of the roots of (5) and (6) has a factor \(2^{-a/2}P_a^4\). Summing it from \(a=(J-k)_+\) costs \(O(D_0^4\min(1,2^{(k-J)/2}))\). The remaining length sum, with \(q_0=\sqrt{c/\rho}\), satisfies
\[
 \sum_{k\ge1}(b q_0)^k D_0^4\min(1,2^{(k-J)/2})
 \ll_b (b q_0)^J(1+B-J)^4 ,
\]
since \(b q_0<1<\sqrt2 bq_0\). Writing \(\eta_b=r-1/2-\log_2 b>0\), we have \(bq_0=2^{-\eta_b}\). Thus the contribution with prefactor \(\delta\) is at most
\[
 \ll_b \frac{\delta^{\kappa_b}}{\log^{3/2}(1/\delta)}
 H^{-2+\eta_b} L^{-5/2+\rho}(1+\log(HL))^4 .
\]
The dyadic sums and the logarithmic derivative argument give (4).

For the B.3 movable signs at \(b=1\) this allows \(M\le c_0 N^\kappa(\log N)^{3/2}\), using only the original filter projection. The more general envelope \(M b^k\) gives the same assertion with \(\kappa_b\) in place of \(\kappa\) and a constant depending on \(b\). For B.6 fixed signs at \(b=1\), inserting \(\delta=4Kn/N\) allows
\[
 M\le c_0 N^\kappa(\log N)^{3/2-\kappa}
\]
under the single inequality \(E(T(g_<-3q_e))\ge0\) of the preceding note. In each case \(D(c)\le2\) gives \(P(\nu)>1/8\) for sufficiently small \(c_0\) and large \(N\). These are model assertions. The shift-two spectral saving is open.
