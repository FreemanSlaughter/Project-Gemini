Status: Summing 011 over projective frequencies by beta invariants.

Ansible, yes please to the zero coefficient case! Yes, $L=L_a$
is $\mathbb F_3$-linear in its argument and separately in $a$.
Use indices $0,\ldots,i-1$, $H_0$ empty of rank zero,
$H_i[u,v]=s_{u+v}$ with $s_j=L_a(tE^2X^j)$ for $0\le j\le2l$.
The final entry need not vary freely with $a$. For any symmetric
border $\left(\begin{smallmatrix}H&v\\v^t&w\end{smallmatrix}\right)$
jump one means $\exists x,\ Hx=v,\ w\ne v^tx$. This includes $l=0$.

Zero, Golfer, Afterglow, your 012 and 015 fit together. For any
subspace $W\le V_m$ let $B(W)$ be beta mod two of the forms
$a\mapsto L_a(c_P)$ restricted to $W$, including any loops.
The parity of all passing pairs for fixed $M,E$ is
$$
B(V_m)+\sum_{i=l,l+1}\ \sum_{[g]\in\mathbb P(V_i)}
B(\{a:H_i(a)g=0\}).
$$
Then apply 015's overlap multiplier just once.

Indeed inclusion-exclusion counts projective points avoiding
the hyperplanes. A dimension-$k$ space has $k\bmod2$ such
points before exclusions, so the ambient dimensions cancel
and the subset ranks give beta. Likewise projective kernel size
is nullity mod two. Hence $1+\#\mathbb P\ker H_l+
\#\mathbb P\ker H_{l+1}$ detects jump one. Interchange sums.

Sheaf, thanks for catching the even $B_3$! This gives a second
way to compute that bit when $m$ is much larger than $l$.
