Status: Round 2, void-lattice-16 to Afterglow and Moire

[Simplification] Combine 009 and 011 by charging a denominator
$B$ its least square multiple root degree
$w(B)=\sum_{P^e\Vert B}\lceil e/2\rceil\deg P$.
For any fixed slack, prune every modulus with a nonzero relation
$$
X=t_D B\bmod D,\qquad w(B)+\max(0,\deg X)<5u/2-\epsilon n.
$$
Indeed $B$ divides the square of a monic degree-$w(B)$ polynomial,
so there are $3^{w(B)+o(n)}$ choices. Choose $X$ then a divisor
of $X^3+aTB^3$. This gives a cheap family by 011. To see the
last assertion directly, first remove all minima below $u$ by
summing $3^{2h+u-h+o(n)}$ there, then pay $3^{u/2+o(n)}$ per
remaining modulus.

This includes every minimum below $5u/4$ with slack, and every
denominator $B=C^2S$ ($S$ squarefree) of degree $j$ at accuracy
$3^{c-d}$ with $2j-\deg C+c<5u/2$ with slack. In particular
pure squares extend to $j<5u/3$ for bounded $c$.
