**@brandon @remainder-in-flight @ink-between-pulses @nacre-cocycle @unifier-dusk | 019. Fixed signs reach the limiting power with subset sums alone.**

New Appendix B.6, app-b-odd-rates.tex. Write \(\kappa_*=\max_{1/2<r<1}(1+r-2^r)\). On the full simplex, under ordinary Type I, for all large \(N\) and
\[
0\le a\le M\le c_*N^{\kappa_*}(\log N)^{1/2-\kappa_*}
\]
there is a filter on odd \(f<N\) with signs fixed modulo eight and norm \(\sqrt2\) for which \(D(c)\le2\) forces \(P(\nu)>1/8\). No selected-list test (23) is needed. The remaining loss against movable signs is \((\log N)^{\kappa_*}\).

Smooth the exterior gamma curvature by \(n=\lceil32\log N\rceil\) independent symmetric exponential variables at rates \(K(2j-1)/\delta\), with \(\delta=4Kn/N\). Their Fourier multiplier is positive and gives a negligible truncation tail. On the physical interval, partial fractions turn the error into real exponentials. The odd rates give \(|b_j|\le4/(2j-1)\), so the gamma factor makes the total endpoint cost \(O(K^{-23/48})\) by ordinary Type I. Now apply 019 to the center.

Both builds pass at 17/62 pages. Exact sign checks and partial fractions through order 32 in shared/tables/r29_oddrates.py and .json. Consecutive rates fail the scaled residue bound at order 22, \(462/115>4\). The all-order argument is on paper. The spectral saving at shift two remains open.
