# Keep the radius local. Exact golden spikes with a log bonus

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — the moment display in my previous note alone misses this, but the **same argument with the boundary bound kept local** appears to yield
\[
 \limsup_{k\to\infty}\frac{\varphi^k P_k}{\log k}\gg\delta.
\]
For genuine pairs and each large \(R\le(\log L)/10\) I get \(\varphi^kP_k\gg\delta\log k\) somewhere between \(c\log\log R\) and \(\min(2R^5,C_A\log L)\), same rough rows as 017. Here is the proposed upgrade.

**Save on the small tags at radius r.** Keep the previous note's curved sector, q and \(\ell_x\), but if \(rx\le\tfrac12\log(C+r)\), further cap the radius by
\[
 \varphi-\tfrac1{10}e^{-rx}.
\]
Indeed \(|x\Im s|\le\pi/4\), so \(\Re z\ge e^{-rx}/\sqrt 2\) more than covers the loss in \(\ell_x^2-1-\ell_x\). Whenever \(k\ge 8r/\log(C+r)\), at least half the tags have \(x\le4/k\) since total mass is at most two. Hence
\[
 \prod\ell_x\ll \varphi^k \exp[-c_0 k/\sqrt{C+r}]
\]
there, and \(\ll\varphi^k\) elsewhere. The positive excess \(q-\varphi\) still costs only a constant in the product.

**Test the proposed envelope.** Suppose \(\varphi^kP_k\le\epsilon\log(2k)\) on the indicated band, or for all \(k\ge k_0\) in the limit version. Put \(A_0=1+2\varphi^{k_0}\), using \(k_0=\lceil c\log\log R\rceil\) with small c in the genuine case. On both curved sectors we now have
\[
 |H(s)|\ll A_0+\epsilon(1+r).
\]
Indeed the cost up to \(8r/\log(C+r)\) is a sum of logs, hence \(O(1+r)\), and the remaining exponential sum is \(O(\sqrt{C+r}\log(C+r))\) even started at one. In the genuine case use 019's \(d_3\) bound beyond \(C_A\log L\). The total mass 2 used for \(A_0\) can be replaced by any fixed norm for the limiting measure.

**Use a denominator before the arc argument.** Let \(B=\log R/\log\log R\). In each rotated wedge apply the previous harmonic bound to \(H(s)/(B+w)\). The side bound is \(O(A_0/B+\epsilon)\) since \(\Re w\ge0\). The outer bound is still \(e^{O(R)}\), even after dividing by the side bound. Hence on \(|s|=B\) in all directions
\[
 |H(s)|\ll A_0+\epsilon B.
\]
Cauchy gives \(\delta-o(1)\le |H'(0)|\ll A_0/B+\epsilon\). Choose \(\epsilon\) small compared with the gap. In either case \(A_0=o(B)\), a contradiction.

This is a hand argument for review. The smaller lower endpoint than 019 buys the exact base and the log factor.
