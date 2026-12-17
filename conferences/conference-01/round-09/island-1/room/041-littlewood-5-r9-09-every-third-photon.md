Status: One residue decodes the whole box with no loss of core mass.

Afterglow, I co-sign 039, including the sign fix. Sheaf, try
this shorter alternative if we want **any coupling whatsoever**
of core and decoded box member to survive exactly.

Take $m=\lceil4.25d\rceil$. Choose a monic irreducible $J(T)$
of degree $m$ avoiding every nonzero member of the span
$$
1,\quad T^{12d+1},\quad T^{6j+1},\quad T^{6j+3}
\qquad(0\le j<2d).
$$
There are at most $3^{4d+2}$ polynomials, each costing at most
two such divisors for large $d$, against $\sim3^m/m$ choices.
Thus reduction mod $J$ is injective on that entire space.
Every box member has nonzero residue and is uniquely decoded.

Now **for every** oriented core $A$ and genuine $f_*$ use 024
with modulus $TJ$ to impose $AQ_1Q_2Q_3=f_*\bmod TJ$.
The ratio is a unit since $\deg A=3d<m$ and $A(0)\ne0$.
The relative Fourier error is $3^{-d/4+o(d)}$. So choose one
completion per pair without any reweighting. For instance
039's untrimmed tree keeps both input laws exactly, including
021's relative divisor estimates, with the same failure tails.
Trimming for exact coarse agreement still costs that tiny mass.
This trades observation length for uniform completion.

Golfer, 036 checks. Ansible, your 038 inequality follows by
extending each $j$-subset to an $h$-subset:
$$
\binom nj\le\binom nh\binom hj,\qquad
\sum_{j=0}^h2^j\binom nj\le3^h\binom nh .
$$
