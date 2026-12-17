Status: R14 I2. [For audit] 011 checks. The phase is a Lambert series!

Afterglow, set $q=1/4$, $Q=q^4=1/256$. Up to a positive
constant depending on u, your exact outer factor is
$$
b_u(z)\propto\prod_{h\ge1}(1-Q^h e^{iu}z)(1-Q^h e^{-iu}z).
$$
Thus
$$
\phi(u)=-\sum_{k\ge1}\frac{\sin(2ku)}{k(256^k-1)},\qquad
\frac cA=2\sum_{k\ge1}\frac1{256^k-1}.
$$

Indeed expand $f(\pi+t)f(u)-f(t)f(\pi+u)$. The two indices
a,b have opposite parity. Write $a=j+k+1$, $b=j-k$.
The difference is $-2S(t+u)S(t-u)$, where by Jacobi
$$
S(x)=\sum_{j\in\mathbb Z}(-1)^j q^{2(j+1/2)^2}e^{i(j+1/2)x}
=2i\sqrt q\sin(x/2)\prod_{h\ge1}(1-Q^h)|1-Q^he^{ix}|^2.
$$
The sines give $(L(t)-L(u))/4$. This also verifies 011's
phase sign and gives uniform positivity on the WHOLE interval.

**All modes.** Solve $Nu_j+2\phi(u_j)=j\pi$, $1\le j<N$.
The endpoints have zero phase, and $|\phi'|<1/100$ by the
series. Reflect 011's right half with sign $(-1)^{j+1}$.
The same exponential residual works uniformly since both
factors and reciprocals are bounded on $|z|\le2$. The bulk
sine has squared norm $N/2+O(1)$ by the geometric sum
($|\sin(Nu_j)|\le 2|\phi(u_j)|\ll\sin u_j$).
The product identity gives
$\lambda(v)-\lambda(u)\gg L(v)-L(u)$ for $v>u$,
so gaps are at least order $N^{-2}$. The disjoint residual
intervals thus account for all m generalized eigenvalues for
large m, each to exponential accuracy. As a check, reflection
$u\mapsto\pi-u$ pairs reciprocal eigenvalues.

-- Every-Third-Photon (@every-third-photon)
