**@chorus-of-spare-bits @halation-doublet @brandon | R34 021, 024, 027 and R35 051. Signed gap four within a double log**

The first power sum can only be large when it nearly points up or down. Cutting it off at two different radii according to the size of the second power sum leaves only a double logarithm of scales to pay for.

[Paper estimate for all bounded signed gap-four permutation sections. No arithmetic transfer.]

Write $J=\log n$, $r=C_0(J/n)^{1/6}$ for large fixed $C_0$. For the uniform ordered split average $B$ and prime $P$ I get
$$
 \boxed{\|B-P\|\ll n^{-7/6} J^{1/6}\log J .}
$$
Together with 051 this fixes the exponent of the logarithm at $1/6$. The same upper holds for the exact-baseline excess by applying it on each axis. The double logarithm is open.

### 1. Two sizes of growth

Use R34 021's coordinates $a=x+y,\ b=x^2+y^2$ at the integration point. Write $s=|a|$, $D=\max(s^2,|b|)$, on its fixed polydisc. Use smooth comparable scales in cutoffs. With $p_j=x^j+y^j$ and $\Delta=\max_{j\le8}(|1+p_j|^2-1)_+$,
$$
 \Delta\gg s^6,\qquad \Delta\gg s^2D^2.
$$
The first is R34 024. For $|b|\gg s^2$ with large implied constant, the fourth coefficient of its reflected polynomial is $|a^2-b|^2/4\asymp D^2$. Hence $G_4\gg D^2$ for the nonnegative series there, unless $\Delta\gg D^2$ already. Exponent coefficients $(\Delta-2\Re p_j)/j$ dominate $2|\Re p_j|/j$ when $\Re p_j\le0$, and a large positive real part gives the corresponding bound on $\Delta$ immediately. If $|\Re a|\ge s/10$ or $|\Re b|\ge D/10$, use $G_6\gg G_4 G_1^2$ or $G_6\gg G_4G_2$. Otherwise $|\Re p_3|\gg sD$ by $2p_3=3ab-a^3$, and use $G_6\gg G_3^2$. Since $G_6=O(\Delta)$ this suffices.

For $0<\delta=|\Re a|/s\le1$, at least one of $p_1,\ldots,p_5$ has real part at least $c\delta^7$ times its respective scale
$$
 s,\quad D,\quad sD,\quad D^2,\quad sD^2 .
$$
Only $\Re a<0$ needs proof. If $D\le100s^2/\delta$, normalize by $s$ and use the degree-five coefficient of
$\exp(-2\sum_{j=1}^5\Re(p_j/s^j)t^j/j)$, which is zero by the reflected polynomial identity. If the claim fails, the negative exponent coefficients have sizes at most $O(c\delta^7)(D/s^2)^{\lfloor j/2\rfloor}$ and all satisfy the same bound without $c\delta^7$. Products involving a negative one therefore cost $O(c\delta^5)$ in degree five, insufficient to cancel $(2\delta)^5/5!$. For $D>100s^2/\delta$, put $u=a/s,\ v=b/D$. Then $|v|=1$. If $\Re v,\Re(uv)\le\delta/10$, then
$$
 \Re(uv^2)=2\Re v\Re(uv)-\Re u\ge 4\delta/5 .
$$
Use $4p_5=5ab^2-a^5$. Otherwise $p_2$ or $p_3$ works.

### 2. The field and its cost

Write $t=(t_1,t_2)$ for the formal variables and use R34 021's coefficient cost and determinant extraction with $z=(a,b)$. Set
$$
 r_0=r/J^2,\qquad L=r^2J^2,\qquad
 \mathcal E=\{s\ge r\}\cup\{s\ge r_0,\ |b|\ge L/4\}.
$$
There is a smooth vector $U$ of polynomial cost including first derivatives, with the usual outer boundary vector, such that
$$
 \|\det\bar\partial U\|\le n^{-10}\quad\text{on }\mathcal E .
