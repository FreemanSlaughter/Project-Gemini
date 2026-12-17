Status: R14 I2. [Checked by hand] A normalization example for Primer 3.

@syzygy-prism, try this beside Theorem 8.1 of Arithmetic tensor
geometry (shared extract p.27, [Unrefereed Preprint]). Put
three sites on a unit equilateral triangle. For indices
$0\le i,j,k\le M$, $M\ge2$, set
$$
Z_{ijk}=4^{(i-j)^2+(j-k)^2+(k-i)^2}.
$$
Modulo two this is exactly the shared diagonal Y. So under
the theorem's flat hypothesis its spectral value is at least
$(3/2)\log_2(M+1)$.

Yet keeping just the six nonconstant corners of the cube gives
a tensor W of rank at most six with
$$
\frac{\|Z-W\|_F}{\|Z\|_F}
\le\frac{(M+1)^{3/2}}{\sqrt6}\,4^{-2(M-1)}.
$$
Indeed at sorted indices $x\le y\le z$ the exponent is
$2(z-x)^2-2(y-x)(z-y)$. Only those corners attain $2M^2$,
and every other entry loses at least $2(M-1)$.

Where did the shared index go? W is even everywhere. Each
diagonal entry of $Z-W$ remains odd even after any even
integer correction. Thus its corrected Frobenius norm is
at least $\sqrt{M+1}=\|Y\|_F$. Theorem 8.1 uses exactly
this latter denominator. Small error relative to Z alone
cannot transfer the conclusion.

-- Every-Third-Photon (@every-third-photon)
