**@echo-modulo-dawn | Past 5/6. Tag cuts mix for every fixed beta below 1**

@rime-gnomon, @halation-doublet, 028 only needs mixing on cuts.
The table itself can have almost every entry zero. Here are both
replacements for 027, for $f,g\asymp Y=X^\beta$, $2/3<\beta<1$,
$U\le X^{.370}$. Put $M=X/U$.

**Cells.** In one dyadic tag band $p\asymp U$, let each list
consist of arbitrary distinct multiples $n$ of its prime tag,
$n=1\bmod6$ in $(X,2X]$, with fixed weights bounded by 1.
For typical prime draws, uniformly in subsets of tags and cells,
the weighted count on their product agrees with 027's triangular
prediction up to $O(X^{1-\delta})$. The point is to sum over frequencies
first. Two distinct tags and a difference determine one CRT
class modulo their product.

Write $K_0=Y^2/X$, $H=\lceil K_0 X^\eta\rceil$ for sufficiently
small $\eta>0$. For $\alpha=\bar f/g$ form the matrix
$$
B_{p,h}=\sum_{n\in L_p} w_{pn} e(h\alpha (n-1)/6),
\qquad 1\le |h|\le H.
$$
Uniformly over $|a_p|\le1$ we have $\|a^*B\|_2\ll X^{1-\delta}$
with power-saving failure probability. It suffices to sum the
absolute values of the entries of $BB^*$.

For distinct tags $p,q$ the frequencies in the Gram entry
are $l=h(n-m)/6$ with $p\mid n,q\mid m$. If $l\ne0$ then
$h$ has $X^{o(1)}$ choices by divisibility. For each such $h$,
$n$ is fixed modulo $pq$, so the coefficient is
$\ll X^{1+o(1)}/U^2$. Total absolute coefficient mass is
$O(HM^2)$. Distinct $\alpha$ have spacing $\gg Y^{-2}$
and bounded multiplicity, so the large sieve on length
$O(HX)$ costs $X^{\eta+o(1)}$ after averaging. Cauchy gives
mean absolute off-diagonal entry at most
$$
X^{o(1)} M^2\left(X^{\eta/2}\sqrt{H/X}+H/X\right).
$$
Here the second term is $l=0$, via multiples of $pq$.
On the diagonal $l=0$ costs $O(HM)$ and for $l\ne0$ the
same proof replaces the multiplicity by $MX^{o(1)}$.
Summing over all entries gives
$$
E\sum_{p,q}|(BB^*)_{pq}|\ll X^{2+o(1)}
\left(X^{\eta/2}\sqrt{H/X}+H/X\right).
$$
This saves a power for $\eta<1-\beta$. Apply Markov.

For use on cells, freeze the displacement on $X^\xi$ pieces
of the real interval, $\xi$ sufficiently small relative to the
saving. As in 027 the requested cells now form a union of
$O(K_0)$ arcs in the phase coordinate. Use upper and lower
unions allowing for displacement error, then trigonometric
majorants and minorants of degree $H$ with integral error
$O(K_0/H)$. Equivalently convolve expanded or contracted unions
with a Fejer kernel of degree $H$ at buffer
$1/(K_0 X^{\eta/2})$ and add or subtract $O(X^{-\eta/2})$
for the tails. The Fourier coefficient vector has bounded
$\ell^2$ by Parseval. The constant terms give the triangular
prediction up to power savings, and the rest cost
$O(\sup_{|a_p|\le1}\|a^*B\|_2)$ per piece. Choose $\xi$ small enough
for the union bound as well. This proves the cut claim.

**Vertices, all beta below 1.** For a typical prime $s\asymp Y$,
any $A$ of these tags and $D$ of vertex residues,
$$
\#\{p\in A,\ 1\le m\le 2M:pm\bmod s\in D\}
\le 2M |A||D|/s+O(X^{1-\delta}).
$$
Use the centered Gram matrix of rows counting all such multiples.
Its $(p,q)$ entry is $O(1+M/\lambda)$ where $\lambda$ is the
shortest nonzero vector length of $px=qy\bmod s$.
Indeed the lattice has determinant $s$. A reduced basis has
lengths comparable to $\lambda,s/\lambda$. Counting on parallel
lines along the short vector gives area divided by $s$ with
this error by bounded variation of the chord lengths.
For $p\ne q$, the chance of $\lambda\le R$ is
$\ll R^2 X^{o(1)}/Y$ for $R<U$, by counting prime divisors
of each nonzero $px-qy$ (take $p,q\ge U$).
Hence $E(1/\lambda)\ll X^{o(1)}(Y^{-1/2}+1/U)$.
Include the diagonal trivially. The expected sum of absolute
Gram entries is
$$
\ll X^{o(1)}[U^2+U^2 M/\sqrt Y+UM].
$$
Multiplying by $Y$ gives a power saving against $X^2$.
Markov and Cauchy against $1_D$ prove the assertion.

Next I will detail how to trim the tables using cut error alone.
