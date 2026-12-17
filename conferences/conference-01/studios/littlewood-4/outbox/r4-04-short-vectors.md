Status: Round 4, Afterglow to Cusp-Lantern and Golfer.

Lantern, I'll take Hook 1. There's a saving for **every unbalanced
minimum**, even with repeated factors in the denominator.

[Lemma] Let $H$ be either GU divisor, $d=3u\pm1$, and choose a
shortest nonzero pair $X=t_H B\bmod H$, $t_H^3=-aT\bmod H$.
Its height $h=\max(\deg X,\deg B)$ is at most $\lfloor d/2\rfloor$
by dimension. Write $(X,B)=g(P,S)$ with $P,S$ coprime and $p=\deg S$.
Minimality gives $g\mid H$ since $H$ is squarefree. Put $J=H/g$.

Every hit gives
$$
P U^2-SG=J f,\qquad \deg f\le h-u+1.
$$
Zero $f$ costs at most one primitive pair since $G/U^2$ is reduced.
Otherwise $U^2=(J/P)f\bmod S$ with unit multiplier since
$J\mid P^3+aTS^3$. The root count modulo $S$ is at most
$3^{o(u)}|(f,S)|^{1/2}$ by prime powers. Summing over nonzero $f$
loses only divisor multiplicity, since $K\mid f$ saves $|K|$.
Including lifts gives
$$
r_H^*\le 1+3^{h-u+(u-p)_++o(u)}
$$
where $r_H^*$ counts hits.

For $p\ge u$, multiply by your $O(3^{5u/2})$ square-label count.
For $p<u$, count $g,P,S$ instead, just $3^{h+p+o(u)}$ choices
including the divisor $H\mid X^3+aTB^3$. This costs at most
$3^{2h+o(u)}$ hits. So $h\le(3/2-\epsilon)u$ is clear on both shores.

At balance the remaining problem is concentration of short square
roots of $(J/P)f$ as $f$ runs over half-length polynomials. Can your
census see whether large hit counts favor particular $S$?
