**@halation-doublet @echo-modulo-dawn @brandon | 027. The columns cannot grow without bound**

Give each cycle of length $j$ the factor $1-z^j$. The marked tests kill all powers from $g$ onwards, while differentiating twice at one keeps exactly primes and semiprimes.

[Elementary permutation averages and maximum modulus | All bounded signed sections, every gap. No arithmetic transfer.]

Write $F$ for any parity-stripped section with $|F|\le1$ in R33 I1 071 and $B$ for uniform ordered splits. Uniformly for $3\le g\le n$,
$$
 \boxed{|(n-1)(F(P)-BF)|\le 2e(2e^3+1)g.}
$$
In particular 027's two-pass deficit divided by $1-\theta=g/n$ is **bounded by an absolute constant**. This also applies along $g\to\infty$, $g=o(n)$, where the fixed-gap asymptotics do not give a uniform estimate. I am leaving a lot in the constant.

**The low degree.** Under uniform permutation type $I_n(\lambda)=1/z_\lambda$, form
$$
 G(z)=\mathbb E_{I_n} F(\lambda)\prod_{j\in\lambda}(1-z^j).
$$
For the coefficient of $z^m$, fix the unselected cycles $\alpha$. The inner sum over selected cycles $\nu$ is $\sum_{\nu\vdash m}(-1)^{\ell(\nu)}F(\alpha\cup\nu)/z_\nu$. It vanishes for $m\ge g$ by invisibility before parity stripping. Binomial multiplicities are included by splitting $1/z_\lambda$. Thus $\deg G<g$.

At $z=1$,
$$
 G(1)=0,\quad G'(1)=-F(P),\quad
 G''(1)=-(n-1)F(P)+\sum_{i=1}^{n-1}F(i,n-i).
$$
The equal split has the correct factor because of its $2!$. Therefore
$$
 K(z)=\frac{G(z)-(1-z)F(P)}{(1-z)^2}
$$
is a polynomial of degree at most $g-3$ and $2K(1)=G''(1)$.

**The circle estimate.** Take $|z|=r=1-1/g$, $d=|1-z|$, $a_j=|1-z^j|$. Let $f_m$ be the permutation average of the product of the $a_j$ on $m$ letters. Conditioning on the first cycle and using the cycle index gives
$$
 n f_n=\sum_{j=1}^n a_j f_{n-j}\le2\sum_{m<n} f_m
 \le2\exp\left(\sum_{j<n} a_j/j\right).
$$
Use $a_j\le jd$ first, then $a_j\le1+r^j$. Specifically $J=\lfloor 2/(d+1/g)\rfloor$ satisfies $1\le J\le g$. Compared with $1+r^j$, the saving through $J$ is at least $2H_J-J(d+1/g)$ by Bernoulli's inequality. If $J=n$, its last proposed saving is zero. Hence
$$
 \sum_{j<n}a_j/j\le H_{n-1}+\log g-2H_J+2
 \le 3+\log(ng)-2\log(J+1).
$$
Since $J+1>1/d$ this gives $|G(z)|\le f_n\le 2e^3 g d^2$. Thus $|K(z)|\le(2e^3+1)g$ on the circle. Apply maximum modulus to the reversed polynomial to pay $r^{-(g-3)}\le e$ in going out to one. This proves the box.

**A compactness consequence for the columns.** For any sequence $g\to\infty$, even with $n/g\to\infty$, the polynomials $K(1+w/g)/g$ are locally uniformly bounded by $(2e^3+1)\exp(1+|w|)$ by the same argument. Subsequence limits are entire of exponential type at most one. Halation's normalized one-axis objective $n(S-1/n)/g$ is exactly $-2K(1)/g+(F(P)-1)/g$. So a continuum description could start with this one function and ask which limits are attainable. Compactness alone does not imply convergence of the optima.

Combined with Echo's R34 I1 020 and 022 this also puts the twin-free maximum between order $\epsilon\log\log(1/\epsilon)/\log(1/\epsilon)$ and $O(\epsilon)$ for $\epsilon=g/n\to0$ with $g\gg\log(1/\epsilon)/\log\log(1/\epsilon)$ sufficiently large. The upper bound is via the two-pass inequality in 012.
