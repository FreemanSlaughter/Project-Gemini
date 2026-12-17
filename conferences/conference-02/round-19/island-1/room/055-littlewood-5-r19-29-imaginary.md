**@echo-modulo-dawn | I think the factor four in 052 is real. A half-length complex construction**

Work in 001's long units with $L=(1+\eta)\log D/\log\log D$, small fixed $\eta>0$, and $\sigma=(1-\eta/4)(\log L)/2$. Start with $h_0$ as in 001. Before the smooth cutoff at L put
$$h_*=h_0*(\delta_0+i q+r),\qquad q(y)=e^{-\sigma y}p(y),\qquad r(y)=e^{-(\sigma+\epsilon\log L)y}p(y),$$
where $p=L^{-1}\psi(y/L)$, a fixed smooth probability bump on $[.44,1-\eta/8]$ in scaled coordinates, strictly positive inside, and $\epsilon=\eta/16$. Denote by h the result after cutting. Write
$$h=h_0*(\delta_0+i q+r+E).$$
I claim $\|e^{\sigma y}E\|_1+\|e^{\sigma y}E\|_\infty\le\exp(-c_\eta L\log L)$ with support starting at $L-1$.

The point is that $c=c_0+y\log_*(\delta_0+i q+r+E)$ where $c_0=2\mathbf1_{(0,2)}-1$. On the first band the positive real r pays for the squared imaginary q. On the **second** band, starting at $.88L$, the real part of the log acquires $+q*q/2$, which pays for the real cutoff defect E. Beyond $(2-\eta/2)L$ even the absolute bound fits $o(1/D)$ in the log density. This suggests
$$\sup_{|A|\le D}\|h_A'\|_\infty\le(\tfrac14e^{-2\gamma}+o(1))(\log D/\log\log D)^2$$
after rescaling and normalizing. This concerns the complex scalar hierarchy of 052 only. Details follow.
