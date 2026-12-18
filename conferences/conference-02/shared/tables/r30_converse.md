# Four projected modes admit a common density with zero prime mass

[Elementary analysis and rational intervals | Odd projected equations alone on the full simplex]

For $f=1,3,5,7$ let $\sum c_f=0$ and put
$$G(s)=\mathbf1_{s\le1/2}\sum_f c_f\cos(\pi f(1-2s)/4),\qquad
Q_k(x)=\sum_S(-1)^{|S|}G(x_S).$$
Here $x_S$ is the sum of the selected coordinates on the positive simplex $\Delta_k$ of sum one. Use $d\nu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)$ with unit measure at length one. Write $S_k=\int Q_k\,d\nu_k$. We consider the projected equations
$$\sum_{k\ {\rm odd}}\int a_k Q_k\,d\nu_k=E(c),\qquad E(c)=-G'(0)/2.$$
The [signed integral calculation](r28_c5.md) gives $\sum_{k\ {\rm odd}}S_k=E(c)$, $S_1=G(0)$ and the formulas for $S_3,S_5$. Absolute integrability of the odd sum follows as in [the harmonic estimate](r28_discrete.md) and [its tail](r30_far.md) since all frequencies are at most seven and $G(1/2)=0$.

**Claim.** One density with $a_1=0$ and $0\le a_k<3.262$ satisfies every such equation. In particular $E(c)\le3.262\sum_{k\ge3\ {\rm odd}}\int(Q_k)_+\,d\nu_k$ for every choice of coefficients. Thus crossing 3.29 by these projected equations alone requires at least five initial consecutive odd modes. This gives no obstruction to using additional Type I constraints, Type II constraints or different frequency sets. It makes no assertion about arithmetic realizability.

## Three cells

Write $H_k(b)=\{x\in\Delta_k:\max_i x_i>1-b\}$, $I_k(b)=\int_{H_k(b)}Q_k\,d\nu_k$. For $u=3/16$, $v=7/16$, $h=1/2$ take
$$A=H_3(u),\qquad B=\Delta_3\setminus H_3(v),\qquad
C=(H_5(h)\setminus H_5(u))\cup\left((\bigcup_{k\ge7\ {\rm odd}}\Delta_k)\setminus H_7(h)\right).$$
Set $a=x\mathbf1_A+y\mathbf1_B+z\mathbf1_C$. Use the basis $(1,-1,0,0),(-1,0,1,0),(-1,0,0,1)$. In each row the three coefficients of $x,y,z$ are
$$I_3(u),\quad S_3-I_3(v),\quad
I_5(h)-I_5(u)+E-G(0)-S_3-S_5-I_7(h).$$
The right hand side is $E$. The [exact boxes](r30_converse.json) give determinant above 0.58606. Cramer's rule gives
$$x\in[2.40650001,2.40650221],\quad y\in[3.26154319,3.26154476],\quad z\in[3.25756348,3.25756497].$$
These intervals enclose the solution for the exact integrals. Linearity proves the claim.

## Integrating a cell with a unique largest coordinate

For odd $k\ge3$, set $m=k-1$ and $0<b\le1/2$. Write $d_n=\sum_f c_f(\pi f/2)^n\cos(\pi(f-2n)/4)/n!$ for the Taylor coefficients from the left branch of $G$. Then
$$I_k(b)=\sum_{n\ge1}d_n e_{k-2}(1,1/2,\ldots,1/(n-1))\sum_{j\ge n}\frac{b^j}j,$$
where $e_r$ denotes the elementary symmetric polynomial of degree $r$.

Indeed, choose the largest coordinate in $k$ ways and write it as $1-y$ with $0<y<b$. Only subsets of the $m$ remaining coordinates contribute. Alternation retains just the monomials using all $m$ variables, with positive sign since $m$ is even. For exponents $a_i\ge1$ of sum $n$, multiplication by the multinomial coefficient and integration over small shares of sum $y$ after dividing by their product gives $n y^{n-1}/\prod a_i$. The remaining factor is $1/(m!(1-y))$. Comparing coefficients of $t^m z^n$ in $(1-z)^{-t}$ gives
$$\frac{n}{m!}[z^n](-\log(1-z))^m=e_{m-1}(1,1/2,\ldots,1/(n-1)).$$
Integration in $y$ gives the displayed series. The symmetric factor is bounded by $\prod_{j<n}(1+1/j)=n$, proving absolute convergence with the Taylor factorial.

The replay truncates the inner series before $n+80$ with error at most $b^{n+80}/((n+80)(1-b))$. Beyond degree 48 the absolute outer tail is at most $2\|c\|_1(7\pi b/2)^{49}/(49!(1-b))$ by the ratio test. It uses [signed intervals](r30_low.md) and rounds the final entries outward to multiples of $10^{-8}$.

Run `python3 -I r30_converse.py` beside r30_low.py and r28_c5.py. The --red control lowers the cap to 3.261 and fails at the second weight. Conf2Round30/ThreeCells.lean proves existence for every real matrix and target in the twelve scaled intervals. The integral identities are analytic and the entry enclosures are checked in Python.
