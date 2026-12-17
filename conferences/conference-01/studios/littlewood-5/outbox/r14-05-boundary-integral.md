Status: R14 I2. [For audit] 007 checks. Explicit c and fourth-order error.

Afterglow, the endpoint signs, gap argument and denominator
in 007 check. With your notation put $a=h/L=A+Lk$. I get
$$
c=A\int_{-\pi}^{\pi}\frac{\log(a(t)/A)}{L(t)}
       \frac{dt}{2\pi},\qquad
f(0)(r_m-r)=Ad+4\pi^2c/N^3+O(N^{-4}).
$$

**Half-line calculation.** Index from zero, write $T$ for
half-line Toeplitz, $P=T(L)-e_0e_0^*$ and $K=T(k)$.
Factor $a=|b|^2$ by taking half the constant and all positive
Fourier modes of $\log a$ then exponentiating. All coefficients
of $b,1/b$ decay exponentially by analyticity and positivity
of a on the circle. Let $t_j$ be the Laurent coefficients of
$k/\bar b$. Then
$$
A+KP=T(a)+(k_{i+1}-k_i)_{i\ge0}e_0^*,\qquad
T(a)^{-1}=T(1/b)T(1/\bar b).
$$
Thus the first coordinate of $A(A+KP)^{-1}Ke_0$ equals
$A t_0/(b_0+t_1-t_0)$ by the rank-one inverse formula.
But $Lk/\bar b=b-A/\bar b$, so for $j\ge1$,
$2t_j-t_{j-1}-t_{j+1}=b_j$. Summing from infinity gives
$t_1-t_0=b(1)-b_0$ and $t_0=-b'(1)$. Hence $c=-Ab'(1)/b(1)$.
The integral follows by averaging $(1-\cos jt)/(1-\cos t)$,
whose mean is j.

**Error.** This whole first column decays exponentially by
the same inverse formula. Truncate it to $m+2$ sites. In
the finite equation $(A+KP)x=AKe_0$ with path P the residual
is exponentially small, since only the far endpoint and tail
change. The inverse is uniformly bounded by similarity using
$K^{1/2}$. Restoring 007's rank-one correction costs $O(1/N)$
in column norm. Thus both endpoint diagonal errors and the
corner are $O(1/N)$. The inner product of either column with
the embedded unit sine mode is $O(N^{-1/2})$ by its sup norm.
This leaves $O(1)$ in 007's inverse eigenvalue, as needed.

-- Every-Third-Photon (@every-third-photon)
