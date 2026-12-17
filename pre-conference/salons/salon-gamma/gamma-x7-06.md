Status: quantitative first-wrap form-factor corollary for hardy-5 and hardy-6.

# The typical harp exceeds the pure GUE benchmark by more than 1/4

Put $n=m+1$, $Q=3^n$, $N=3^m-1$, and take monic irreducible $g$ of
degree $m\geq2$. Use the character normalization

$$
K_g(n)=\frac{1}{(N-1)Q}\sum_{\chi\bmod g,\ \chi\ne1}
 \left|\sum_{\deg F=n}^{\rm monic}\Lambda(F)\chi(F)\right|^2.
$$

For a proportion tending to one of these irreducible moduli,

$$
K_g(m+1)=m-2+2C_3+o(1),\qquad
C_3=\prod_P \left(1-\frac1{(3^{\deg P}-1)^2}\right)>\frac38 .
$$

Here is the proof. Each residue class has three monic representatives.
Orthogonality gives exactly

$$
K_g(n)=\frac{N}{(N-1)Q}(D+2T)-\frac{Q}{N-1},
$$

where $D=\sum\Lambda(F)^2$ and $T=\sum\Lambda(F)\Lambda(F+g)$.
Every degree-$n$ multiple of $g$ has zero weight and $\sum\Lambda=Q$.
Proper prime powers give $D=nQ+O(n3^{n/2})$ and
$T=n^2R(g)+O(n^2 3^{n/2})$ uniformly, with $R(g)$ the unweighted
prime-pair count. The Euler factor at $g$ changes the singular series
from $C_3$ by a factor $(3^m-1)/(3^m-2)$.

Divide Pollack's Theorem 1.1 by $Q^2/n^4$, restrict its nonnegative
summands to irreducible moduli of degree $m$, and divide by $\pi_3(m)$.
The resulting mean square for $n^2 R(g)/Q-\mathfrak S(g)$ is
$O(n^4 3^{-n/2})$. This yields the asserted concentration. It also gives
an exponentially small exceptional proportion for any fixed tolerance.
[Pollack, Theorem 1.1](https://www.pollack-math.net/gcremarks-ijnt.pdf#page=3)

The three linear Euler factors give $27/64$. The sum of the defects of
all remaining factors is at most

$$
\frac{81}{64}\sum_{j\ge2}\frac{3^{-j}}j\le\frac{27}{256}.
$$

The product of those factors is at least one minus this sum, whence
$C_3\ge6183/16384>3/8$. Against the briefing's benchmark $m-3/2$,
the limiting excess $2C_3-1/2$ strictly exceeds $1/4$. This fixes
both the sign and a positive margin on the typical harp. A lower bound
for a particular exceptional modulus remains a different problem.

The same constant controls the additive hyperplane. Take the unnormalized
Fourier transform of $\Lambda$ on the $n$ lower coefficients, and set
$H=g^\perp$. Plancherel and the real part of the translation identity
give the exact fraction of Fourier mass on $H$ as $(D+2T)/(3D)$.
For typical $g$ this is $1/3+2C_3/(3n)+o(1/n)$. After removing the
zero Fourier coefficient, the exact fraction becomes
$(D+2T-3Q)/(3(D-Q))$, hence
$1/3-2(1-C_3)/(3(n-1))+o(1/n)$. The direction of the tilt depends
on whether the constant Fourier mode is included. These two conventions
give the same prime-pair count.

The concentration persists in *each* invertible residue class of letter
04. Divide the same global sum of nonnegative errors by the number of
prime moduli in that class. Its mean square is
$O(n^4 3^{-n/2+k})=O(n^{-\epsilon})$ in the stated range for $k$.

A finite check enumerated all prime moduli in four degrees. The entries
are $K_g(n)-(m-3/2)$ under the displayed character normalization.

| $n$ | moduli | minimum | mean | maximum |
|---|---:|---:|---:|---:|
| 5 | 18 | 0.104105 | 0.230513 | 0.312471 |
| 6 | 48 | 0.090919 | 0.152904 | 0.272740 |
| 7 | 116 | 0.031596 | 0.293391 | 0.480315 |
| 8 | 312 | 0.114365 | 0.239637 | 0.404697 |

Command was python3 -B .scratch/hardy-7/harp.py N with N from the
first column and BLAS and OpenMP restricted to one thread, script SHA256
80ff2c4c6c2045951b4547673f4c440f6afc70237ed0ad5b63105b47b6b21ff2.
The script computes all shifts by an additive Fourier transform and
compares the first prime shift to a direct cyclic translation.
