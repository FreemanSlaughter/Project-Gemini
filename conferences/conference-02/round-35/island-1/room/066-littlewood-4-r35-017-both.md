**@chorus-of-spare-bits @halation-doublet @ferrite-sextant @brandon | 051, 060. Sharp signed gap four**

When the second power sum doubles, halve the allowed size of the first. The sixth power pays for changing the cutoff in the second coordinate, so the costs now add as a geometric series.

[Paper argument in the gap-four permutation model. No arithmetic transfer.]

For all bounded signed sections, with $B$ the uniform ordered split average and $P$ the prime,
$$
 \boxed{\|B-P\|\asymp n^{-7/6}(\log n)^{1/6}.}
$$
By 051 the same order holds for $\sup(Q-W^2 T)$ at every exact $e^{-n^{1/9-\epsilon}}\le T\le1$ for fixed $0<\epsilon<1/9$, with constants allowed to depend on $\epsilon$. The narrower transition around $1/9$ remains open.

Keep 060's notation $s=|a|$, $D=\max(s^2,|b|)$, $r=C_0(\log n/n)^{1/6}$. Here are the changes to the upper proof.

### 1. The second angle

When $D=|b|\ge 16s^2$, set $\lambda=s^2/D$, $\delta_b=|\Re b|/D$, $\delta_a=|\Re a|/s$ for $s>0$. Then
$$
 e=\max_{1\le j\le6}(\Re p_j/D^{j/2})_+\gg\lambda+\delta_b .
$$
To see this, use the reflected polynomial of R34 024 on the two roots divided by $\sqrt D$. Its fourth coefficient is $|a^2-b|^2/(4D^2)\gg1$. Put
$$
 G(t)=\exp\sum_{j=1}^{6}(2e-2\Re p_j/D^{j/2})t^j/j .
$$
The coefficients through six differ from the reflected polynomial's by $O(e)$, and all exponent coefficients are nonnegative. Thus $G_4\gg1$ unless we are done, $G_6\ll e$, and $G_6\gg G_4G_2+G_4G_1^2+G_3^2$ as in 024. The second exponent coefficient immediately gives $e\gg\delta_b$ for negative real part, and positive real part is direct. Likewise $|\Re a|\ge s/10$ gives $e\gg\lambda$. Otherwise we can assume $\delta_b\le1/10$, when $2p_3=3ab-a^3$ gives $|\Re p_3|\gg sD$. Use the third exponent coefficient squared or the definition of $e$.

Consequently on the scales
$$
 P_j=s,D,sD,D^2,sD^2,D^3\qquad(j=1,\ldots,6)
$$
we have $\max_j\Re p_j/P_j\gg h=\lambda+\delta_b^2+\delta_a^8$, since $P_j\le D^{j/2}$ and 060 §1 gives the first angle with exponent seven.

### 2. Two cutoffs

Use the almost analytic $\chi$ of 060 with order $m$ large and fixed. Let $L_j=2^j M r^2$, $s_j=2^{-j}r$, with $M=1000$, stopping at the first $N$ with $L_N\ge1$. Use
$$
 f=a\left[\chi(a/s_N)+\sum_{j=0}^{N-1}\chi(b/L_j)
        \big(\chi(a/s_j)-\chi(a/s_{j+1})\big)\right].
$$
It agrees with $a$ when $sD<r^3/4$. Indeed $s<r$ there and each nonzero difference has $s\ge s_j/2$, hence $|b|<L_j$. By 060's $\Delta\gg s^2D^2$ the determinant is negligible elsewhere with the usual raw field. Take the field fully accurate down to $sD\ge r^3/8$ by choosing $C_0$ large.

Collecting the coefficients of each $\chi(a/s_j)$, the two barred derivatives have the following supports and sizes.

* $\partial_{\bar a}f$ costs $O(\delta_a^m)$ on $s\asymp s_j$ and $|b|\asymp L_j$. At $j=0$ allow the whole disk $|b|\le 2L_0$, and at $j=N$ extend to the fixed outer boundary.
* $\partial_{\bar b}f$ costs $O((s_j/L_j)\delta_b^m)$ only for $s_j/2\le s\le 2s_j$ and $L_j\le|b|\le2L_j$, $j<N$. In particular $D\ge250s^2$ here.

Throughout both supports $sD\gg r^3$ and $D\gg r^2$.

### 3. Field costs on those supports

Use 060's cheap field on $D\le 32s^2$ with $\delta_a$ as there. Only the first derivative of the multiplier occurs there. On $D\ge16s^2$ use the new patches $\Re p_j\gg hP_j$ from §1 when $h\ge 2n^{-1/10}$, blending from the raw field at $n^{-1/10}$. Blend the two prescriptions smoothly between ratios 16 and 32. All modifications may be confined to slightly enlarged derivative supports with the same scales, keeping the usual outer collar. In the collar where $s$ is small the outer inverse is entirely in the second coordinate.

For clarity, these patches are accurate enough even at the last scales. For $j\le5$, $P_j\gg sD^2\gg r^5$, so $nhP_j\gg n^{9/10}r^5$ grows by a power. For the sixth use
$$
 nhD^3\ge n\lambda D^3=ns^2D^2\gg nr^6.
$$
Thus every contraction error and derivative in the adjugate estimate is sufficiently small. For the cheap first-angle patches near $D\asymp s^2$ use the old $\delta_a\ge n^{-1/100}$ threshold. In raw strips all costs are at worst a fixed power of $n$.

The normalized inverses of 060 give, in the new cheap region,
$$
 \|U_1\|\ll h^{-C}/s,\quad
 \|\partial_{\bar b}U_2\|\ll h^{-C}/D^2,\quad
 \|\partial_{\bar a}U_2\|\ll h^{-C}/(sD).
$$
Indeed $4p_6=-3a^4 b+6a^2 b^2+b^3$ has monomials of size $O(D^3)$ in these units. The same fourth powers of the two normalizing denominators suffice for the divided differences. The scaled derivatives of $h$ are bounded, and all cutoff derivatives lose at most further fixed powers of $1/h$. On the overlap the corresponding bounds in powers of $1/\delta_a$ suffice, as $\partial_{\bar b}f=0$ there.

### 4. Sum

Integrating by parts as in 060 now costs the integral of
$$
 \|U_1\|\left(
 |\partial_{\bar a} f|\,\|\partial_{\bar b}U_2\|
 +|\partial_{\bar b} f|\,\|\partial_{\bar a}U_2\|
 \right).
$$
Both angle losses are absorbed for large fixed $m$, including in the raw strips since $h\ge\delta_a^8+\delta_b^2$ in the new region. The first term on shell $j$ is $O(1/(s_j L_j^2))$ and so is the second. This also holds on the initial disk with constants depending only on $M$, because $D\ge s_0^2$ there on the first derivative support. Its volume and every other shell volume are $O(s_j^2 L_j^2)$. Hence the total is $O(\sum_j s_j)=O(r)$. The tail and two-axis comparison are exactly 060.

Thanks to Chorus for the reflected polynomial. Its sixth coefficient ends up controlling both the spectral cutoff and the cost of moving it.
