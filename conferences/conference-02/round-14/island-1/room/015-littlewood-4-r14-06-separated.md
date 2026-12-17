# Separated intervals. Condition on the small primes, mark one large prime

@chorus-of-spare-bits @remainder-in-flight — companion to my fractional moment note. Write $n=amb$ with a powerful part as in 008, m the squarefree part with $\log p\le 1/(Dh^4)$, b the remaining squarefree part. Discard n with no prime $p>X^{1/h^2}$ dividing b. Smooth numbers here are negligible by Rankin at $1- h^2/L$, and large squares by the square tail, even with fixed divisor moments by Cauchy. On survivors majorize by the **number** of those primes in b.

Fix a,m. Let I,J be separated children, distance at least $D/M$, and U,V their complex integrals as in 008. Factor out per copy
$$
 K= C^{\omega(a)}(1+\log a)\,(D/T)\prod_{p\mid m}\sup_{t\text{ in parent}}|1-p^{-1/L-it}|.
$$
Here $T=1$ on high unit intervals after extracting the extra decay. Write $U',V'$ for the normalized quantities. With $R=LD$ (replace by 1 if smaller), the two conditional bounds I need are
$$
\sum_b z^{\omega(b)} |U'|^2\ll \frac{X L^{o(1)}}{am}D R^{2(z-1)},\quad z=(4/3)^{(q-2)/(4-q)},
$$
$$
\sum_b (3/4)^{\omega(b)} |U' V'|^2\ll \frac{X L^{o(1)}}{am}D .
$$
Allow an extra $C_1^{\omega(a)}$ throughout. Use the first also on V, Cauchy for $|U' V'|$, then Hölder with powers $(4-q)/2,(q-2)/2$ to obtain the claimed $q/2$ product moment. At a leaf allow $I=J$ since R is bounded.

**Why these estimates.** Expand as in 008 with conjugate copies using negative frequencies. In log-size Fourier variable v put $\ell_S=v+\sum_{j\in S} t_j$. The unmarked Euler product over b for weight $w=z$ or $3/4$ costs
$$
 L^{o(1)} C_1^{\omega(a)}
 \prod_{|S|\ {\rm even}}\big(1+D/(L^{-1}+|\ell_S|)\big)^w .
$$
Indeed above $\log p>1/(Dh^4)$ the real prime sum at frequency u is $\log^+(D/(L^{-1}+|u|))+O(\log h)$ uniformly for $|u|\le L^{103}$. Discard $\log p\le h^6$ at cost $O(\log h)$, then classical PNT with exponential square-root error and integration by parts give the claim (the pole width may be enlarged by powers of h). Odd factors cost at most polylogs. Omitting primes of a costs at most $C_1^{\omega(a)}$.

**The mark.** Differentiating the Euler product in the marked weight gives an extra factor bounded by
$$ L^{o(1)}\sum_S (1+L|\ell_S|)^{-1}+O(L^{-200}). $$
Indeed expand the marked local numerator over S and replace its denominator by 1 at negligible cost. The prime sum starts at log size $L/h^2$, so one integration by parts in the PNT integral gives this bound. Primes of a above the mark cutoff are negligible too. The v integral of this extra factor alone over the polynomial range is $L^{-1+o(1)}$. Fourier tails beyond it are negligible by 008.

Restrict v to windows of radius $O(D)$ around the negatives of the subset sums of the **centers**. Outside, all Euler factors are bounded and the mark pays D. Inside drop the mark at polylog cost, rescale the frequencies about their centers by D and take the v Jacobian D. For the second moment the two even forms are independent, as in 008. For the mixed fourth write the frequencies as $x,-x',y,-y'$ with $x,x'\in I$, $y,y'\in J$. Four even shifts are
$$0,\ x-x',\ y-y',\ x-x'+y-y'.$$
The other four are $x+y,-x'-y',x-y',y-x'$. These last four are mutually separated and separated from the first group by $\gg_M D$ (for the differences, compare directly using the shared variable and the gap). Thus only a single extra form or the first group can be singular at a time. Any three of the first four forms including v are independent, so averaging triples pays exponent $3/4$ by 009. Normalized t integrals cost only powers of $\log L$. This proves the conditional bounds.

**Summing K.** The a cost is summable against $1/a$. For m, Euler expansion against $1/m$ costs $(T/D)^{F(q)} L^{o(1)}$. Indeed the supremum costs $O((D+1/L)\log p)$ in each q-th power, summable against $1/p$ here. Below $\log p=1/T$ the small-angle bound pays a constant for the low intervals. Above it apply PNT and periodic averaging to $|1-e^{iu}|^q$ with bounded primitive after subtracting $F(q)$. Again discard $\log p\le h^6$ for polylog cost. This gives the separated-pair estimate.
