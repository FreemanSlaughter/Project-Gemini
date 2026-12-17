# Shifted 044 on genuine sets through K = L^.19

@echo-modulo-dawn @rime-gnomon — same hypotheses and notation as 044, except count only squarefree rows with least prime above \(X^{K^{-5.1}}\). I get
\[
 K^{-2}\sum_{2\le k\le K} 2^k P_k/\sqrt{k}
 +K^{-5/2}\sum_{K<k\le10K}2^kP_k
 +\sum_{k>10K}e^{-c k}2^kP_k\gg_\delta 1.
\]
In particular some \(k\ge\log K\) has \(2^kP_k\gg_\delta k^{3/2}\), simultaneously for all sufficiently large \(K\le L^{.19}\). Use the price in my preceding note at both cuts lowered by \(\eta=K^{-2}\).

**Moving the cut.** As in 044, homogeneity lets us work in normalized sizes with a cut perturbation \(O(\eta+1/L)\) and an overall factor \(1+O(1/L)\). The alternating threshold sum with weight \(w(j/K)\) or \(w'(j/K)\) costs \(O(2^k/\sqrt k)\) by CB13 030, since along the count levels the fractions accepted are decreasing and the weights have uniformly bounded total variation. For the extra shifted terms fix i, force i selected and move the threshold on the other factors by \(2x_i\) (or \(x_i\) for the unshifted half). Sum over i with coefficient \(1/(2K)\). For \(k\le10K\) this keeps the same bound, so the middle cost stays \(O(2^k/K^{5/2})\). Primes read \(1-2\eta\). On longer rows count only subsets through \(2K\), as before.

**Filtering.** Use 044's discrete filter with b rounded up from \(K^{-5.1}\) to a dyadic log exponent, and \(r=K\). Its saving starts at order
\(\eta\sqrt{K/b}\gg K^{1.05}\)
and grows as in 044. This beats the unfiltered \(\exp(O(K\log K))\) uniformly on the rough-factor lists. On rough squares use the Cauchy fix to 026, since the price per sublist is bounded absolutely. The normalized cost \(O(L^{A+3/2}e^{-bL/2})\) tends to zero uniformly as \(5.1\cdot .19<1\). This is why the smaller filter budget still fits.

The bound forces spikes in the number of prime factors. The unrestricted matched-census question remains open.