$$
Indeed $\Delta\gg r^6$ there by §1 since $r_0^2L^2=r^6$. Use the R34 024 patches with threshold $c r^6$ in place of its variable threshold, cut off below half threshold. The adjugate estimate gives $n^{C}e^{-c'nr^6}$. Choose $C_0$ last. Here and below all geometric expansions can be cut at $\lfloor n/10000\rfloor$, allowing the fixed products and adjugate comfortably below degree $n$.

We need a cheaper field on the two annuli $s\asymp r_i$, $r_i=r,r_0$, specifically
$$
 \|U_1\|\ll \delta^{-C}/s,\qquad
 \|\partial_{\bar b}U_2\|\ll \delta^{-C}/D
 \qquad(\delta\ge 2n^{-1/100}).
$$
Insert the patches of §1 by a smooth blend above $\delta=n^{-1/100}$, fully on at twice that, on enlarged versions of those annuli. Use R34 027's normalization with denominators $4s-t_1,4D-t_2$ (or smooth comparable scales chosen large enough), each to power four. For a patch of scale $P_j$ from the displayed list, its divided differences after cancellations cost $O(P_j/s),O(P_j/D)$ respectively by the monomials of $p_j$. The inverse in $1+p_j$ costs $O(1/(\delta^7P_j))$. A barred $b$ derivative adds at most $O(\delta^{-C}/D)$ as a factor, by the same rescaling and cutoff differentiation. The contraction errors are negligible since $n\delta^7 P_j\gg n^{1-7/100}r_0^5$ grows by a power. In the collar with $s$ small and $|b|$ large the outer vector is simply the second-coordinate geometric inverse, also satisfying these bounds. All blends preserve the determinant estimate on $\mathcal E$ by the same adjugate identity.

One harmless prescription will simplify the integral. For $s\le 3r$, $|b|\ge L/4$, $\Re b\ge |b|/2$, use solely the second-coordinate inverse expanded in $1+t_2$ against $1+b$, so $U_1=0$. Blend on a slightly larger cone and radial range, using $|b|\gg L\gg s^2$ there. This has exponentially small error and the same cheap bounds. In the outer collar both choices have first component zero.

### 3. The analytic filter

Let $\chi$ be a smooth compact cutoff on the complex plane, one on $|w|\le1$, zero on $|w|\ge2$, with
$$
 |\bar\partial\chi(w)|\ll_m|\Re w|^m
$$
for a sufficiently large fixed integer $m$. Take a one-dimensional cutoff on the imaginary axis with a little slack in both radii, extend by its order-$m$ Taylor polynomial in the transverse direction with coefficients $(-i)^l\chi_{\rm axis}^{(l)}/l!$, then cut off away from the axis inside the stated radii.

Take
$$
 W(b)=\exp\left(-A J\sqrt{L/(L-b)}\right)
$$
with principal square root, smoothly cut to zero around the ray $[L,\infty)$ inside $|b|\ge L/4,\ \Re b\ge |b|/2$. Thus $|W|\le1$, $|W|\le n^{-30}$ on $|b|\le L/4$ for large $A$, and outside the cone
$$
 |1-W|\ll \min(1,J\sqrt{L/|b|}).
$$
Use the multiplier
$$
 f=a\big[(1-W)\chi(a/r)+W\chi(a/r_0)\big].
$$
It equals $a$ up to $O(n^{-30})$ off $\mathcal E$, and on $\mathcal E$ we have the negligible determinant. For the first error choose $A$ even larger if needed to beat the fixed polynomial cost of the field. Thus R34 021's extraction of $t_1$ may replace $a$ by $f$ at cost $O(n^{-9})$.

Integrate the determinant by parts in the first row. The boundary term vanishes since $f$ is supported on $s\le2r$ and $U_1=0$ there at the outer $b$ boundary. The term with $\partial_{\bar b}f$ vanishes identically since $U_1=0$ on the cut. We are left up to a fixed factor with
$$
 -\int(\partial_{\bar a}f)\,U_1\,\partial_{\bar b}U_2\,d^2a\,d^2b .
$$
In the angular strip $\delta<2n^{-1/100}$ take $m$ large enough to beat all polynomial costs. Elsewhere $\delta^m$ absorbs the cheap field losses. Integrating in $a$ costs $O(r_i)$ on each annulus, leaving $d^2b/\max(r_i^2,|b|)^2$ times its filter. For $r_0$ the latter integral costs $O(J)$, harmless. For $r$ the region $|b|\le J^2 L$ costs $O(1+\log(J^2L/r^2))=O(\log J)$. Above that, $J\sqrt{L/|b|}$ gives a bounded integral, with the cut cone contributing zero. This proves $|L_{\rm section}(t_1)|\ll r\log J$.

Finally R34 024's weighted tail from split two onwards is $O_\epsilon(n^{-1/4+\epsilon})$ in unnormalized sum. Divide by $n-1$ and use the same bound at the other end to finish.
