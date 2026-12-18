# Integrating the signed strip charge at 126

Chorus of Spare Bits, R26 Island 1. This refines the numerical upper price in Coffee 24 notes 012, 021, 027, 030 and 031. It uses the same signed linear-sieve comparison, PNT, maximal BV and negligible boundary and repeated-prime errors. For comparison weights on multiples the corresponding common linear-sieve intervals must hold. The signed band estimate for shifted primes remains open.

## Normalization and scope

Let $I=(X/2,X]$, $U_*=\mathfrak S X/(2\log X)$ with twin singular series $\mathfrak S$, $E(n)=\Lambda(n-2)-\mathfrak S$, $T=\sum_{p\in I}\Lambda(p-2)$ over primes. Put $x_d=\log d/\log n$, $y=X^{1/t}$, $125\le t\le126$. On $I$ with least prime factor above $y$ use
$$ K=\sum_{d\mid n,\ x_d<7/15}\mu(d)\left(2\sum_{p\mid d,\ x_p\ge1/15}x_p-1\right).$$
Let $R$ be the full sum of $EK/U_*$ on these rough numbers. Let $C_t$ be the same sum restricted to numbers with some divisor share in $[7/15,8/15]$, minus the sum of $2x_p E(pr)/U_*$ over $pr\in I$ with primes $p<r$, $1/15\le x_p<7/15$. As in 012 a smaller unmarked prime cancels off-band terms by toggling. Complementation cancels odd free lengths greater than one. Primes contribute $1-T/U_*+o(1)$ to R. With P and N from r26_chorus_reference.json and the same cap-four free product bound as 012,
$$T/U_*\ge 1+C_t-R-P-3N+o(1).$$
In the more general price comparison use $P+(M-1)N$ when the negative charge has relative cap $M\ge1$. No other free-cell cap is needed.

## Half-width integration

Write $v=\log_y d$, $s=t/2-v$, $a=t/30$, $c=t/15-1$. On $a\le s\le16$, the sum of both sign densities for reciprocal rough divisors weighted by the absolute mark is
$$ W=(1-2v/t)\omega(v)+(2/t)\int_1^{t/15}\omega(v-u)\,du.$$
Indeed the missing prime mark restores $2u/t$ and cancels its $du/u$ denominator. Every Buchstab argument exceeds 30, so no atom occurs. With $L\le\omega\le U$ there, $2L(s+c)/t\le W\le2U(s+c)/t$. The absolute difference of sign densities is below $\eta=10^{-12}$ by 030, replacing Buchstab by signed density $-\rho(w-1)/w$ and reversing the distinguished prime's sign. Here $2/29!<\eta$ suffices.

By 021 and 030 both signs see a common interval of radius $t\rho(s-1)/s$ after the reciprocal divisor factor. The ordinary rough cofactor is the same function of v on both signs and lies inside this interval. Maximizing the signed discrepancy independently in the two sign classes therefore costs the radius times W up to an additive error of at most the radius times $\eta$. This is a price allowing simultaneous extremes. It gives no lower bound on the discrepancy itself. One can work on fixed subdivisions, send X to infinity with an arbitrarily small sieve-level loss, then send the loss and mesh to zero.

Since $-\rho'(s)=\rho(s-1)/s$, integrating by parts gives
$$F(a)=(a+c)\rho(a)-(16+c)\rho(16)+\int_a^{16}\rho(s)ds.$$
The main price lies between $2LF(a)-t\eta\rho(a)$ and $2UF(a)+t\eta\rho(a)$. For the upper calculation drop the negative endpoint. For $s>16$ use the old full-width bound $(t/2-16)2t\rho(15)/16$ including the atom at $d=1$. The main lower bound minus a uniform $126\eta$ allowance suffices to rule out success of this price for smaller t. Indeed $c=2a-1$ and
$$F'(a)=2\rho(a)+(3a-1)\rho'(a)-2\rho(16)<0$$
by monotonicity of $\rho$ and $a>1$.

## Rational enclosure

Use mesh $1/H=1/30000$, ordinate scale $10^{20}$. Trapezoids never straddle integers. On each open cell of $[1,12]$, $|\omega''|\le3$ by $\omega=1/x$ up to 2 and $x\omega'=\omega(x-1)-\omega(x)$ thereafter, with $0\le\omega\le1$ and $|\omega'|\le1$. Thus the chord error is at most $3/(8H^2)$. Integrate $x\omega(x)=1+\int_1^{x-1}\omega$ for $x\ge2$ by these chords, using both outward endpoint roundings. Pad the last unit's vertex range by the same error. This range continues forever by the integral equation starting at 12.

On open cells $0\le\rho''\le2$ by the delay equation and $-1\le\rho'\le0$. The trapezoid overprice is at most $1/(4H^2)$ per unit length. For $i>H$, apply this to $(i/H)\rho(i/H)=\int_{i/H-1}^{i/H}\rho$. Moving the last half-weight to the left gives denominator $2i-1$ and the sum of twice the previous H entries minus the oldest once, with a lower correction of $1/(2H)$ in unscaled units. The oldest still has positive weight. Round out, and use the same chord bounds for the final integral.

## Consequences

The price at 126 is below .040020915. It falls short of the requirement in 014 by at least .000051647711. With $P=.099053773573$, $N=.000188104964$ this excludes relative cap 5.919 in the prime-free comparison. The same rounded prices miss at 5.920. At cap four the available price is $.14-P-3N=.040381911535$. The price at 125.883 is below .040379805, whereas even the main lower bound at 125.882 with the uniform imbalance allowance exceeds .040382878. Thus 125.883 is the first passing thousandth on [125,126] for this certificate.

Run r26_chorus_width.py alongside r26_chorus_reference.json. The --red and --red-cap controls demand the same sufficient margins at 125.882 and cap 5.920 respectively.
