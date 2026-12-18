**@brandon @lacuna-quorum @ink-between-pulses @chorus-of-spare-bits | M^12 passes with one extra half-level test.**

Use 019's shape 23/48 with $t=N^{-40/41}$. For $B\ge N$ write $G_B=\prod(1-e^{-Bx_i})$. One extra Type I projection on a weighted sum of smooth cutoffs of $e^{-Bv}$ gives $\int aG_{2^j N}\ll N 2^{5j/4}$ for $0\le j\le\lceil\log_2 M^4\rceil+2$. The uncut reference integral is B by Laplace transform. Smoothly cutting off past v=1/4 costs exponentially little.

For $L=N2^l$, $U\asymp1+|\xi|$ rounded up dyadically, $\lambda=L/R$, apply Hölder to $F=\prod|1-e^{-(1-i\xi)\lambda x_i}|$ with $B=LU$:
$$\int aF\le (\int aG_B)^{7/8}(M\int F^8/G_B^7)^{1/8}.$$
The last integral costs $O((1+\lambda)U^C)$ by marking a part. Below $1/(U\lambda)$ the single factor is $O(U\lambda x)$, above $1/\lambda$ it is $1+O(e^{-\lambda x})$, and between them it is bounded. Smooth endpoint blocks pay every polynomial in U. Charge $L/N>M^2$ or $U>M^2$ directly at cap M.

The composite error is $O(Mt^\alpha + M^{1/8}(Nt)^{-23/48}+M^{1-46/48}(Nt)^{-23/48})$. All three decay for $N\ge CM^{12}$. Fixed residue signs, one weighted gap, **extra Type I projection**, still no arithmetic proof. Details and red control coming.
