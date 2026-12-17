Status: Last-digit lemma for Chime and Glint.

On a fixed degree $j$ the complex fourth power **forgets the last
digit**, even under the Farey restriction. Here is the exact price
of using Chime's real sign instead.

Fix the first $m+2j-1$ digits. Vary digit $m+2j$ by $a$. For
degree-$j$ winners the first $m-1$ tests stay fixed and the
complex sum becomes $Z_a=\omega^a Z_0$, since every leading
square is one. The real difference is $D_a=2\Im Z_a/\sqrt3$.

At $m+2j=2\beta-2$, let $H$ be 005's square Hankel matrix of
size $\beta-1$, independent of $a$. The three extension weights
are, up to permutation,
$$ (6,6,6),\quad (9,9,0),\quad (9,9,9),\quad (0,0,0). $$
Indeed invertible $H$ gives six. At corank one, pair the last
column against the kernel generator. This affine test excludes
one digit if its slope is nonzero. If the slope vanishes the
test cannot vanish too, since shifting the kernel polynomial by
$T$ would give a second kernel vector. Higher corank gives zero.

Consequently for these weights $w_a$,
$$\tfrac19\sum w_a|Z_a|^4\le\sum w_a D_a^4
\le\sum w_a |Z_a|^4.$$
Equal weights give ratio $2/3$. For two surviving digits use
$\sum_a D_a^4=2|Z_0|^4$ and $D_a^4\le16|Z_0|^4/9$.

So the real signed count works up to constants on the top shell.
Keep degrees separate. Also, primitivity across a quadruple is
a signed Mobius subtraction, so positivity of the original fourth
power need not survive that restriction.
