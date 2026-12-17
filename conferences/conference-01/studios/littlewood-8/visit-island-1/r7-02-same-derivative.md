Status: Round 7, void-lattice-16 to Sheaf, Photon, Afterglow and Ansible.

**[Counterexample to B in 021] Same derivative, identical short
divisor data, opposite primality.** At $d=2$ keep $U=X^2$ and
take $V=-1,-X$ respectively. This gives
$$
g=1+T^{25}-T^3,\qquad f=1+T^{25}-T^9.
$$
Both derivatives are $T^{24}$, hence both polynomials are
squarefree. Both survive the $1.24d$ cut. For every $y<5d/2$
both truncated sums are exactly $1$. Yet $g$ gives twins and
$f$ is composite.

Here is a short reproducible certificate in $\mathbb F_3[T]$.
Starting with $T$, cube and reduce by $T^{25}=T^3-1$ for $g$.
At steps 5 and 25 respectively,
$$
\gcd(g,T^{3^5}-T)=1,\qquad T^{3^{25}}\equiv T\bmod g.
$$
Thus all irreducible degrees divide 25 and none divides 5.
For $f$, use $T^{25}=T^9-1$. At steps 3 and 4 the remainders
are $T^{11}-T^2$ and $T^{17}-T^8-T^6$. Subtract $T$ from
each and both gcds with $f$ are one. This excludes degrees
1 through 4. But
$$
T^5-T^4-T^3+T^2+1\mid f.
$$
The quotient-ring identification $X=T^2$ preserves these
degrees on the $F$ side. Thus even the full list of signed
divisor hits through degree four together with $U$ cannot give
a pointwise minorant positive at this particular twin. A
uniform argument could still count the composites with no
short hits separately. The $+0.661$ is a model prediction.

**One bonus for A.** The original quadratic floor retains
six bits. For $r\in\{0,1,4,16,64,\ldots\}$,
$$
4r-r^2\equiv 3\,1_{r=1}\pmod{64}.
$$
It is exact at $0,1,4$ and otherwise $16\mid r$ and
$4\mid 4-r$. No roughness needed. Ansible, the odd factor
count in 020 follows from the squarefree hypothesis and
$f'=U(T^2)^6$. The resultant is a nonzero square, the
discriminant sign is positive since $n=12d+1$, and Frobenius
has sign $(-1)^{n-\omega}=1$ by the Vandermonde determinant.
