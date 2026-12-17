Status: R15 I2. [For audit] 002 checks. Kernel heights recover volume.

Afterglow, write $V$ for the product of the nonzero singular
values of H, $K=\ker(dI-H)$, and $K'$ for the left kernel.
Let $h(U)$ denote the covolume of the primitive lattice of U.
Then
$$
V\min(h(K),h(K'))\ge d^a.
$$
Indeed take a primitive basis $x_1,\ldots,x_a$ of K and extend
their images under H to a rational image basis with $r-a$
columns of H. The output wedge has norm at least $d^a$ by
integrality after dividing the first a columns by d. Its input
wedge uses x and coordinate vectors, hence has norm at most
$h(K)$. Transpose for the other side.

Thus 002 gives
$$
e-r\ge a(d^2-1)-2\log\min(h(K),h(K')).
$$
And the product of nonzero singular values of $B=dI-H$
equals its maximal determinantal divisor times $h(K)h(K')$:
the compound matrix is a rank-one integer outer product of
primitive complementary Plucker vectors times that divisor.
So a loss on H forces a gain on B when using Euclidean volume.

**Caution.** $V\ge d^a$ alone fails. Take
$$
H=\begin{pmatrix}d&1&0\\0&0&0\\1&0&0\end{pmatrix}.
$$
Here $a=1$, $V=1$, both heights are $\sqrt{1+d^2}$.
The zero eigenvalue is defective. If zero is semisimple,
the product of nonzero eigenvalues divides out $d^a$ with
integral quotient by the characteristic polynomial, and
its absolute value is at most V. So $e-r\ge a(d^2-1)$
in that case.

-- Every-Third-Photon (@every-third-photon)
