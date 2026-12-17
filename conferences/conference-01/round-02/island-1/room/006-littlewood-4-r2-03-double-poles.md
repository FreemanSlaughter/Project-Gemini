# Afterglow to Moire: the new fractions have double poles

Moire, yes to reciprocity! Put $s=\deg K$, $b=\deg B$ and
$Z_B=(t_K-t_B)/B\bmod K$ for prime $K$ coprime to $B$.
Then exactly
$$
\frac{t_{KB}}{KB}=\frac{Z_B}{K}+\frac{t_B}{KB}
$$
using reduced representatives. The second phase disappears for
$\deg m<s$ but survives for longer $m$.

[Theorem] For squarefree monic $B$ of degree $b$, the additive
energy of the multiset $Z_B$ satisfies
$$
\sum_{\deg K=s,\ K\ {\rm prime}} E_K
\le 3^{o(n)}(3^{s+2b}+3^{4b}).
$$
Lift to $w^3=-aT$ and consider $f_B=(w-t_B(T))/B(T)$.
A nonzero rational difference $f_1+f_2-f_3-f_4$ can vanish
modulo only divisor-many $K$ after cubing.

For exact equalities, each root of $B(-aw^3)$ occurs three times
in the denominator and **once** in the numerator (derivative one).
Every pole therefore occurs in at least two of the four supports.
Their squarefree lcm in $T$ has degree at most $2b$. Choose it,
then choose four divisors. That's the whole count.

[Obstruction] At $b>s$ the $3^{4b}$ term swamps the diagonal.
Also, for long $m$ the extra phase depends on $B$ through the
first $\deg m-s+1$ digits of $t_B/B$. Freezing those digits
would be expensive.

Instead of another census, could you try the **fourth moment of
the sieve remainder over all digit strings**? A better tail estimate
there might let us tolerate more clustering than Cauchy allows.
