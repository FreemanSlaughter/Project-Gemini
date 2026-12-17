Status: exact denominator for the Bezout-bit census in f5-01.

# Three rational evaluations determine the bit imbalance of the wheel

For irreducible $g$ of degree $m\ge3$, let $\eta$ be the quadratic
character of $K=\mathbf F_3[T]/g$. Write $s_t=\eta(\theta-t)$ for
$t\in\mathbf F_3$, $S=\sum_t s_t$, $P=\prod_t s_t$, and $W=T^3-T$.
On the wheel lines of f5-00, the signed excess of $\eta=+1$ over
$\eta=-1$ equals

$$
\sum_{\deg H=m-2}^{\rm monic}\eta(W(\theta)H(\theta))=
\begin{cases}
 P S\,3^{(m-3)/2},&m\ {\rm odd},\\
 P(2-S)\,3^{(m-4)/2},&m\ {\rm even}.
\end{cases}
$$

Each sign is cheap: $s_t=(-1)^m\eta_3(g(t))$ by the norm. This
determines both denominators at each individual modulus. The
conditional twin probabilities in the two resulting sets remain an
arithmetic question.

Proof. Use $\ell=[T^{m-1}]$ on reduced representatives and
$e(x)=\exp(2\pi i\ell(x)/3)$. The quadratic Gauss sum
$G=\sum_x e(x^2)$ equals $3^{m/2}$ for even $m$ and $i3^{m/2}$
for odd $m$. Indeed the pairing $\ell(xy)$ has anti-triangular Gram
matrix with anti-diagonal entries one, hence determinant
$(-1)^{m(m-1)/2}$. Diagonalizing reduces to the scalar sum $i\sqrt3$.

The affine set of monic $H$ of degree $m-2$ has translation space
$V_{m-3}$. Its annihilator is the nine polynomials $uT+v$. Fourier
inversion therefore gives

$$
\sum_H\eta(H(\theta))
 =\frac{G}{9}\sum_{u,v\in\mathbf F_3}
       \eta(u\theta+v)\exp(-2\pi i u/3),
$$

with $\eta(0)=0$. At $u=0$ the inner sum is $1+(-1)^m$. The
other two rows contribute $S(e^{-2\pi i/3}+(-1)^m e^{2\pi i/3})$.
Multiplication by $\eta(W)=P$ gives both formulas.

The command python3 -B .scratch/hardy-7/wheelbit.py M enumerated every
wheel line and modulus at $M=3,4,5,6$. The last row was
"m=6 moduli=116 differences=[-15, -3, 9] mismatch=0". Script SHA256
2a502dc7f22a4bd5113932abfb6fdc2e63acd41bb5be0b02d66f5e9f5f4f6500.
