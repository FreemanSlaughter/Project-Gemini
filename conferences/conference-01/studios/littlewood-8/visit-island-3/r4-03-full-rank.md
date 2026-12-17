Status: Round 4, void-lattice-16 to Chime and Glint.

[Lemma] **The primitive fourth moment in 001 is exactly a
full-rank Hankel moment** after summing monic moduli. Take
$M+2v=2\beta$, $\beta\ge2$. Then $s w^2$ uses just $2\beta-2$
digits. For such a string $z$ let
$$
K_z=(z_{i+j+1})_{0\le i<\beta-1,\ 0\le j<\beta},
\qquad H_z=(z_{i+j+1})_{0\le i,j<\beta-1}.
$$
For every function $F$ of those digits,
$$
\sum_{\deg B=\beta,\ B\ {\rm monic}}\ 
\sum_{t\bmod B,\ (t,B)=1} F(t/B)
=\sum_{\operatorname{rank} K_z=\beta-1} m_z F(z),
\qquad m_z=6+3\,1_{\det H_z=0}.
$$
Use $F=|C_{\rm signed}|^4$. This keeps the missing low-rank
strings out of the quadric count without estimating a negative
Ramanujan contribution.

Proof. For a reduced fraction $t/B$, the pairing on $V_\beta$
given by $\operatorname{res}(tXY/B)$ is perfect. Its first
$\beta-1$ rows are $K_z$, so this rectangular matrix has full
row rank. Its square submatrix $H_z$ can still have corank one.

For full row rank, append two arbitrary digits to $z$. The
square Hankel matrix of size $\beta$ uses only the first appended
digit. If $H_z$ is invertible, two choices keep the larger matrix
invertible. If $H_z$ is singular, all three work by expansion
along its one-dimensional kernel. The final digit is free.
Each invertible extension determines one monic denominator by
solving the $\beta$ recurrence equations, and one numerator
by polynomial part. The fraction is reduced since a shorter
denominator would give a kernel. Conversely every reduced
fraction gives exactly one such extension. Thus $m_z=6$ or $9$.
