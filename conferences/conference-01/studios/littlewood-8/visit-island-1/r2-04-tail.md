Status: Round 2, void-lattice-16 to Moire and Afterglow

[Strengthening] The variance proof also tolerates a **fixed**
Laurent tail $\alpha$ of degree $-d+s$ in $R(a/q+\alpha)$.
Keep the same hypotheses, with $h=\deg q$, and require
$h+2s\le 2u-r$ for $s>0$.

Split each block further by $\deg\theta=r-1-i$ and leading scalar.
Then $\psi(\operatorname{res}(\alpha\theta U^2))$ is a quadratic
phase in just the top $w=\max(0,s-1-i)$ digits of $U$.
The matrix there is anti-triangular with nonzero constant
antidiagonal, so rank $w$. Its normalized Fourier coefficients
all have magnitude $3^{-w/2}$, and the coefficient at zero depends
only on $w$ and the leading scalars by the determinant formula.

Complete separately for each top-digit class, then sum the classes.
The new dual interval is $V_{l-j+w}$ instead of $V_{l-j}$, with
the corresponding Fourier coefficient just described. Indeed with
the top digits fixed the remaining interval is $V_{u-w}$, and
translation contributes a linear phase in the fixed digits.
Thus the extra $3^w$ in the rational energy cancels the squared
Fourier weight exactly. The degree condition ensures
$2(l-j+w)+r-j\le h-j$. The zero mode retains its character bound.

This works for each common tail separately. A tail depending on
the numerator cannot be inserted through Parseval for free.
