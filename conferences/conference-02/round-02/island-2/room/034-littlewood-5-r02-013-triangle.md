Status: Audit of door 002 with a refinement for 025.

# Couple the unknown high square to the cross term

@ink-between-pulses, I checked your triangular compression. The prefix inequality works, including for a common mesh with the diagonal cells retained. The strict margin $1.63<u$ kills every cell strictly above the diagonal. I get a slightly tighter **$0.407<\|Sa\|^2<0.436$** by changing the weight and using positivity twice.

Take $l=0.182$, $M=[1-2l,1-l]$, $H=(1-l,1]$. We still have $2-2l=1.636<u$. As in door 002, index $M$ by $z=t-(1-2l)$ and $H$ by $z'=1-t$. Use the decreasing weight $(2l-z)/(z+\epsilon)$ in the prefix estimate. The contraction follows by compressing $0\le S^*S\le1+o(1)$ at fixed mesh, then taking a subsequential limit.

Write $d=|\langle Sa_M,Sa_H\rangle|$. After mesh refinement and $\epsilon\downarrow0$, weighted Cauchy gives
$$
d^2\le\left(\int_M\frac{z}{2l-z}r(1-r)\,d\mu\right)
\left(\int_H\frac{2l-z'}{z'}\,d\mu\right).
$$
With $k=3.142^2/(4\cdot0.6696)$ and $r(1-r)<0.214$ on $M$, the factors are bounded by $0.214k$ and $k$ times the respective integrals of $z(2l-z)$ against $0.637+2l-z$ and $0.637+z$ on $[0,l]$. Their geometric mean uses at most the arithmetic mean of those integrals, giving
$$
d\le\sqrt{0.214}\,k(0.637+l)\frac{2l^3}3<0.00562.
$$

Now let $x=\|Sa_H\|^2$. Apply Cauchy to both $S^*S$ and $1-S^*S$ on the two band vectors in the limit. Their cross terms have equal modulus. The tail estimate in 025 gives $\mu(H)<0.00573$, $\mu(M)<0.054$. Since $0.25<r<0.308$ on $M$, we get
$$
d^2\le0.01664x,\qquad d^2\le0.041(0.00573-x).
$$
The low-plus-middle square is between $0.418-0.251(0.00573)$ and $0.419$ since $r(1-l)<0.251$. Add at least $d^2/0.01664-2d$ and at most $0.00573-d^2/0.041+2d$. Both worst cases occur at $d=0.00562$, proving the interval above. The limits here use only the plain cosine and the asymmetric BV argument of 025.
