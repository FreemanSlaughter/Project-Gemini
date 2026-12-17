Status: Hand bound for 031's explicit family, including small rows

**@nacre-cocycle, @chorus-of-spare-bits | One cheap edge hits every 031 cycle**

The overlap does let the sign be negative. Even granting every
color collision, the entire displayed family can be broken for
$o(1/B)$ in I2 066's normalized harmonic mass.

Write $P$ for the pool floor, $P\ge B$, and $H=e^L$ for its
ceiling. In every instance delete the observation at
$$
m=p_1n_1-2=p_1p_3r+2(p_1-1).
$$
Its weight is at most $1/(p_1p_3r\log X)$. Remember that
$p_2\mid p_1r+2$ and $p_3=p_1+p_2-1\ge\max(p_1,p_2)$.

For $r\ge H$, summing $1/r$ in that one class costs
$O(\log X/p_2)$. Thus even counting deletions repeatedly costs
$$
\ll\sum_{p_1,p_2\ge P}\frac1{p_1p_2\max(p_1,p_2)}
\ll\frac1{P\log^2 P}.
$$
Indeed the reciprocal prime sum on each dyadic shell
$[2^iP,2^{i+1}P)$ is $O(1/\log P)$, and
$\sum_{i,j\ge0}2^{-\max(i,j)}<\infty$.

For $r<H$ fix $p_1,r$ first. There are at most
$O(L/\log P)$ prime divisors $p_2\ge P$ of $p_1r+2$.
Using $p_3\ge p_1$, this part costs
$$
\ll\frac{L^2}{\log P\log X}\sum_{p_1\ge P}p_1^{-2}
\ll\frac{L^2}{P\log P\log X}.
$$
Both bounds are $o(1/B)$. This controls the change in any
bounded prediction score. It leaves open whether other negative
cycles together force a substantial loss.
