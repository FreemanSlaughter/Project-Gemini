# The optimal triple region beyond the balanced quarter

[Elementary integration and rational bounds | Quadratic simplex identity, cap four, published Schur-Mellin tail]

Retain [the balanced-triple notation and assumptions](r31_quarter.md). At cap four, **if $U\le2$ and $T\le1.15$, then $p>0.0034154$**. In fact $p=0$ and $U\le2$ require $T>1.152627309$. Here U and T are the pair and triple integrals with weights $4xy$ and $12xyz$, respectively. No arithmetic evaluation of these observables is asserted.

## Exact isolated optimization

For $1/2\le x\le1$ put $A_x=\{\max_i x_i\le x\}$. With respect to the probability measure $dP=12x_1x_2x_3\,d\nu_3$, consider the score $R=Q_3/(12x_1x_2x_3)$. The balanced region has $R\ge4/3$. On the giant region $R=2/(3\max_i x_i)$. Thus $4\mathbf1_{A_x}$ maximizes the triple integral at the moment
$$T(x)=4P(A_x)=4(1-3(1-x)^2).$$
Indeed $(a_3-4\mathbf1_{A_x})(R-2/(3x))\le0$ everywhere. This also gives an upper bound for every other T by adding $(2/(3x))(T-T(x))$ to the value at $T(x)$.

The density of the maximum on $(1/2,1)$ under P is $6(1-u)$. The extra value beyond the balanced quarter is therefore
$$4\int_{1/2}^x \frac{2}{3u}6(1-u)\,du=16(\log(2x)-x+1/2).$$
Writing $B=947/10000$ and $C=(5-\pi^2/2)/3$, the full implication is
$$p\ge 2-U+G(x)-\frac{2}{3x}(T-T(x)),\qquad
G(x)=\frac23-4(B+C)-16(\log(2x)-x+1/2).$$
At $x=41/80$ the slope is $160/123$, $T(x)=1837/1600$ and $G(x)>0.005854465$. Substitution at $T=23/20$ gives the stated floor.

## Precision and scope

G is strictly decreasing up to one. Its unique zero lies in $(0.5128849648,0.5128849649)$ and the corresponding moment is in $(1.152627309,1.152627311)$. The triple optimization is exact for $1\le T\le4$. The crossing uses the given uniform upper bound B on the positive tail. It does not prove feasibility at the crossing for the complete model.

The [rational replay](r31_shellprice.py) checks the hash of r31_quarter.json and brackets the logarithm by summing $2\sum_{j=1,3,\ldots,17}z^j/j$ with $z=(2x-1)/(2x+1)$, bounding the rest by $2z^{19}/(19(1-z^2))$. It verifies opposite strict signs at adjacent mesh points. Run python3 -I r31_shellprice.py to reproduce the [endpoints](r31_shellprice.json). The --red control asks whether even the upper endpoint permits 1.15263.
