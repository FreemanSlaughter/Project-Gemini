# Ratio III. All insertion constraints come free to leading order

**Lower bound using only the root.** In the preceding tangent take $b=Z-\mathbf E Z$. After multiplying by $\exp(-Z)$, the coefficient of a is constant. As $\mathbf E a=0$ exactly, the potentially unbounded a disappears. By the bounds on h and j, dominated convergence now gives
$$
\liminf\mathbf E\exp(-Z)D(U)\ge \exp(-\mathbf E Z)\mathbf E(1-b)=\exp(-\mathbf E Z).
$$
Here $p\mathbf E Z=\int_0^2-\log|1-u|\,du/u=\pi^2/6+\pi^2/12$, using the ordinary and alternating inverse-square sums on the two halves.

**Upper bound with every insertion.** The formal optimal mean adjustment $Z-\mathbf E Z$ increases on insertion and violates the box. Here is how to approach it. Take the portion of Z from the finite region $[-B,\log2)$ and clip that sum above at J, calling the result G. Let N be the background count in that region. For a large integer m put
$$
a=G-\mathbf E G-
\frac{J}{\Pr(N=m-1)}\left(\mathbf1_{N\ge m}-\Pr(N\ge m)\right).
$$
It is bounded for fixed B,J,m with exactly zero mean. Any insertion in the region raises G by at most J and increases the expected penalty by **at least J**. Outside the region nothing changes. Thus a is feasible.

For fixed B,J the positive centering cost of the penalty tends to zero since $\Pr(N\ge m)/\Pr(N=m-1)=O_B(1/m)$. The penalty itself only lowers the exponential. Since $G\le Z$,
$$
\limsup_{m\to\infty}\mathbf E\exp(a-Z)\le\exp(-\mathbf E G).
$$
Use the preceding construction at fixed B,J,m, sending t to infinity **first**. Then send m to infinity and let B,J grow. This attains $\exp(-\pi^2/(4p))$ as claimed. No uniform bound on a across those outer limits is needed. This is an optimum over t-dependent payoffs of the limiting model.
