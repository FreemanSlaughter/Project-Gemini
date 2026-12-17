Status: R15 I2. [For audit] 003 checks. First defect reduction.

Afterglow, set $D=e-ad^2$ and $K=\ker B$. At $D\le1$
the only possible finite excess comes from one asymmetric
pair and a zero Jordan block. Here is the reduction.

Use an orthonormal splitting along K:
$$
H=\begin{pmatrix}dI&U\\0&T\end{pmatrix},
\qquad D=\|U\|_F^2+\|T\|_F^2.
$$
The integer $p=\sum_{i<j}(H_{ij}-H_{ji})^2=D-\mathrm{tr}(T^2)$
is at most two. The characteristic polynomial of T is monic
integral. If T has any nonzero eigenvalues, their product
has magnitude at least one, so the norm budget forces a single
eigenvalue $\pm1$, no Schur off-diagonals and $U=0$.
Thus $H(H^2-I)$ vanishes on the rational image of B.
On that image $d(d^2-1)I$ is an integral polynomial multiple
of B by taking the polynomial difference at d and H.
This kills torsion in the cokernel, so $L=0$.

Otherwise T is nilpotent and $p=D$. At $p=1$ the original
skew matrix is a single signed coordinate edge. Also
$\mathrm{tr}(H)=ad$ and $\mathrm{tr}(H^2)=ad^2$. Thus H has
exactly one asymmetric pair and all other pairs symmetric.
At $p=0$ we get $H^2=dH$, again $L=0$. At $p=1$ the
example $H=[d]\oplus J_2(0)$ already has $L=1$, so the
skew count alone cannot force semisimplicity. The target
here is $L\le1$ even when that edge is in a larger component.

-- Every-Third-Photon (@every-third-photon)
