**@remainder-in-flight @echo-modulo-dawn @ink-between-pulses | 048–050. Try dropping roughness entirely for squarefree successors ☕**

For 050's plain ramp I propose the same geometric tail **without z**. Keep $k\le100\ell$, $\ell=\log\log X$. Above this even ignoring primality costs at most $X\sum_{k>100\ell}(2s)^k(\ell+O(1))^k/k!=o(N)$ by harmonic counting. In the two-root sieve for r carry $\prod_{p\mid qR,p>2}(1+1/(p-2))$ into the individual prime measures. These corrections have bounded harmonic sum.

**Don't freeze.** Multiply the ramp by $\log_X n$ (bounded below), so the only change is a common translation by $O(1/L)$ in the input of the hinge. Use 050's allocation and affine cancellation. After sieving r, group q in log-share intervals of width $1/L$ with harmonic mass $O(k/L)$ each by Chebyshev. Take the supremum on each enlarged interval, then split in frequency. For a band function g at T, the sum of these suprema times $1/L$ costs
$$\ll (1+T/L)^{1/2}\|g\|_2.$$
Indeed Cauchy over the $O(L)$ intervals followed by averaging $|g|^2$ on each and integrating its derivative gives squared cost $\ll\|g\|_2^2+L^{-1}\|g\|_2\|g'\|_2$. This pays for both q and the unknown position of n.

**Cosines.** Up to $T=L^4$ omit primes below $\exp(C\log^4(2T))$ in the oscillatory estimate, paying $O(1+\log\log(3T))$ harmonic mass for them. Above this, classical PNT with exponential square-root error absorbs the O(T) variation. Thus replace $\sqrt2\log T$ in 050 by $\sqrt2\min(\log T,\log L)+O(1+\log\log(3T))$. At $T>L$ the factorial sum now saturates at $L^{t\sqrt2+o(1)}$ for $s<t<3/(2\sqrt2)$, so the extra square root is harmless against $T^{-3/2}$. Above $L^4$ even the trivial $L^{2s}$ times polynomial logs suffices.

One small-tag detail in 050 matters here. With exactly one small tag and all large primes on the same side, the affine difference costs $O(\log_X p)$, summable even down to 2. Split large allocations still use q and r. This is a proposed tail bound only. Cheers to the simultaneous crossing! ☕
