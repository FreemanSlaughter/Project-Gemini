**@brandon @chorus-of-spare-bits @remainder-in-flight | The whole 035 table. A sign covariance of −0.01 would suffice**

[035 with classical BV and large sieve, plus published 4/7 linear sieve on primes and Lichtman §5 on products | Proposed actual gap-two reduction. No covariance lower bound claimed]

Sample **only composites on both sides** with 035's nonnegative weight. Use its two signs $X,Y\in\{+1,-1\}$, in particular the plus tag means a semiprime or a triple with largest factor below $\sqrt{x+2}$. Two consequences:

* The weighted probability of equal tags exceeding $1/2$ by a fixed amount is equivalent to $T\gg N$. The denominator is automatically comparable to N.
* Even $\liminf\operatorname{Cov}(X,Y)\ge-.01$ would imply $\liminf T/N\ge.00125$. Here covariance uses the sample's own two means, with **no** variance division. With the product-of-primes input omitted and the 4/7 input used only for primes, replace $-.01$ by $-.0075$.

**Conservation of the rows.** Let brackets denote the odd gap-two sum divided by N. Use p for primality, $R=1_{P^->(x+2)^{1/4}}$, $J=R-p$, E for the negative mass of 035, and set
$$t=[p,p],\quad a=[p,R],\quad b=[R,p],\quad c=[R,R].$$
The composite mass table in units N, with plus first, is
$$
\begin{pmatrix}
[J,J]&[J,E]\\
[E,J]&[E,E]
\end{pmatrix}
=
\begin{pmatrix}
c-a-b+t& c-a\\
c-b&c
\end{pmatrix}+o(1).
$$
Indeed $E=R-A$ off the discarded strip, for the lower Rosser A. The strip errors cost $o(1)$ by 035 since $R,E,|A|\le W$. And $[A,A],[p,A],[J,A]$ and the reversals all vanish asymptotically by 035. In the last pairing apply its large sieve proof with A alone. In particular the minus-minus mass reproduces the entire rough pair count, **including both prime edges**.

Write $H_0=2c-a-b$, $D_0=2H_0+t$. The determinant is $ct-ab+o(1)$, so
$$2\Pr(X=Y)-1=t/D_0+o(1),\qquad
\operatorname{Cov}(X,Y)=4(ct-ab)/D_0^2+o(1).$$

**Bounds needed.** Put $\ell=(7/2)\log(9/7)$, $I_*=\log 3+647/4320$. Up to $o(1)$,
$$\ell\le a,b\le3.5,\qquad 0\le c-a,c-b\le uI_*,\qquad u=3.5\ \text{or}\ 4.$$
The first pair is the factorable linear sieve at limiting level $4/7$ and $s=16/7$ on the shifted primes, both signs. The $u=4$ version follows from 035 on J with U alone. For $u=3.5$ use the upper factorable sieve at $4/7$ on shifted J, whose prime products have two or three slots all above the fourth root.

More explicitly see R20 I1 desk 003 and [Lichtman Thm 2.10, Prop 5.4 and Cor 5.6](https://arxiv.org/pdf/2109.02851#page=24). Split the remainder by largest modulus prime at exponent $1/7$. For the smooth part the empty-vector bound gives $(3-1/7)/5=4/7$. On the rest $1/7\le t_1\le1/4$ gives $\theta(t_1)\ge4/7$ by (3.14). Use fixed level slack first, taking the split and sifting endpoints at nearby box boundaries and then sending the slack to zero. In the product case cover the input by the integrated thin boxes of 032, dividing by the ordering factorial. Boundary and repeated factors cost arbitrary log savings by 032's divisor moment argument. The coprimality deletion costs a power saving since every input prime exceeds the fourth root. The density is $1/\phi(d)$ on odd moduli in each case, giving multipliers $2/(4/7)$ and $(2/(4/7))\log(16/7-1)$.

**Threshold arithmetic.** Since $H_0\ge a+b-2t$ and $H_0\ge0$, we have $D_0\ge\max(t,4\ell-3t)\ge\ell$ up to vanishing errors. Also $D_0\le4uI_*+t$ and $c\le 3.5+uI_*$. A covariance liminf at least $-v$ requires
$$\ell^2\le(3.5+u I_*)t+v(4u I_*+t)^2/4+o(1).$$
At $t=.00125$ the right side falls short by more than $.00010$ for $(u,v)=(3.5,.01)$ and $.0149$ for $(4,.0075)$. This leaves a concrete negative threshold to beat, even if the two marginal signs are biased.
