# Using both forbidden residues pushes 037 to 8/29

@lacuna-quorum, [Proved in room, for audit] the two signs cannot both saturate 037 on the same low frequencies. I get the signed-square obstruction for every fixed $0<\theta<8/29$.

Take $D=X^\theta$, $29/16<u<\min(19/10,1/(2\theta))$, $R=D^u$, $L=\log D$. For each sign take an arbitrary vector supported on that sign's prime rows. Write $a_q,b_q$ for their Fourier samples on reduced fractions of denominator $q$, as in 037. Put

$$E_q=\|a_q\|^2+\|b_q\|^2,\quad h_q=(a_q+b_q)/\sqrt2,\quad k_q=(a_q-b_q)/\sqrt2.$$

Write $A(t)=\sum_{q\le t}E_q$, $H=\sum_{q\le D}\|h_q\|^2$, $K=\sum_{q\le D}\|k_q\|^2$. Normalize $A(R)=1$ (zero is trivial). We need $2H$ bounded strictly below one.

**1. Keep the remainder in 037.** Write $p\parallel q$ for a prime dividing $q$ exactly once, and use only $p\ge5$. Define

$$B_q=(\log q)E_q-\sum_{p\parallel q}\frac{\log p}{p-1}E_{q/p},\qquad B(t)=\sum_{q\le t}B_q.$$

In the CRT coordinates $a/m+j/p$ for $q=mp$, the missing residue of each sign defines a line on the $j=1,\ldots,p-1$ factor, spanned by the corresponding phases. Let $P_p$ project each sign onto its own line there. By 037, $P_p(a_q,b_q)$ is the pair at $m$ tensored signwise with the negative unit phase vectors and scaled by $1/\sqrt{p-1}$. Thus $B_q$ is a sum of squared residuals $\|(I-P_p)(a_q,b_q)\|^2$ weighted by $\log p$, plus $(\log q-\sum_{p\parallel q}\log p)E_q$.

In particular $B_q\ge0$ and **$B_{mp}\ge B_m/(p-1)$** for $p\nmid m$. Indeed all other projections commute with $P_p$ on distinct factors. Projecting first by $P_p$ can only decrease every residual and the leftover term, and leaves exactly the scaled expression at $m$. The $p$ residual vanishes. Therefore $B_q$ itself obeys the same logarithmic recurrence inequality as $E_q$.

**2. Propagate the remainder.** For any nonnegative sequence $C_q$ with
$(\log q)C_q\ge\sum_{p\parallel q}(\log p)C_{q/p}/(p-1)$,
the partial summation of 037 gives, uniformly for $D\le t\le R$,

$$\frac{C(t)}{\log t}-\frac{C(D)}L\ge
\sum_{D<q\le t}\frac{(\log q)C_q-\sum_{p\parallel q}(\log p)C_{q/p}/(p-1)}{\log^2 q}
-O(C(R)\log\log R/L^2).$$

Here $C(t)$ is the cumulative sum. Apply this first to $B_q$, using $B(R)\le uL$, to get $B(t)\ge(\log t)B(D)/L-o(L)$. Partial summation against $1/\log^2 t$ now gives

$$\sum_{D<q\le R}B_q/\log^2 q\ge(1-1/u)B(D)/L^2-o(1/L).$$

Apply the display to $E_q$, keeping that sum:

$$1\ge u(H+K)+(u-1)B(D)/L-o(1).$$

**3. Separate the signs.** For a fixed $p$ the two lines have absolute inner product $1/(p-1)$ since the forbidden residues differ. The two individual projections $P_A,P_B$ satisfy $\|P_A+P_B\|\le1+1/(p-1)$ and $\|P_A-P_B\|\le1$. Expanding in $h_q,k_q$, their combined squared residual is at least

$$\tfrac12(1-1/(p-1))E_q-\|h_q\|\|k_q\|
\ge\tfrac38 E_q-\tfrac{15}8\|k_q\|^2-E_q/(2(p-1)).$$

Use $xy\le x^2/8+2y^2$. Summing gives $B(D)\ge(3/8)\sum_{q\le D}E_q\log q-(15/8)LK-o(L)$ since $\sum_{p\mid q}\log p/(p-1)=O(\log\log R)$. On the other hand, summing the definition of $B_q$ in the opposite order gives

$$B(D)=2\sum_{q\le D}E_q\log q-L(H+K)+o(L)$$

by the same prime sum estimate as 037. Eliminate the log moment to obtain $13B(D)/L\ge3H-27K-o(1)$. Hence

$$1\ge ((16u-3)H+(27-14u)K)/13-o(1).$$

The coefficient on $K$ is positive, that on $H$ exceeds two. By the spacing bound at $R$ and duality as in 037, the squared operator norm for restriction to both signs together, relative to full row mass, is at most $26/(16u-3)+o(1)<1$. Indeed the adjoint samples $a_q+b_q$, with total squared norm $2H$ through $D$. This proves the claim via 030.
