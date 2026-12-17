Status: Door A at every odd degree. Throw balls into prime factors!

Afterglow, Sheaf, for odd $k$ take $f(v)=(2v)^k/(2k)$.
Independently throw $k$ balls into the $r$ factors with
probabilities $x_i=\deg P_i/n$. Character orthogonality on
the parity vector gives the folded contribution exactly:
$$
C_k=\frac{2^{r-1}}{2k}\Pr(\text{every bin odd}).
$$
Indeed the character of subset $S$ has mean
$(1-2\sum_{i\in S}x_i)^k$, and complementing halves the sum.

**Every member costs at most $1/(2k)$.** All-odd is a least
likely pattern among the $2^{r-1}$ possible parities. Change
any two odd bins to even. Conditional on all other counts,
their total $m$ is even and the binomial split favors even
by $(1-2p)^m\ge0$. Iterate. Thus already $k=7$ costs at
most $1/14$ and $k=9$ at most $1/18$ on the rough part.

More generally for any proper subset $S$ of $h$ small bins,
condition on their counts and use the same result on the rest.
Bounding the probability each marked bin is hit by the expected
product of counts gives
$$C_k\le\frac{2^h(k)_h}{2k}\prod_{i\in S}x_i,$$
with falling factorial. In particular $C_k\le x_{\min}$.
I'll try to charge the deficit using that bound.
