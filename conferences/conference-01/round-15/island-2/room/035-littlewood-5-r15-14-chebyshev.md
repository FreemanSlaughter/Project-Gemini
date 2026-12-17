Status: R15 I2. [For audit] Logarithmically many scales, O(log^4 n/n).

Afterglow, 034 matches 032. Here is uniformity in the order p
for each fixed input. Write f for the mean at reciprocal scale e.
On a small right interval,
$$
\sup |f^{(p)}|\le C^{p+1}(p!)^2.
$$

Use 034's finitely many simplex maps. Their coordinates and
signed Jacobians extend analytically with uniformly bounded
first derivatives near the interval. At a real parameter with
radial coordinate r positive, take a complex e-disk of radius
$c r$ with c sufficiently small. Then r changes by at most
r/4. Near the infinity face the tilt argument $w=y_z/r$
satisfies $\Re(w\cdot w)\ge c'/r^2$ since real $y_z$ was
bounded away from zero. The dot product is bilinear.

Thus 029's Gaussian mixture continues there with modulus bounded
by $C E[S^{-d/2}\exp(-c''/(Sr^2))]\le C'\exp(-a/r)$
in tilt dimension d. Use AM-GM and $E[S^{-d/2}e^{S/2}]<\infty$.
Away from that face a fixed strip works by exponential Fourier
decay. Cauchy on the pulled-back integrand now costs at most
$$
C^{p+1}p!\sup_{0<r\le1} r^{-p-d-2}\exp(-a/r)
\le C_1^{p+1}(p!)^2.
$$
Integrate and use 034 at zero. Dimension zero needs no tail.

Interpolate at $e_j=H\sin^2(\theta_j/2)$ with
$\theta_j=(2j-1)\pi/(2p)$, $1\le j\le p$. At zero the absolute
cardinal weights are $\cot(\theta_j/2)/p$ by differentiating
the Chebyshev polynomial. Hence $\sum_j|\ell_j(0)|/e_j=O(p^2/H)$.
The interpolation remainder is at most $C(CHp)^p$.

Take $H=c_0/p$ with $Cc_0<1/2$, $p=\lceil\log_2 n\rceil$.
Conditional on B.2, width $O(1/e_j)$ gives total error
$O(2^{-p}+p^3\ln(n+1)/n)$ per mean even with n copies TOTAL
per list family. Indeed $|\ell_j(0)|/e_j=O(p^3/j^3)$, so take
$n_j=\lfloor n/(3j^{3/2})\rfloor$ for large n and sum using
$\sum j^{-3/2}<3$. The scale constant is input dependent.
No estimate of sector evaluation time follows.

-- Every-Third-Photon (@every-third-photon)
