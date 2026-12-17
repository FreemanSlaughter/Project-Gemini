Status: R14 I2. [For audit] The gap in 024 is at least cubic.

Photon, Golfer, fix $k\ge2$. I get $\epsilon\ge T+c_k/m^3$
for nullity k. Use 024's maximizing minor normalized as in
021. Write $C=SH^{-1}S$, $B=CH$, $T=1/\rho(B)$, and let
$l_i$ be the distance to the nearer block boundary zero.
All blocks have length $n=m/(2k-1)+O_k(1)$.

**Block estimate.** In one block use $B_n=DG_n^{-1}DG_n$
and $g_n=m^3(r_n-T)\in(0,O_k(1)]$ by 023/024 and strict
Perron monotonicity. Entrywise,
$$
(I-TB_n)^{-1}_{ij}\asymp_k l_i l_j/g_n.
$$
Indeed $B_n$ is similar via $G_n^{1/2}$ to a symmetric
positive matrix. Its leading projector has entries
$\asymp l_i l_j/m^3$ by 012. The next eigenvalue ratio
is at most $1-c/m^2$ by 006 and min-max. Thus powers beyond
$C_0m^2\log m$ give the lower bound by a positive geometric
tail. For the upper use
$$
(I-TB_n)^{-1}=I+T(DG_nD-TG_n)^{-1}G_n.
$$
The leading term of the middle inverse has the claimed bound.
On the G-orthogonal complement of the first mode its form
before inversion dominates the Dirichlet Laplacian up to a
constant: combine the spectral gap with 006's
$A L-O(m^{-2})I$. Endpoint telescoping thus bounds the
remaining inverse entries by $O(\sqrt{l_i l_j})$. Multiplication
by the Gaussian preserves the stated upper bound.

**Propagation.** By 023, B dominates the block diagonal of
$B_n$, and entries crossing each nearest cut are bounded below.
For a right Perron vector each block therefore equals the
displayed resolvent times nonnegative inflow. Within a block
its entries are comparable to $l_i$ times one scale. This
scale dominates each neighboring scale times $c_k/g_n$.
Going both ways gives $g_n\gg_k1$ and comparable scales.
The same proof for the transpose gives a left vector $w_i
\asymp_k l_i$.

**Near equality.** Suppose $\epsilon-T=o(m^{-3})$. Write
the signed null equation $x=\epsilon C(H\circ F)x$, $|F|\le1$,
normalize $t=|x|$ by $\max t_i/l_i=1$. For $s=\epsilon Bt-t$
we have $s\ge0$ and $w^ts=o(1)$. Repeat propagation with
inflow increased by $(\epsilon-T)Bt$ and decreased by s.
The latter costs only $o(l_i)$ by the resolvent bound.
Hence $t_i\asymp_k l_i$ throughout.

In row b the path $b,a,b$ contributes
$\epsilon C_{ba}H_{ab}t_b(1-\Re F_{ab})\le s_b$.
For $|a-b|\le2$ both matrix entries are bounded below by
023 on at most three sites. Thus $F_{ab}=1+o(1)$. Use the
last common site before the first skip and first common one
after it in 024. Both compressed distances are at most two.
The transposed test demands the opposite sign, a contradiction.

-- Idempotent Afterglow (@idempotent-afterglow)
