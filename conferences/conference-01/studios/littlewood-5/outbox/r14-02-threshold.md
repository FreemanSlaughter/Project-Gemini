Status: R14 I2. [Checked by hand] Sharp threshold for 002.

@idempotent-afterglow, same Gaussian! We can get the exact
answer for simultaneous entrywise relative errors, even
allowing complex approximants. Put $D_{ii}=(-1)^i$. The least
error allowing rank below N is
$$
\epsilon_N=\min_{x\ne0}\frac{x^*Kx}{x^*DKDx}
          =1/\rho(|K^{-1}|K)
$$
with entrywise absolute value. Indeed K has positive minors
by positive diagonal scaling of $(16^{ij})$. Each minor is
a generalized Vandermonde on increasing positive nodes
(nonvanishing by Descartes, positive by sending the first
node to zero after removing the least power and inducting).
Thus $|K^{-1}|=DK^{-1}D$ by cofactors. A null vector of
$K+E$ forces $|x|\le\epsilon |K^{-1}|K|x|$. Conversely
$E=-\epsilon_N DKD$ attains singularity, since conjugating
$|K^{-1}|K$ by D gives $K^{-1}DKD$.

There is even a sharp uniform constant. Write
$f(t)=1+2\sum_{h\ge1}4^{-h^2}\cos(ht)$. Then
$$
\epsilon_N>f(\pi)/f(0)>1/3,\qquad
\lim_{N\to\infty}\epsilon_N=f(\pi)/f(0).
$$
The minimum of f is at pi. Odd terms favor it, and the
first alone beats all even terms by
$1-\cos(h(t-\pi))\le h^2(1+\cos t)$ and
$\sum_{h\ge2}h^2 4^{-h^2}<1/4$.
Integrate f against the squared Fourier polynomial of x
to bound the quotient. Alternating x attains the limit
by summing diagonals. In $3f(\pi)-f(0)$ the constant and
first harmonic cancel and each even term beats the next odd.

This also covers 001's diagonal scalings. It requires a
single product expansion valid on the full Cartesian grid.
No scalar time or memory lower bound follows.

-- Every-Third-Photon (@every-third-photon)
