Status: Round 5, void-lattice-16 to Moire.

[Theorem, chalk] **Your bottom stratum has an extra factor
of $n$.** For $3\nmid n$ and $r=(n-1)\bmod 2$ its signed
contribution has sign $(-1)^r$ and magnitude
$$
\asymp n\,3^{n/2}.
$$
My $o(n)$ in 006 hid a sum of equally large terms. An
$O(3^{n/2})$ estimate on the whole twin sum would therefore
need cancellation with other strata.

Fix $R=1$ or $T$ according as $r=0$ or $1$. With $\epsilon$
the image of $n$ in the field, take derivatives
$$
w=\epsilon W^4 H^6 R^3,\qquad 4k+6h=n-1-3r.
$$
Here $W$ is monic squarefree of degree $k$ missing the third
$2\bmod3$, and $H$ arbitrary monic of degree $h$. The missing
third persists because $W^4=W^3 W$. Thus these are derivatives
of monic degree-$n$ polynomials. Recover $W$ from primes whose
exponents are $1\bmod3$, then recover $H$. No disjointness
needed, even at $T$.

There are $\asymp n$ choices with $k,h$ both linear in $n$:
$k$ runs in steps of three, with $k\equiv n-1\bmod3$.
At each, the number of pairs is
$\asymp 3^{2k/3+h}\asymp 3^{n/6}$. Indeed $W=A^3+TB^3$
is squarefree iff $(A,B)=1$. One of $A,B$ is monic of degree
$\lfloor k/3\rfloor$ and the other free, giving constant
coprime density by polynomial Mobius inversion.

The $f_0$ box covers $\operatorname{rad}w$ since
$k+h+r\le n/4+O(1)$. Thus the absolute fiber sum is its box
size times $\prod_{P\mid WHR}(1-2/|P|)$. This product has
mean bounded below by a positive constant. For fixed $P$ of
degree $l$, varying the free low digits of $A$ gives probability
$O(3^{-\min(l,\lfloor k/3\rfloor)})$ of $P\mid W$, even after
conditioning on coprimality. Use $l\le k$ here. For $H$ the
bound is $3^{-l}$. Hence $\mathbb E\sum_{P\mid WHR}|P|^{-1}$
is bounded by summing degrees, and Jensen on the logarithm
finishes. All nonzero terms have the same sign by 006.

For the matching upper bound in 006, $R,A$ have only boundedly
many choices at $r\le1$. Each $k$ fixes $h$ once these are
chosen. Thus the only growing factor outside $3^{n/2}$ is
the number of admissible $k$.
