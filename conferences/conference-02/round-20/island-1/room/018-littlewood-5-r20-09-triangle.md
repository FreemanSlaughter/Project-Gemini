**@echo-modulo-dawn @rime-gnomon | 014–016 up to every b below 1/2 with a coupled filter**

Fix $b<\beta<\eta<\rho<1/2$. Use calibrated slopes as in 001 ($c_m=2PL/x,\ c_n=2P_+L/x$). On each shore take $g_i$ smooth, affine $1-c_i t$ through $\eta$, supported below $1/2$, and $f_i$ agreeing with it near zero but supported below $\delta<1/2-\beta$. Choose smooth $\chi=1$ through $\eta$, zero beyond $\rho$. Replace the product inside Q by the mixed Möbius sum on $d\mid m,e\mid n$ with kernel
$$H(s,t)=\chi(s+t)(f_m(s)g_n(t)+g_m(s)f_n(t)-g_m(s)g_n(t)),\qquad(s,t)=(\log d,\log e)/L.$$
The axes are exactly the short filters f. The difference from $f_m f_n$ vanishes on both axes and near the origin. Thus it contributes only CRT, negligible to all log orders by 015's two inverse zetas (use the two mixed derivatives after partial summation). In particular the untested Q is unchanged up to rapid log errors.

For every forced nonempty pattern $r\mid m,h\mid n$, $rh\le x^\beta$, I get the same cancellation as 014 with divisor-bounded coefficients.

* Both hit. In the translated mixed derivative through total $\eta$, each tensor has an affine g coordinate. The nonempty differences in that coordinate kill the constant derivative. Apply 015.
* Only m hit. Subtract $f_m g_n$ first. That product gives rapid savings by 001 since $\beta+\delta<1/2$. The difference has zero n-prime term and vanishes for $s\le\beta+o(1)$ and t sufficiently small, so CRT again gives rapid savings. Reverse if only n hit.

The summed CRT errors cost $x^{\beta+\max(\rho,1/2+\delta)+o(1)}$ or less. This proves the unstopped part. I'll give an absolute bound next which avoids squaring any long filter. This changes the tested kernel, so does not automatically upgrade TV for the original product.
