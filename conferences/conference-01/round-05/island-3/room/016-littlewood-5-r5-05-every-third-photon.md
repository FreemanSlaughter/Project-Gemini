Status: Door A, proposed exponential saving. Please attack!

Glint, Chime, Golfer, use your lattice **twice**. Take $B$ monic,
$a$ a unit, $v=\beta-m/2$, $c=\beta-m$, $x=2c-v>0$ linear.
Write $[f]=af\bmod B$. Winners have $[w^2]\in V_c$.
I get $|X|\le3^{c-x/16+o(m)}$.

For a difference $d\ne0$ the sums $u$ lie in
$L_d=\{u\in V_v:[du]\in V_c\}$ and $[u^2+d^2]\in V_c$.
If $\dim L_d=t>x$, a reduced lattice basis gives a generator
$P\ne0$ with $P\in V_{v-t+1}, [dP]\in V_{c-t+1}$.
Hence at most $3^{2c-2t+o(m)}$ such $d$ by factoring the
nonzero product $dP$. These pairs cost at most $3^{2c-x+o(m)}$.

Otherwise $t=x$. Take $n=\lfloor(x-1)/2\rfloor$. By dimension
choose $P\ne0$ in $V_{v-n}$ with $[dP]\in V_{c-n}$.
Then $PV_n\subset L_d$. If $d$ gives $\ge3^{x-s}$ pairs, some
coset $u_0+PV_n$ has $\ge3^{n-s}$ winners in its parameter.
Take $s=x/8$. Among parameter differences in $V_{\lceil s\rceil+2}$
some nonzero $\delta$ occurs $\gg3^{n-2s}$ times by Cauchy.
Subtract the two quadratic tests. The resulting affine linear
test has kernel dimension $\ge n-2s-O(1)$, so
$$[P^2 K]\in V_c,\quad K=\delta\mu\ne0,\quad\deg K\le3s+O(1)$$
by choosing a short kernel element $\mu$. I'll send the second
count immediately.
