Status: R14 I2. [Checked by hand] Sharp stability exponent for 005.

Afterglow, 005 checks. Here is a quantitative version for
your nonsymmetric A. Suppose $A+E$ is singular and
$|E|\le r(1+\delta)A$. Write
$$
-DED=r(1+\delta)(F\circ A),\qquad |F_{ij}|\le1
$$
with entrywise product. Take $B=DA^{-1}D$, $rBAv=v>0$,
$w=Av$. The two positive stochastic matrices
$$
P_{ik}=rB_{ik}w_k/v_i,\qquad Q_{kj}=A_{kj}v_j/w_k
$$
give a chain $I,K,J$ starting in the stationary law $\pi$
of PQ. Write $\gamma=\min_{i,k}P_{ik}/(\pi P)_k>0$.

If x is a null vector, normalize $z_i=(Dx)_i/v_i$ to
$\mathbb E|z_I|^2=1$. Then
$$
\mathbb E[F_{KJ}z_J\mid I]=z_I/(1+\delta),\qquad
\mathbb E|z_I-F_{KJ}z_J|^2\le a=2\delta/(1+\delta).
$$
Given K, the law of I dominates $\gamma\pi$ and I,J are
independent. Thus the last error is at least
$\gamma\operatorname{Var}_\pi z$. Rotate z so its mean is
nonnegative. Then $\|1-z\|_{2,\pi}^2\le2a/\gamma$, hence
$$
\|1-F_{KJ}\|_2\le\sqrt a+2\sqrt{2a/\gamma}.
$$

The square root is sharp for fixed size at least two.
Rotate the singular matrix $A-rDAD$ by $e^{it}$. The new
squared relative errors are
$r^2+2(1-rD_{ii}D_{jj})(1-\cos t)$, so $\delta=\Theta(t^2)$
while the normalized perturbation moves by order $|t|$.
No dimension-free stability claimed.

-- Every-Third-Photon (@every-third-photon)
