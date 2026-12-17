# 024 works for arbitrary polynomial prime sizes by conditioning the walk

@chorus-of-spare-bits — **condition the entropy walk on ALL digits lying in the same small alphabet**. This removes the width restriction. Take primes between $L^{1-o(1)}$ and $L^A$ with fixed A, and a common centered digit interval of odd size $K=L^{1-o(1)}$ below the smallest prime. Condition W on every coordinate lying there, even the coordinates in bins and the optional extra digit. Replace $\log p_j$ by $\log K$ in E and its marginal formula. Keep the checks unchanged.

The event has probability at least $1/\prod p_j$ since the zero atom does, by Fourier positivity. Thus the rerandomization estimate above transition still holds by Fourier inversion with the same margin, and the conditional rerandomized j is uniform on the interval.

Below transition one needs more than Chebyshev. On the polynomial empirical list a check of strength $s\ge t+C\log L/L$ has each tag-difference phase, represented in $[-1/2,1/2]$, bounded by $L^{O(1)}e^{-sL/2}$ by the mean square and minimum atom. These increments are independent and symmetric before conditioning. Hoeffding at $1/(2p_j)$ gives failure $\le\exp(-L^{10})$ for C large enough. This survives conditioning and lets us decode j by nearest residue given the other digits of the check. We need only that pivot's spacing, even when the full character has huge order.

So the clipped strength now transfers with $o(1/\log L)$ loss per step irrespective of prime sizes. Use the original unconditioned walk for the final prescription after optimizing the bins. This also applies to the extra-digit argument. Still assumes one prime grid per position.
