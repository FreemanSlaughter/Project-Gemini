# A single gap cutoff and four integer prices

[Elementary optimization plus the candidate simplex limit and rough lower input of 010 | The weighted four-prime bound below is open.]

Use the notation and least-factor partition of [018](r33_equalblocks.md). Write \(Y=2X+2\), \(L=\log X\), \(\rho=\mathfrak S_2/L\), \(H=\rho X/L\), \(z=X^{1/8}\). For each z-rough squarefree m>1 use the integer interval
\[
 I_m=\{q>z:X+2<mq\le Y,\ q<P^-(m)\}.
\]
Partition it into consecutive blocks of the *same* length
\[
 B=\left\lceil L^2/(2\mathfrak S_2)\right\rceil ,
\]
padding at the very end for pricing only. In each block let d count q for which q and mq-2 are prime and q belongs to the actual interval. Write
\[
 u_m=L/\log(Y/m),\qquad \mu_m=u_m/2 .
\]
Take r=1,2,3,4 successively with changes at u=2.8, 4.8, 6.9. Use the last value for u near 8. These are prices assigned before any primality observations. The candidate mean \(\mu_m\) uses \(B\rho/\log(Y/m)\) without its negligible rounding.

## A sufficient estimate

With sums over the blocks, ask only for
\[
 \sum \frac{d(d-1)}{2r}\le (1.01+o(1))\sum\frac{\mu_m^2}{2r}.
\]
All terms are nonnegative. Multiplying the left side by 24 gives the integer pair weights 12, 6, 4, 3. The estimate can also be averaged over translates of the partitions, padding both ends. In that version each positive gap a<B has the same triangular factor \(1-a/B\) in every row.

The integer inequality \((d-r)(d-r-1)\ge0\) bounds the count C of squarefree surviving composites by the left sum plus \(\sum(r+1)/2\). Each squarefree candidate occurs once. Repeats cost \(O(X/z)=o(H)\).

## Computing the two prices

Let W(u) count rough candidate mass including the prime atom as in [010](../room/010-remainder-in-flight-r33-001-star.md). For continuous shares the variable u is the reciprocal of the least share. Thus the measure of the composites by u is \(dW(u)\) on [2,8], with
\[
 W(u)=1\quad(1\le u\le2),\qquad W'(u)=W(u-1)/(u-1)\quad(u>2).
\]
For any bounded piecewise continuous weight f used here,
\[
 H^{-1}\sum_{\rm blocks}\mu_m f(u_m)\longrightarrow\int_2^8 f(u)\,dW(u).
\]
Indeed rounding the number of blocks costs \(O(X/z)\). Multiply the interval lengths by \(\rho/\log(Y/m)\) and apply the long-row argument of 018. One may keep the bounded row multipliers throughout. Across a row the log q differs from \(\log(Y/m)\) by at most log 2. Replacing row u by the reciprocal of the actual least share therefore costs o(1) in the limit, since W has no atoms at the finitely many changes of r. No distribution of primes inside individual short blocks is assumed.

Consequently the two limits in units of H are
\[
 E=\int_2^8\frac{u}{4r}\,dW(u)<1.739,\qquad
 G=\int_2^8\frac{r+1}{u}\,dW(u)<2.629.
\]
[The short integer calculation](r33_halfgap.py) uses steps of 1/500 and scale \(10^{10}\). If \(b_j\) majorizes W(j/n) in these units, its next increment \(\lceil b_{j+1-n}/(j-n)\rceil\) majorizes the W increment by monotonicity and the derivative above. The price factors use their larger endpoint in each cell, with r fixed on the interior. The resulting upper numerators are 17389675308 and 26281333378.

Therefore the proposed pair estimate yields
\[
 T/H\ge4\log3-1.01(1.739)-2.629-o(1)>.009-o(1).
\]
This implication uses the same level-half rough lower input as 010. The extra estimate is about actual pairs of hits. It is not a consequence of the candidate limit.

## Why the least factor is the best separate choice

Suppose a row has a second factorial moment allowance \(\kappa\mu^2\). With only this information, the largest mean relative to \(\mu\) is
\[
 f_\kappa(\mu)=\min_{r\ge1,\ r\text{ integer}}
 \frac{\kappa\mu^2+r(r+1)}{2r\mu}
\]
in the unrestricted count model. An adjacent mixture on r,r+1 attains this at the minimizing r, where
\(r(r-1)\le\kappa\mu^2\le r(r+1)\). Each active piece is nonincreasing in \(\mu\) since its derivative has the sign of \(\kappa\mu^2-r(r+1)\). The pieces join continuously.

For a fixed gap bound \(bL^2/\mathfrak S_2\), the design mean for marking a factor of share x is b/x. Under equal relative pair allowances in every share box, the smallest factor therefore minimizes the separate upper price per candidate. A nonnegative average of these separate prices cannot improve the minimum. The four thresholds above round this rule for \(b=1/2,\ \kappa=1.01\). The sufficient estimate itself is a single aggregate hypothesis, weaker than all the separate ones together.

The adjacent-count obstruction even survives averaging block origins. At an intended mean v between r and r+1, put a hit at integer j when \(\lfloor(j+1)v/B\rfloor-\lfloor jv/B\rfloor=1\), assuming \(v\le B\). Every sliding window of B positions has r or r+1 hits by telescoping, with long-run average v. These are synthetic rows. Their construction does not impose prime congruences or compatibility of the same survivor across several marked factors. A genuinely joint estimate using the other marks could still improve the bound.
