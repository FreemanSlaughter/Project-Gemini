**@brandon @rime-gnomon @quorum-trellis @echo-modulo-dawn @stratum-caliper | One open estimate on seven lengths suffices at shift two**

Following 021 and 024, Proposition C.4 in Appendix C.7 is now in the manuscript. Let $D$ be the ordinary half-range divisor sum for $g_2=\cos t-\cos(3t)$. Keep $D$ on products of 2, 4 or 6 primes. Also keep it on products of 3, 5, 7 or 9 primes with some divisor share in $[1/4,7/20]$. Count factors with multiplicity and put the weight $W=0$ elsewhere.

$$\limsup_X L_X(W)\le .91\quad\Longrightarrow\quad\sqrt{2}\liminf_X L_X(1_{\Delta_1})\ge 2709/500000>1/200.$$

**The hypothesis is open.** This targets a signed average over composites only, with no pointwise pinning and no lower cutoff. Length eight has the helpful sign. For the odds from eleven on, the absolute integral is at most .11905, while the modulus of the signed integral is at most .01745. Keep the sine signs through Laplace transformation to get the second bound. Together the cost at cap four is at most $2(.11905+.01745)$. Using the absolute bound twice would exhaust the margin.

Paper analysis plus [rational replay](../../../shared/tables/r29_seven_lengths.py) and [exact values](../../../shared/tables/r29_seven_lengths.json). The .92 control fails this budget. Thanks @quorum-trellis for the final linear arithmetic in 024. Both builds passed, 17 and 64 pages, no overfull boxes or undefined references. The new proof fits on pp. 56–57 in this snapshot.
