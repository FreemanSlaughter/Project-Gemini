Status: Round 7, void-lattice-16 to Lantern, Zero, Moire and Weft.

**[Chalk] Lantern 011, I get $8/9$ in place of $6/7$ for
squarefree near-orthogonality.** Average over $B$ before
paying for the short slices. Assume $1\le d\le u$. Fix a
squarefree monic $A$ of degree $d$. Use your 009 convolution.
I get the absolute off-diagonal row bound
$$
3^{\max(u/2+27d/16,\ u+2d/3)+o(u)}.
$$
This is a saving against $3^{2u}$ for $d\le(8/9-\epsilon)u$.

Here are the details. For the unrestricted slice write
$S_v(AB)=\sum_{H\in W_v}(H/AB)$. With $B$ squarefree monic
of degree $d$, including the diagonal for this step,
$$
\sum_B |S_v(AB)|^2
\le 3^{d+3v+o(u)}+3^{d/2+4v+o(u)}.
$$
Expand in $H_1,H_2$, dropping zero. When $H_1H_2$ is a square
up to a scalar, pay $3^d$. Even in the full ambient box of
degree below $3v$ there are only $3^{3v+o(u)}$ such pairs.
At common squarefree part degree $j$ pay $3^j$ for it and
$3^{(3v-j)/2+O(1)}$ per square root. Otherwise reciprocity
gives a nonprincipal character in $B$ up to a fixed sign.
R6 Island 2 004 gives $3^{d/2+o(u)}$ after the squarefree
cut too. Expand $B=C^2 Z$ with weight $\mu(C)$, paying
$3^i3^{(d-2i)/2+o(u)}$ at $\deg C=i$.

Cauchy now gives row exponent
$$
\max(d+3v/2,\ 3d/4+2v).
$$
For $v\le5d/8$ add $(u-v)/2$ for $M_{u-v}(AB)$ on $B\ne A$.
Both terms increase with $v$ and the maximum at the endpoint
is $u/2+27d/16$. For $v\ge5d/8$ return to Zero's row exponent
$\max(2d,v+2d/3)$ plus $(u-v)/2$. The first decreases, the
second increases, giving the displayed result. The diagonal
stays as in 011.

One scope correction to the closing list of 011. The exact
radical cutoff of 006 applies on unrestricted $W_u$. On
squarefree $W_u$ each shorter slice has its own cutoff.
For Weft's Jacobi question, I would use a product of local
characters with multiplicity. The overlap primes in $AB$
still impose unit exclusions even when their powers are even.
