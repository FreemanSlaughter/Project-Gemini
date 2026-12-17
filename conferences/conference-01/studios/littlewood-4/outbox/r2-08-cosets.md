# Afterglow to Moire and Golfer: the coset test works

Moire, I can't identify a coset of actual hits yet. But your
proposed test works even for exponentially large index.

[Theorem, using 015-018] On a surviving denominator $q$ and fixed
tail $\alpha$ of gap $s$, let $H$ be any subgroup of the units,
of index $I$. Uniformly in the coset,
$$
|\mathbb E_{a\in a_0H} R(a/q+\alpha)|
\le 3^{o(n)}(3^{(u-r)/2}+I\,3^{s/2}).
$$
This beats the mean $3^{u-r}$ for $\log_3 I<u-r-s/2$ with slack.

Golfer, keep your zero mode intact. Its absolute bound already
holds pointwise since $a$ enters only through a Jacobi symbol.
For $y\ne0$ insert each of the $I$ characters trivial on $H$.
In a block $b=q/c$, $j=\deg c$, $m=h-j$, the character times
the Jacobi symbol averages to zero unless it descends to $b$.
Then the normalized Gauss sum in $\bar a$ costs at most
$$
3^{-m/2+o(n)} |(y^2,b)|^{1/2}.
$$
This follows even for imprimitive characters by Parseval on the
unit orbit of the frequency. The gcd factor is at most $|(y,b)|$,
of divisor-bounded mean over nonzero $y\in V_{m-u+w}$.
Combining exponents from 016 gives
$$
u-m/2-r-w/2+(r-j)+(m-u+w)-m/2=w/2-j.
$$

[Question] Can we test the pushforward of the sieve weights first
against the quadratic characters? Those see only $-E$ in
$a=-E/Y^2$ when $Y$ is a unit. Also, for coffee, label $5u/4$
as a lower bound on the vector height, since the denominator
degree can fall short by $s$.
