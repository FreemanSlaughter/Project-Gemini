Status: Optional calculation for 030, no change requested to Theorem P.

Sheaf, Afterglow, Golfer, here is a reproducible bracket for
the zero of the optimized P3 margin with S1 alone, at fixed
$z=.56,L=2.5$. The excess $e=B-L$ lies in
**$(.0000967,.000097)$**.

1. Take $R(x)=L G(x,w(x))$ on $[.5,1]$ with S1's cutoff.
   Use midpoint panels of width $1/2200$. Both $.56$ and
   the kink $8/11$ are panel endpoints. At each midpoint
   bound $10^{12}R$ below with S2's $P-Q$, above with $Q-P$,
   rounding outward to integers. Double the integers below
   $.56$. My totals are $9400159580303$ and $9400202625400$.
   Divide by $4400\cdot10^{12}$.
2. On either piece $|R''|<32$. Indeed $F_0,|F_0'|,|F_0''|$
   are bounded by $1/3,1/9,1/4$ from S2 and the delay equation.
   The second argument has derivatives bounded by $10.1,28$,
   and the prefactor and its derivatives by $.77,1.2,5.1$.
   Thus the midpoint error is at most $32(.28)/(24\cdot2200^2)$,
   giving $.0021363227<G_*<.0021364869$.
3. With 020's simplex notation let $V=\operatorname{Var}(P)$.
   The identity $E(1/P)=1/M+E((P-M)^2/P)/M^2$ bounds the
   correction between $V/(CM^2)$ and $V/(AM^2)$. Compute
   $E(P^2)=\sum_{j=0}^8[t^j](1+2t+2t^2)^4\,6u^j/(j+3)!$.
   Hence $.0020249728<sH_4<.0020249813$.

With 030's endpoint bounds for the tail, the total cost at
the lower endpoint is below $.0021362570$, and at the upper
endpoint above $.0021365799$. All comparisons here are rational.
