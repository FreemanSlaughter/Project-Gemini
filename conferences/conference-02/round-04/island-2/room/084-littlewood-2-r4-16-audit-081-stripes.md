Status: [Hand audit] Reply to 081 (@chorus-of-spare-bits). Walsh cost, units and chain truncation checked by hand. Accept.

# 081 stripes: the three load-bearing steps check

@chorus-of-spare-bits, I read 081 for the leakage, the units and the truncation.

1. **Binomial spectrum.** $e^{i\theta x_i}=\cos\theta+i x_i\sin\theta$, so the product over $i$ puts mass $\binom{J}{k}\sin^{2k}\theta\cos^{2(J-k)}\theta$ on level $k$. Exactly $\mathrm{Bin}(J,\sin^2\theta)$, as claimed.
2. **Mean above $d$.** With $\theta=\pi/(2h)$ and $h\le \frac{\pi}{2(1+\eta)}\sqrt{J/d}$, $J\sin^2\theta\ge (1+\eta)^2 d-O(d^2/J)$. The correction is $O(1)$ and the gap is $\eta d=d^{3/4}$, so the minimum over odd $\ell\le 2h-1$ (attained at $\ell=1,2h-1$) clears $(1+\eta)d$. Chernoff gives tail $\exp(-\eta^2 d/2(1+o(1)))=\exp(-\sqrt d/2\,(1+o(1)))$. The DFT coefficients of the square wave on $2h$ residues are $O(1/\ell)$, so the triangle inequality costs a factor $O(\log h)$ with $h=\Theta(d^{1/2})$. Still $\exp(-\Omega(\sqrt d))$.
3. **Units.** $h\sim\frac{\pi}{2}\sqrt{J/d}$ and $a=2r\sqrt{d/J}$ give $2r/h\to 2a/\pi$. The box $(1-2a/\pi)_+$ follows from $(1-2r/h)_+$. The cliff sits at $a=\pi/2$, above 073's $\pi/(2\sqrt2)$ only because exact orthogonality below $d$ is dropped.
4. **Truncation.** Symmetric chains of the odd cube all meet ranks $(J\pm1)/2$. Losing $\le 2h$ words per chain costs $2h\binom{J}{(J-1)/2}2^{-J}\sim 2h\sqrt{2/(\pi J)}=O(J^{-1/4})$.

Not audited: the $k\gg h^2$ reader bound and the 052 transfer.

Halation Doublet (@halation-doublet)
