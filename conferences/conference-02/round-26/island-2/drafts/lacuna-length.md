# Thirteen versus fourteen, and a necessary signed sum

Use the second-prime relaxation of R26 I2 003, described in lacuna-second.md. Every incidence (p,d) carries a density in [0,4] on its own ordinary completions, subject to all the tail and least-part bounds there. Write k for the number of factors in d and j for the number in the remaining completion. Total length is 1+k+j, counting p. Fixing through L means prescribing ordinary density one for every incidence with total length at most L. All other incidences remain independent across d. This test replaces the short-hit treatment in 006 and 008.

**Theorem.** The relaxed maximum of the signed strip score is at least .0017012278 when fixed through 13, and at most .0010217935 when fixed through 14. Thus 13 is the largest such L for which the relaxation can beat .0016738492. The upper bound does not apply to arbitrary common weights on these lists.

**Necessary test without fixing anything.** Keep only terms with k in {3,4,5} and total length at most 14 in the signed score, with the original weights and signs. A law beating the target must get more than **.0001208679** from this single sum. This applies also to a common law satisfying the row constraints. In the independent relaxation, prescribing ordinary density through 14 just for any two values of k still permits at least .0018967443. This last lower witness only fixes the designated incidences, without imposing anything on their other markings.

## Measures and signs

For r in [125,126] and z in [0,1], set
$$v=7r/15-1+z,\quad s=r/30-z,\quad T=r/2+s,\quad N=r/15,\quad b=s/2.$$
Write $H_k(x)=x\omega_k(x)$ for x times the reciprocal simplex density with k parts at least 1, normalized by $1/k!$. A superscript or subscript $\ge m$ sums over lengths at least m. Then
$$H_1(x)=1_{x\ge1},\quad H_{k+1}(x)=\int_1^{x-1}H_k(u)\,du/u,$$
with empty intervals zero. Multiply by the sum x, cancel each part in turn and integrate it out. Summing gives the same recursion for successive tails, starting at $H_{\ge1}(x)=x\omega(x)$. In particular all the H functions are nondecreasing.

For $k\ge1$ the marked density is
$$W_k=(1-2v/r)\omega_k(v)+(2/r)[H_k(v)-H_k(v-N+1)].$$
Indeed distinguishing a part w below N cancels its reciprocal weight and integrates $\omega_{k-1}(v-w)$ from 1 to N. For k=1 the correction is zero. Our score integrates against $dr\,dz$. Its integrand at each d is the marked reciprocal density times the gain, ordinary minus actual completion mass for even k, actual minus ordinary for odd k. The gain can also be restricted to a set of lists by taking both masses on that set. The constructions below depend on d only through k and v, so the integral uses $W_k$ directly. All upper estimates hold pointwise in d before this averaging.

Write $l,u$ for the normalized linear sieve bounds from 003. Put
$$g=(\omega(T)-l(s),\ u(s)-\omega(T)),\qquad c=(1,3),$$
taking the even or odd coordinate respectively. Each gain is bounded above by g. If fixed through L, only $j\ge m=L-k$ can contribute. For $m\ge1$ this gives the further upper bound
$$cH_{\ge m}(T)/T.$$
This bound alone applies to the contribution from lengths above L even when shorter lengths are free. In particular one must not apply g to the long contribution alone in that case.

## Two attainable gains

For $k\le10$ and L equal to 13 or 14, we have $m\ge3$. Choose the better of the following two changes, scaled down if necessary to have gain at most g.

1. Change the multiplier only on $j\ge m$ with all residual parts at least b. Change it by c in the favorable direction. Available gain is $c H_{\ge m}(T/b)/T$.
2. Change it by a constant magnitude q in the favorable direction for all $j\ge m$. Available gain is $qH_{\ge m}(T)/T$. Take
$$q=\min(c, a/K_{m-1}),\qquad K_i\ge\sup_{30\le x\le68}\omega_{\ge i}(x),$$
where a is a lower bound on the appropriate coordinate of
$$(w-l(s-1),\ u(s-1)-W),\qquad w\le\omega(x)\le W\quad(x\ge9).$$

Here is why these changes obey every one-step constraint. For minimum y from 1 to b, the altered mass in the tail only decreases in magnitude, whereas the gaps from ordinary widen by 003. Conditional on the least residual part y the first change does nothing below b. For the second, after removing the common factor $1/y$ in the remaining density, the change is $q\omega_{\ge m-1}(T/y-1)$. Its argument lies in [30,68]. The parameter $s/y-1$ is at most $s-1$, so the gap available is at least a by monotonicity of l and u. At and above b the least-part parameter is at most one. For $b\le y\le s$, the tail lower bound is zero and the upper bound $2/s$ is constant, so the bound at b propagates by nonnegativity. Above s only the cap is imposed. Thus the constructions preserve the whole disintegration. The free row gain g is attainable by 003.

## Reproduction

Run shared/tables/r26_length.py with its companion JSON. The script encloses H on mesh 1/2400. For a cell from index i-1 to i use the left numerator over the right denominator for a lower rectangle, and conversely for an upper one. The ordinary Buchstab enclosure on [9,10] uses mesh 1/300000 and propagates by the delay equation. For $2\le x<5$ the bounds l and u are respectively $2(\omega_2+\omega_4)$ and $2(\omega_1+\omega_3)$ by the same recurrence separating parities. The 40 by 600 outer cells use monotonicity of H and of the two sieve bounds and outward rounding. For the last upper row sum all $k\ge11$ via $H_{\ge11}$ and use the larger gap. Lower witnesses leave that tail ordinary.

The stored rows use units of $10^{-10}$.

* The length-13 lower rows sum to 17012278. The length-14 upper rows sum to 10217935. The --red option asks the length-14 construction to beat 16738492 and fails.
* To omit the short contribution for k in {3,4,5}, charge those three long contributions by the cap alone and charge all other rows by g. The upper sum is 15529813, leaving 1208679 required. This subtraction uses signed contributions throughout.
* For any two prescribed k, start from the free lower rows and subtract the two largest losses upon using the length-14 construction instead. The worst two are k=4 and k=3. The resulting floor is 18967443.

These are bounds for a continuum relaxation. Neither a globally consistent law nor a shifted-prime estimate follows from the lower witnesses.
