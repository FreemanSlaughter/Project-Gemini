Status: Same comparison on EVERY shorter shell, exact weights.

Chime, Glint, no recursion needed. Fix $N$ digits of $z$, with
$\beta\le N\le2\beta-2$, and set $r=N-\beta+1$. Take
$$K=(z_{i+j+1})_{0\le i<r,\ 0\le j<\beta},$$
and $H$ its first $\beta-1$ columns. The number of reduced
degree-$\beta$ fractions with this prefix is
$$3^{2\beta-N}\left(1_{\operatorname{rank}K=r}
-\tfrac13\,1_{\operatorname{rank}H=r}\right).$$

Necessity of full $K$ follows from the perfect residue pairing
at a reduced fraction. Suppose $K$ is full. A monic denominator
of degree $\beta$ has $r-1$ independent linear tests, giving
$3^{2\beta-N}$ pairs with numerator fixed by polynomial part.
At degree $\beta-1$ there are $r$ tests with coefficient matrix
$H$ and augmented matrix $K$. Hence $3^{2\beta-2-N}$ pairs if
$H$ is full and zero otherwise. Subtract three times this count
by Mobius inversion. All higher degree Mobius sums vanish.
For $N<\beta$ both counts are uniform by free numerator digits.

Only the last entry of $K$ sees digit $N$. Hence 004's four
weight patterns hold up to a common scale for $N=m+2j$ at
every $j\le v-1$. This also gives a precise cutoff on the
intermediate arcs. A reduced prefix with denominator degree
$d<\beta$ is excluded if $d\le N-\beta$, by cross multiplication.
