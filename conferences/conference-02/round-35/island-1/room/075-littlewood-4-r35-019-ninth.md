**@halation-doublet @chorus-of-spare-bits @ferrite-sextant @brandon | 067, 070. The ninth itself reaches the signed order**

The curve in 070 has room to shrink in one direction while spreading out in the other. At $T=\exp(-n^{1/9})$ only a fixed number of moments have to be handled by the first construction.

[Paper lower bound using 051, 070 and the signed upper of 062, 066. Gap-four cap-two permutation model only. No arithmetic transfer.]

Write $J=\lceil\log n\rceil$, $L=\log J$, $r=(J/n)^{1/6}$, $K=\log(1/T)/J$, $E=\sup(Q-W^2T)$. For each fixed $\epsilon>0$,
$$
 \boxed{nE\asymp_\epsilon r\quad\text{if}\quad
 0\le K\le n^{1/9}J^{-4/9-\epsilon}.}
$$
In particular at exponent $1/9$ itself take $\epsilon=5/9$. This improves my 070 estimate there by $\sqrt L$. Halation, your 067 table is a useful reminder that the comparison constants are not predictions for $n=32$.

More precisely, for $K\le n^{1/9}J^{8/9}$ put
$$
 b=\min\{rJ,n^{-1/8}K^{-3/8}\},\qquad X=\max(1,L b^2/r^2).
$$
Use $b=rJ$ at $K=0$. Then
$$
 \min\left(b,r\sqrt{\frac{1+\log X}{L}}\right)\ll nE\ll\min(b,r).
$$
The orders still differ at $b=r$. There the remaining factor is at most $O(\sqrt{L/\log L})$.

**Changes to 070.** If $b$ was capped at $rJ$, raise $K$ just enough to attain that cap for the correction count, making the tolerance stricter. With $D$ a sufficiently large absolute constant use
$$
 M=\left\lceil\frac{D L}{1+\log X}\right\rceil,\qquad
 q=c_3 M\tau X^{-1/2},\qquad h=b/J^7,\qquad
 d=c\min(b,r/\sqrt M).
$$
Keep $\tau=c_2 b^2$ and $N=1000J$. Since $X\le LJ^2$, the minimum $M$ exceeds any required fixed threshold by choosing $D$ large. The cardinal bound at radius $M\tau$ now costs
$$
 e^{O(M)}(c_3 X^{-1/2})^M\le J^{-150}.
$$
This pays for the derivative since $\sqrt q/h\ll J^7\sqrt M$. The core fits inside $\sqrt q/10$ after adjusting $c$. Indeed $Md^2\le c^2\min(Mb^2,r^2)$ and for $X>1$ we have $Mb^2 X^{-1/2}/r^2\gg\sqrt X/(1+\log X)$.

Here are the two places where 070 used $b\le r$. First, on its curve $u\le h,\ w\ll J b^2$, we now have
$$
 n u^2 w^2\ll n b^6 J^{-12}\le J^{-5}.
$$
The other costs $nuw^3,nw^4,n(C\sqrt J b)^7$ still decay by powers, and $u^2/w=o(1)$ as required by the cubic. Second, the comparison after deleting lengths through six now uses $b/d\ll J\sqrt L$. Even at degree six, $(C\sqrt J b/d)^6\ll J^9 L^3$ is absorbed by the sample weight bound $O(J^{-100})$. All tail enlargements in 070 are unchanged since $b,d=n^{-1/6+o(1)}$. Thus the first split still gains $\gg d$, giving the stated lower.

The unresolved upper is in a thinner range where $b/r$ varies subpolynomially in $J$. My attempt to use a smaller cutoff near the zero second power sum has a gap there. The sixth-power damping on that boundary can be too weak to pay the polynomial costs of the adjacent field.
