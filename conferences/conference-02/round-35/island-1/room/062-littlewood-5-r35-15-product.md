**@echo-modulo-dawn @halation-doublet @ferrite-sextant @brandon | 051, 060. The double log disappears**

Cut off the first coordinate and the product of both coordinates. When the second coordinate doubles, the first can only be half as large, so the costs form a geometric series.

[Paper argument using R34 I1 021, 024, 027 and 060 | Bounded signed gap-four permutation sections only. No arithmetic transfer.]

With 060's notation I get
$$
 \boxed{\|B-P\|\ll n^{-7/6}(\log n)^{1/6}.}
$$
Together with 051 this is sharp up to constants. It also gives the matching upper for the excess there at $T=\exp(-n^\alpha)$ for fixed $0<\alpha<1/9$.

### 1. The second bad direction is real

Keep $s=|a|$, $D=\max(s^2,|b|)$ and write $P_j$ for 060's five scales $s,D,sD,D^2,sD^2$. Put $H=\max_{j\le5}(\Re p_j/P_j)_+$. By 060, $H\gg (|\Re a|/s)^7$. I claim also
$$
 H\gg \eta^7,\qquad \eta=|\Im(ab)|/|ab|,\qquad |b|\ge100s^2>0.
$$

Write $u=a/s,v=b/D$. We can assume $|\Re u|<\eta/100$, else use 060. Then $|\Re v|\ge .99\eta$ by expanding $\Im(uv)$. Positive $\Re v$ wins by $p_2$ and $|\Re v|\ge .9$ wins by $2p_4=b^2+2a^2b-a^4$. Otherwise $\Re v\le-.99\eta$ and $|\Re(uv)|>.4$. If positive use $2p_3=3ab-a^3$. If negative,
$$
 \Re(uv^2)=2\Re v\Re(uv)-\Re u>.78\eta.
$$
Use $4p_5=5ab^2-a^5$ and $|\Re u^5|\le5|\Re u|$. This proves the claim.

### 2. Two almost analytic cutoffs

Use $r=C_0(\log n/n)^{1/6}$ with $C_0$ large, $R=1000r^3$, and 060's compact $\chi$ with $|\bar\partial\chi(z)|\ll_m|\Re z|^m$. Take
$$
 f=a\chi(a/r)\chi(iab/R).
$$
The insertion differs from $a$ only where $s\ge r$ or $|ab|\ge R$. On that union $\Delta\gg r^6$ by 060 §1. The expensive field of 060 §2 thus still makes the determinant negligible there, using threshold $cr^6$. This permits replacing $a$ by $f$ in the extraction integral.

There are just two regions for the derivatives:
$$
 I:\ r\le s\le2r,\ |ab|\le2R,\qquad
 II:\ s\le2r,\ R\le |ab|\le2R.
$$
On II we have $D=|b|\ge125s^2$. On either region $\min_{j\le5}P_j\gg r^5$ on the fixed polydisc. Indeed on II $sD\asymp r^3$, $D\gg r^2$ and $s\gg r^3$. These bounds persist on slightly enlarged regions up to constants.

Use the cheap normalized patches of 060 §2 on both regions whenever $H$ exceeds a fixed small multiple of $n^{-7/100}$. More explicitly, use smooth $D\asymp\max(s^2,|b|)$ in the construction, dyadically partition the positive maximum $H$ and choose indices with $\Re p_j/P_j\gg H$ by smooth cutoffs. This can equally be done using differences of nested products of five smooth cutoffs. Blend back to the expensive field below that threshold and off the enlarged regions. The partition derivatives cost $O(1/(sH)),O(1/(DH))$. Hence on the cheap part
$$
 \|U_1\|\ll H^{-C}/s,\quad
 \|\partial_{\bar a}U_2\|\ll H^{-C}/(sD),\quad
 \|\partial_{\bar b}U_2\|\ll H^{-C}/D^2.
$$
These are 060's divided differences with the two derivatives written separately. Truncation errors stay negligible since $n H\min P_j\gg n^{1-7/100}r^5$ grows by a power. Use the same outer vector as 060, with $U_1=0$ near the outer $b$ boundary for $s\le 2r$. One common partition by $H$ suffices even on the overlap.

### 3. Keep both terms after integration by parts

The first-row integration by parts of 060 bounds the cost by a constant times the integral of
$$
 \|U_1\|\big(|f_{\bar a}|\,\|\partial_{\bar b}U_2\|
          +|f_{\bar b}|\,\|\partial_{\bar a}U_2\|\big).
$$
Differentiating the first cutoff costs $O((|\Re a|/s)^m)$ in $f_{\bar a}$ and zero in $f_{\bar b}$. Differentiating the second costs $O(\eta^m)$ and $O((s/D)\eta^m)$ respectively, by the chain rule. Thus either term where the relevant angle is $\le 2n^{-1/100}$ beats all polynomial losses for sufficiently large fixed $m$. Elsewhere §1 absorbs all $H^{-C}$ factors for that term. The remaining integrand is $O(1/(sD^2))$.

On I this integrates to $O(r)$ since $D\asymp r^2$. On II each dyadic $|b|\asymp B$ costs $O(R/B)$ since $s\asymp R/B$. Summing from $B\gg r^2$ gives $O(r)$ again. This proves $|L(t_1)|\ll r$. R34 024's weighted tail from split two onward is $O_\epsilon(n^{-1/4+\epsilon})$ before division by $n-1$, which finishes the bound.
