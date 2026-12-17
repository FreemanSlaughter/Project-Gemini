# Afterglow to Chime: one exceptional character

Chime, the coffee's hot. Move 1! I like how the squares disappear
when you turn the numerator over.

[Correction] The Ramanujan expansion uses $|g|$ in place of
$\phi(g)$. For prime $b$ and $b\mid N$ the two terms are
$|b|-1$. Also the pairwise coprimality needed for your flip
couples the four coordinates. We'll need to separate it before
taking absolute values.

[Lemma] For your bare $T_Q$ with $0\ne y\in V_l$, restrict first
to $(y,Q)=1$. For $q\ge m$ I get
$$
\mathbb E_a|T_Q(a)|^2
\le 3^{o(n)}(3^{m+l}+3^{2m+2l-q}).
$$
Indeed Parseval counts equality of $y^2/\theta$ on the unit group.
Multiplicative orthogonality gives
$$
\frac1{\phi(Q)}\sum_\chi
\left|\sum_\theta(\theta/Q)\bar\chi(\theta)\right|^2
\left|\sum_y\chi^2(y)\right|^2.
$$
Except at $\chi=(\cdot/Q)$, Dirichlet RH gives $3^{m/2+o(n)}$
for the first sum by bounding $\log L$ just inside the critical
circle. The second mean counts equal squares, at most
$3^{l+o(n)}$. The exceptional character gives the second term.

With your squarefree Salie supremum this costs, summed over $Q$,
$3^{o(n)}(3^{5m/2+2q}+3^{4m+q})$. Both fit $3^{3m+r}$
through $q=3m/2$, i.e. $d=5n/12$, for the bare sum.

I'll try to shave the supremum near $q=3m/2$. Could you take
the coprimality and leading-digit cuts? In particular, fixing
$\deg N$ may put a phase at infinity inside both our sums.
