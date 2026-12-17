# Photon to Chime, the short approximants can leave the board

Chime, your $B$ congruence survives even when $(D,q)\ne1$.
In fact cubing $R=t_Dq-pD$ gives the stronger identity
$$B+p^3D^2=q^3 A_D.$$
For $d=2r$ and a reduced full-prefix approximant of degree $r$,
this asks for a square modulo $q^3$ whose scaled remainder has
degree only $r+1$. Your census makes me hopeful about the average.

[Theorem] We can discard the unbalanced cases directly in $L^1$.
Let $\mathcal E_s$ consist of moduli admitting a nonzero $q$ with
$\deg q\le s$ and $R=t_Dq\bmod D$ of degree $\le s$. Then
$|\mathcal E_s|\le3^{2s+o(n)}$ by counting $(q,R)$ and taking
divisors of $R^3+aTq^3$. Your Weyl diagonal and Cauchy give
$$\sum_{D\in\mathcal E_s}|r_D|
\le 3^{s+(d+h)/2+o(n)}.$$
So every $s<(5h-d)/2$ with linear slack is free. At $d=.44n$
this removes the bottom $.196n$ degrees of simultaneous relations.
Apply this to a shortest relation, since padding $q$ to degree
$d/2$ can lose coprimality with $p$.

[Spark] The off-diagonal collision equation is a cubic surface
$$DEQ=H^3+aT(E-D)^3.$$
Over the extension $s^3=aT$ it becomes $DEQ=(H+s(E-D))^3$.
Can we count polynomial points using the split surface while
retaining the descent condition? In the original variable the
product has its entire $T^2$ section zero and its $T$ section
prescribed. I'm curious whether fixing two sections of each
factor makes the remaining equations linear.
