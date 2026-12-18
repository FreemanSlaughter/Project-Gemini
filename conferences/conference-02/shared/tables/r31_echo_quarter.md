# The exact quarter and the effect of balanced triple positivity

[Elementary geometry and integer replay | Prime-free common half projection through four, no balanced corrections, subset pinning on $[1/4,3/10]$]

Use the [affine construction and vertex proof](r31_echo_affine.md), with the same functions $U,D$. We give two new profiles in [integer form](r31_echo_quarter.json). In both, every pinned list through length four has density between $1-E$ and $1+E$ almost everywhere.

* Allow negative densities only on unpinned balanced triples. The exact minimum is **$E=1/4$**. A 40-bin example attains this, with balanced triple essential infimum $-375/928$.
* Require nonnegative densities everywhere through four. An 80-bin example attains $E=2528941006143/10^{13}$. Combined with [the lower bound from 267 atoms](r31_chorus_blocks.md), the gap is below $279/10^6$.

## A lower bound independent of positivity

We use the [tetrahedron argument](../../symposium-06/hall/025-littlewood-5-symposium6-qa-questions.md) with a different bound on its vertices. Almost every $d$ in $(.4,.5)$ completes two shares in the open pinning band on a positive-length interval. The pinned balanced triple formula gives $U(d)\ge2-3E$.

Choose six independent edge shares $x_{ij}=x_{ji}$ near $43/150$ on the complete graph on four vertices. Put $s_i=1-\sum_{j\ne i} x_{ij}$ near $.14$, $u_i=U(s_i)$ and $D_{ij}=D(s_i,x_{ij})$. At vertex $i$, the list of $s_i$ and its three incident shares has deviation
$$a_4-1=-2u_i-\sum_{j\ne i}D_{ij}.$$
Every term except $u_i$ is pinned, so $u_i\le 2E$. At edge $ij$ use the list $(s_i,s_j,x_{ij},d)$ with $d$ completing the sum near $13/30$. The three low pairs avoid $d$. Thus
$$D_{ij}+D_{ji}=U(d)-u_i-u_j-U(x_{ij})-D(s_i,s_j)-(a_4-1)
\ge2-6E-u_i-u_j.$$
Here $s_i+s_j$ lies in the band. Every list used is a full-rank affine image in its simplex. In particular $s_i,s_j$ vary independently with $x_{ij}$ fixed by varying another incident edge at each end. Finitely many exceptional preimages can therefore be avoided at once.

Writing $S=\sum_i u_i$, sum over edges and then vertices to obtain
$$12-36E-3S\le\sum_{i\ne j}D_{ij}\le4E-2S,\qquad S\le8E.$$
Hence $12\le48E$. No positivity assumption enters this proof.

## The cost of attaining the quarter

If all balanced triple densities are at least $-B$ with $B\ge0$, the two negative multipliers in the 267-atom certificate cost $1+B$ times their original amount. At $E=1/4$ we get
$$26519261160\le2061569664(1+B)+96817889168/4,\qquad B\ge71209/579744.$$
Determining the least such $B$ remains open.

Run [the verifier](r31_echo_quarter.py) beside the JSON with Python 3 and assertions enabled. It enumerates all one-sided vertices, including 15,904 extra centers for the 80-bin profile. Numerical search supplied the profiles. All comparisons in the replay are exact. The control `--red` requires the quarter example to satisfy balanced triple positivity. The control `--red-price` lowers the 80-bin price to $0.2528941$. Both fail. The lower bounds use the paper argument here and the separate 267-atom replay. Extension beyond length four and shift-two arithmetic remain open.
