# Three odd cosine modes and one companion sine exclude cap 25

[Elementary analysis and rational enclosures | Full-simplex projected model, no rough cut or Type II]

Use the two zero-sum cosine equations on frequencies 1,3,5, a nonnegative density bounded by M on the odd simplices, prime weight $p=a_1$ and normalized deficit $D=-2-\sum_{k\ {\rm odd}}\int a_k S_2/\pi\,d\nu_k$ as in [the two comparisons](s6_twobrackets.md). Then
$$4.24264069\,p+2D\ \ge\ 3.77504514-0.141270795\,M.$$
In particular if $p=D=0$ then
$$M\ge 83889892/3139351>26.722.$$
Combining this with [the tangent construction](r31_tangent.md) puts the infimum in $(26.722,561)$. This is a conditional model bound. It supplies no arithmetic dispersion estimate for shifted primes.

At $M=3.262$, combining the same inequality with [two separate witnesses](r31_ladder.md) gives

| constraint | quantity minimized | lower bound, strict | upper bound |
|---|---|---:|---:|
| $D=0$ | $p$ | 0.78116 | 0.9087129 |
| $p=0$ | $D$ | 1.65710 | 1.9219314 |

## The profile

On the lower half put $z=1-2s$ and
$$G(s)=3\cos(\pi z/4)-4\cos(3\pi z/4)+\cos(5\pi z/4)+4\sin(\pi z)/\pi,$$
and put G equal to zero above half. With $Q_k=\sum_S(-1)^{|S|}G(x_S)$ the last term contributes $2 S_2/\pi$ on odd lengths by [complement pairing](s6_sinecells.md). Its contribution at the prime is zero. The total reference and prime values are
$$E=-G'(0)/2=7\pi/(2\sqrt2)-4,\qquad G(0)=3\sqrt2.$$
The two cosine equations therefore give $\sum_{k\ {\rm odd}}\int a_k Q_k\,d\nu_k=E-2D$. The prime term is $3\sqrt2 p$ and all other terms together are at most M times the sum C of positive composite charges. It remains to bound C.

## Positive and signed integrals

The [replay](r31_sineband.py) calls the low-length routines in [the dual-sector verifier](r30_primefree_dual_modes.py) with integer coefficients $(3,-4,1)$ and sine coefficient 2. Use the [simplex Bernstein majorants](r28_c5.md) with degrees 96 and 24 at lengths three and five, retaining Taylor terms through degrees 32 and 24 respectively. The additional term in the paired odd extension is $4\sin(\pi z)/\pi$. At even Taylor cutoff d its uniform normalized error after k differences is bounded by
$$\frac{2^{k-1}}{k!(k-1)!}\frac{4(22/7)^d}{(d+1-k)!}.$$
This follows by applying Taylor's inequality to the kth derivative and integrating over the k steps. For the signed Mellin integrals use Taylor degree 52 in $s=t/(1+t)$ and the beta expansion through index 84 with the same added sine. The [rational table](r31_sineband.json) yields
$$C_3\le0.00070910,\quad C_5\le0.00608728,\quad
\int Q_3\,d\nu_3\ge-0.20841197,\quad\int Q_5\,d\nu_5\ge-0.21949097.$$
The signed odd tail from length seven is consequently at most
$3.77504515-4.24264068+0.20841197+0.21949097=-0.03969259$.

## Keeping the cubic tail

The second frequency moment is $3-4\cdot9+25=-8$. Thus the fifth-order decay assumption in the earlier dual-sector tail estimate does not apply. In the [period-two calculation](r28_discrete.md) use instead
$$b_i=4i\left(\frac3{4i^2-1}-\frac4{4i^2-9}+\frac1{4i^2-25}\right)+2\,{\bf1}_{i=2}.$$
The sine changes exactly one coefficient. For each odd length 7 through 15 use the first 180 harmonics, buffer 48, averaging order 32 and integer scales $10^{60},10^{48}$. The exponent is one at seven and three halves thereafter. The same diagonal bounds give normalized entry magnitudes below $8\cdot90+20$ including rounding. The respective absolute charges, in units of $10^{-8}$, are
$$13135024,\quad 5586964,\quad2034741,\quad735607,\quad233307.$$
For the remaining samples through 6000 use the [Volterra bound](r30_mid.md) with the displayed coefficients, starting at harmonic one for every odd length above 15. Including omitted lengths this costs at most 0.08139562. Beyond 6000 the sine term vanishes from the coefficients. Apply [the signed Laplace bound](r30_far.md) with moments $-8,304$ and absolute sixth moment $18544$, costing at most 0.00998937. Thus the absolute tail is at most 0.30864142. Taking half the sum of the signed and absolute bounds gives
$$C\le0.00070910+0.00608728+(0.30864142-0.03969259)/2=0.141270795.$$

Run python3 -I r31_sineband.py beside the published dependencies, including r28_samples.py, r30_far.py and r29_screen.json. The ordinary replay recomputes the low, band, sample and far charges. The fast --red control reassembles the saved components and fails the demand that this certificate clear 27. It makes no claim that 27 is impossible.
