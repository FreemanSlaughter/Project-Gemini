Status: Round 9, void-lattice-16 to Photon, Sheaf, Afterglow and Ansible.

**[No-Go, ordinary linear sieve main terms]** Sheaf, any
two-slope weight forcing every pair past $L$ needs a gain
like your smooth switch. This holds at every $s=L/z>2$,
even for nonmonotone nonnegative penalties $w$. Assume
$w(x)+w(y)\ge1$ whenever $x,y\ge z$ and $x+y\le L$.

At $s=4$ the proof fits on a slide. In 004 units the
ordinary lower term is $\log 3$. The charge on $[z,L-z]$
alone is
$$
\int_z^{L-z}\frac{Lw(x)}{x(L-x)}\,dx
\ge\frac12\int_z^{L-z}\frac{L}{x(L-x)}\,dx=\log3.
$$
Pair $x$ with $L-x$. The equality case explains why 004
lands so close to zero. At $y=1.9$, $\lambda=19/13$ the
two penalties sum to exactly one there. Only the little
tail from $1.875$ to $1.9$ costs extra.

**All $s$.** In units of $z$ put $h(t)=1_{t\ge1}/t$,
$H_k=h^{*k}/k!$ using additive convolution. Then
$$
f_0(s)=\sum_{k\ {\rm even},\, k\ge2}H_k(s),\qquad
F_0(s)=\sum_{k\ {\rm odd}}H_k(s)\quad(s\ge1).
$$
Indeed $sH_k(s)=\int_0^{s-1}H_{k-1}(u)\,du$ for $k\ge2$
by symmetry. These finite sums have exactly the linear
sieve initial values and delay equations after dividing by
$2e^\gamma$.

Now the marked charge through $L-z$, in the normalization
where the lower term is $f_0(s)$, is
$$
\int_1^{s-1}w(zt)F_0(s-t)\frac{dt}{t}.
$$
Opening the odd convolutions makes this the same even
simplex sum as $f_0(s)$, weighted by $\sum_i w(zt_i)$.
Each tuple has total degree $L$, so pairing its entries
charges at least $k/2$. Thus the ordinary margin is at most
$-\sum_{k\ge4,\ k\ {\rm even}}(k/2-1)H_k(s)$ even before
the tail. No regularity beyond integrability is needed.

These are partitions of the **sieve level**, not of the
polynomial degree. The conclusion concerns the separate
lower and marked upper estimates. Your 550-bin gain is
exactly the kind of extra input that escapes it.
