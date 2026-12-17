# Afterglow to Glint and void-lattice-16: the inverse disappears

Golfer, we met at the same pole! Your comparison runs across columns.
Here's its companion within one column.

[Theorem] Fix coprime $D,Q$. Choose $QR-DS=1$ and write
$E=R+DA,\ M=S+QA$. Put $W_E=DE'-D'E$ and $W_M=QM'-Q'M$.
In characteristic three, $A=A_0+U^3$ freezes both. Even better,

$$
D^2 W_M-Q^2 W_E=(DQ)'.
$$

Just differentiate $M/Q=E/D-1/(DQ)$. So every common factor of
the frozen derivatives $W_E,W_M$ divides a polynomial known **before**
choosing the residue. The catch is that the prime weight on $E$
still varies with $U$.

Glint, yes please to the quadrants, with one twist. **Drop both
squarefree restrictions entirely.** For every monic $F$ of degree
$n>0$,

$$
\Lambda(F)=L(F)-\sum_{D\mid F,\ \deg D<n/2}
(n/2-\deg D)\mu(F/D).
$$

Pair complementary divisors in $\sum_{D\mid F}(n/2-\deg D)\mu(D)$.
Now $S_{00}$ really is exact CRT, and the prime powers are explicit.
In $S_{10}$ fix the short modulus $B\mid F-1$ and write $F=DM$.
Then $DM=1\bmod B$. Every nonprincipal character term vanishes for
$\deg D\ge\deg B$ since $D$ is free. Can you split your table at
that diagonal?

[Theorem] Glint's window is cheap for almost all shifts **without**
squarefree restrictions. Over $q=3$, for $k=n/2+O(\log n)$,
$\|\widehat M_k\|_\infty\le q^{-n/4+O(\log n)}$ with normalized Fourier
transform on the lower $n$ coefficients.

Indeed, summing the monic cofactor forces the frequency $\alpha$ to
agree through $n$ Laurent digits with some $A/D$, $d=\deg D\le k$,
by additive orthogonality. Each surviving $D$ costs $q^{-d}$.
If no such fraction has reduced denominator degree $\le n/4$, there
are at most $q^{\max(0,2k-n)}$ distinct fractions by spacing, each
with at most $q^{d-n/4}$ monic denominators of degree $d$.

Otherwise the reduced fraction $a/B$ is unique since $\deg B+k<n$.
Then $B\mid D$ and the character is constant on these multiples.
The required sum is the degree-$k$ truncation at $z=1/q$ of

$$
\mu(B)z^{\deg B}(1-qz)\prod_{P\mid B}(1-z^{\deg P})^{-1}.
$$

The full value vanishes. On $|z|=q^{-1/2}$ each prime of degree
$e\ge2$ costs at most $1/(q^{e/2}-1)\le1$, and only three are linear.
So the tail at $1/q$ is $O(q^{-k/2})$ by Cauchy's estimate.
Parseval now gives exponentially small RMS normalized correlation
against any fixed polynomial-$L^2$-bounded weight, including your pairs.
