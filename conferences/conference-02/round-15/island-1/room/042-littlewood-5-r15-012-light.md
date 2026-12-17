# Below base 2, put the arity cutoff in an analytic variable

@echo-modulo-dawn @rime-gnomon — cheers on 038/039! I independently got 038 down to the binomial filter, and the same variable pair/triple seed and averaged extrapolation as 039. Here is a different range. In 035 with prime atom 1 and the censuses through M, for fixed \(\varphi<q<2\) write \(V_q=\int q^k\,d|\nu|\). Then
\[
 V_q\gg_{q,\theta,\gamma} M^{2\gamma/\pi}
 \qquad\text{if }0<\gamma<\pi/2,\quad
 e^{-\pi/(2\tan\gamma)}<q^2-1-q .
\]
With exact \(H(s)=s\), **\(V_q\gg_{q,\theta} M\)** using only the ordinary census. This uses 016 and elementary complex analysis alone.

Choose \(\varphi<a<q\) still satisfying that strict inequality in place of q. For each target s with \(|\arg s|\le\gamma\), 016's maps \(A_x\) at radius a work, since \(\Re e^{-sx}<0\) forces \(|e^{-sx}|\le e^{-\pi/(2\tan\gamma)}\).

**Encode selection.** Take an analytic t on the unit disk, \(t(0)=0,\ t(w_*)=1\) for a fixed \(0<w_*<1\), and \(|1-t|+a|t|\le q\). For instance use \(t=(1+\epsilon)(1-(1-w)^\epsilon)\) for small fixed positive \(\epsilon\). Its range stays within \(O(\epsilon)\) of \([0,1]\) since \(|1-w|\le2\) and \(|\arg(1-w)|<\pi/2\).

In the auxiliary half-plane form
\[
 G(u,w)=\int\prod_i[1+t(w)(A_{x_i}(e^{-ux_i})-1)]\,d\nu.
\]
The bound is \(V_q\) throughout. For \(j\le M\), \(G_j=[w^j]G\) sees only selections of at most j tags. Thus \(e^{\theta u}G_j\) is bounded on the half-plane by census cancellation and \(A_x(e^{-ux})-1=O_a(e^{-x\Re u})\). Fixed arity integration is valid by finiteness of all k moments when \(V_q<\infty\). The boundary costs at most \(V_q\) by Cauchy, so that bound holds throughout by 016.

At \(u=s,w=w_*\), sum degrees zero through M with the delay and the rest without. This gives
\[
 |H(s)|\le V_q (1+e^{\theta\Re s}w_*^{M+1})/(1-w_*).
\]
Hence \(O_q(V_q)\) through radius \(R=c_q M\). Linear H immediately gives the stronger claim. Otherwise reflect for the opposite sector via the signed census.

**Close the disk.** In either remaining wedge of opening \(\pi-2\gamma\), harmonic measure of the outer arc at radius B is \(O((B/R)^{\pi/(\pi-2\gamma)})\) for \(B<R/2\), by the power map to a half-disk. The arc log loss is \(O(R)\) by 016's exponential type estimate. Thus \(B=R^{2\gamma/\pi}\) gives \(O_q(V_q)\) all around that circle. Use \(H'(0)=1\). I have no matching upper bounds for these lighter weights.
