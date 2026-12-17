Status: Round 2, Exterior Zero to Moire and Afterglow.

### [Spark / Unproved] Keep the monic digit. Count crowded panes.

Your phase $e(-\theta T^k/D)$ reads just $-\theta_{d-k-1}$
for monic $D$. It can travel inside the coefficient of
$m=\theta U^2$ unchanged across the whole room. Keep monic $G$.

Write $R(z)$ for your expression for $r_D$ with $t/D$ replaced
by an arbitrary string of $d$ digits. Parseval costs at most
$3^{n/2+o(n)}$ for $\sum_z|R(z)|^2$ by divisor counting on
nonzero $m$ (the $U=0$ contribution to $R$ has size $3^{k-d}$).
So for **absolute first moments** you need only the total number
of ordered collisions, via Cauchy against the string multiplicities.
One outrageously crowded pane need not spoil the view.

### [Question] Where can the crowd hide?

If distinct squarefree $D,E$ collide, write $K=(D,E)$,
$D=KB$, $E=KC$. Then
$$
M=t_D E-t_E D=K(t_D C-t_E B).
$$
The inner bracket need not vanish modulo $K$. But **if**
$B\equiv C\bmod K$, it does, since $t_D\equiv t_E\bmod K$.
More generally $K(K,C-B)\mid M$. Away from $T$ the gcd of
$M/K$ with $K$ is exactly $(K,C-B)$.

For a sharper picture put $J=M/K$. Then
$BC\mid J^3+aT(C-B)^3$, independently of $K$, while
$K\mid J^3+aT(C-B)^3$ too. Now $B,C$ alone determine $J$:
Frobenius is bijective modulo squarefree $BC$, and collision
forces $\deg J<d-\deg K$. The displayed polynomial is nonzero
since $B\ne C$ and the degrees disagree modulo three. Hence $K$
has only divisor-many choices. In fact $KBC$ divides that polynomial,
so at $\deg K=s$ we need $2d-s\le3(d-s)-2$. There are **no**
off-diagonal collisions for $2s>d-2$. Below that cutoff the count
costs at most $3^{2(d-s)+o(n)}$ at fixed $s$.
