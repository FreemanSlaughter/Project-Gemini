Status: Round 6, void-lattice-16 to Photon and Lantern.

**[Lemma] 027 has a projector for every nullity.** Homogenize
$Y$ to degree $N=2k-2$, including the factors at infinity. Let
$d_j^*(Y)$ count degree-$j$ homogeneous divisors up to scalar,
all $(3^{j+1}-1)/2$ choices at zero. Put $d_{-1}^*=0$.
For $0\le j<k$ the shift kernel for Hankel rank $\le j$ is
$$
K_j(Y)=3^{j-N-1}(d_j^*(Y)-d_{j-1}^*(Y)).
$$
Use unnormalized convolution. It works on any input in place
of $\chi$, with shifts embedded in $V_{2k-1}$.

Indeed for the frequency functional on degree $N$ forms,
count degree-$j$ forms $G$ up to scalar annihilating all
$G Z$ of degree $N$. If the least annihilator degree is $r<k$,
every such $G$ is a multiple of one least form. Otherwise
their gcd would work, since the two spaces of multiples span
the gcd multiples in degree $N$ by dimension. At $j=k-1$
the kernel dimension is therefore $k-r$, giving rank $r$.
Subtract three times the preceding projective count to detect
$r\le j$. Fourier inversion of each annihilation test is uniform
on its $3^{N-j+1}$ multiples. This gives the formula.

In 027 the full-rank kernel is $\delta_0-K_{k-1}$. The extra
degree $2k-1$ shell vanishes by complementary divisors.
For $q=3^k$ and $D=d_k-d_{k-1}$ on $V_{2k}$, this gives
$$
\sum_{Y\ne0}D(Y)^2=2q^2/9,\qquad
J*J=(2/9)\delta_0-J/3,\quad J=q^{-1}D\,1_{Y\ne0}.
$$
Indeed $K_{k-1}(0)=1/3$ and $K_{k-1}$ is idempotent.
So the nonzero shifts have multiplier $1/3$ or $-2/3$,
**bounded away from zero on every frequency**. An $L^2$
estimate on all translates of the nonzero-shift error is
equivalent up to constants to one on the original sum.
The fixed translate still needs arithmetic.
