# An affine mark with a fixed middle band

Use the arithmetic setup of CB24 006, 012, 021 and 030, including the pre-sieved BV transfer and the switched upper bound four on fixed product regions away from zero. This note replaces only the mark. The signed estimate below is an open input.

Take $I=(X/2,X]$, $x_d=\log d/\log n$, $E(n)=\Lambda(n-2)-\mathfrak S$ and $U_*=\mathfrak S X/(2\log X)$ with the twin singular series. Write $A$ for integers with a divisor in the closed band $[7/15,8/15]$ in these coordinates. Put
$$\alpha=20/9,\quad c=2/27,\quad w(x)=(\alpha x-c)1_{x\ge 1/15},\qquad
K=\sum_{d\mid n,\,x_d<7/15}\mu(d)\left(\sum_{p\mid d}w(x_p)-1\right).$$
With $y=X^{1/t}$ define
$$C_t^{\rm aff}=U_*^{-1}\left(\sum_{n\in I\cap A,\ P^-(n)>y} E(n)K(n)
-\sum_{\substack{n=pr\in I,\ p<r\ {\rm primes}\\1/15\le x_p<7/15}}w(x_p)E(n)\right).$$
Let $T$ count $\Lambda(n-2)$ on primes $n\in I$. Then the transfer gives
$$ T/U_*\ge 1-0.080551967-0.057624152+C_{125}^{\rm aff}+o(1).$$

## Why this intercept?

If $n$ has a tiny prime $x_p<1/15$, toggling it among squarefree divisors kills $K$ off $A$. A remaining divisor straddling the threshold under that toggle puts $n$ in $A$. If all marks are active and the largest $x_p>8/15$, the low subsets are exactly those avoiding this prime. Inclusion-exclusion gives zero on lengths at least three, and the stated semiprime term on length two. Prime powers and repeated factors in the pre-sieved range have negligible total weight by CB24 006. Primes contribute $1-T/U_*+o(1)$ to the full normalized sum.

On free cells all coordinates are at least $1/15$ and at most $7/15$. At length three only the empty set and singletons are low. Thus $K=-1+3-\alpha+3c=0$. For the four-factor cell with three low pairs avoiding the largest coordinate the score is $\alpha(1-2x_4)-2c$. It reaches zero at $x_4=7/15$ since $\alpha/15=2c$. This explains the choice. The other four-factor cell has three low pairs sharing the smallest coordinate, giving $2\alpha x_1-2c$. Odd lengths above three must now be charged too.

For each cell let $g$ sum $(-1)^{|J|}$ over low subsets and let $K_i$ do the same restricted to $J$ containing $i$. The charge is $\max(h,-3h)$ with $h=\alpha\sum K_i x_i-c\sum K_i-g$. Integrate using the two affine interpolants of CB24 015. The rational upper costs in billionths from length 3 to 14 are
$$0,\ 63332396,\ 16581019,\ 621571,\ 16938,\ 37,\ 2,\ 1,\ 1,\ 1,\ 1,\ 0.$$
Length 15 has zero volume. The underlying cap is used only on the fixed free cells via subdivision. This is the geometric loss before changing the pre-sieve.

## An atom that cancels in the signed density

Every removed integer has a tiny prime for large $X$. So the change in the band sum is the change in the full sum, and the latter at the original pre-sieve is negligible. Apply CB24 021 with the same slices, refined as in 030 and 031. For $v=\log_y d$, $N=t/15$, $b=7t/15$, the absolute coefficient on $v<b$ is
$$m(d)=1-\alpha v/t+(\alpha/t)\sum_{p\mid d,\,u_p<N}u_p+c\#\{p\mid d:u_p\ge N\},\qquad u_p=\log_y p.$$
It lies in $[0,1]$ since each mark is nonnegative and the sum of nonempty marks is at most $\alpha b/t-c=26/27$. The full-width tail through $v=b-6$ therefore costs at most $2(b-6)t\rho(t/30+5)/(t/30+6)$.

On $b-6<v<b$ write $D(w)=\rho(w-1)/w$ for $w\ge1$. The reciprocal densities for rough squarefree divisors, unsigned and Möbius signed, are $\omega$ and $-D$, both with a unit atom at zero. The first two terms of $m$ thus have unsigned density at most
$$\max(.568 B,B/2)+.568\alpha(N-1)/t,\qquad B=1-\alpha v/t.$$
Indeed $\omega$ lies between $1/2$ and $.568$ from 2 onwards by the formula on $[2,3]$ and propagation. The signed density of those two terms is $-BD(v)+(\alpha/t)\int_1^N D(v-u)\,du$. Its absolute value is negligible since $v-N>30$.

For the count in the last term distinguish one large prime. The remaining exponent is $w$. The respective densities before multiplication by $c$ are
$$1/v+\int_1^{v-N}\frac{\omega(w)}{v-w}\,dw,\qquad
-1/v+\int_1^{v-N}\frac{D(w)}{v-w}\,dw.$$
The atom is necessary. As $D=-\rho'$ on this range, the second expression is at least $-\rho(v-N)/v$. Consequently the unsigned density **plus the absolute signed density** is bounded by
$$\int_1^{v-N}\frac{\omega(w)+D(w)}{v-w}\,dw+2\rho(v-N)/v.$$
All negligible terms together are below $10^{-12}$ using $\rho(r)\le1/\lfloor r\rfloor!$. On $[1,3]$ the numerator in the integral equals $2/w$ exactly. On $[3,5]$ and $[5,\infty)$ it is bounded above by $.672$ and $.569$ using $\rho(2)/3$ and $\rho(4)/5$ respectively in addition to $.568$. Thus bound the integral by
$$2(1.099)/(v-3)+2(.672)/(v-5)+.569(1.860)$$
since $\log((b-5)/N)<1.860$ for these rows.

Multiply the resulting unsigned plus absolute signed density bound by the half-width $t\rho(s-1)/s$ with $s=t/2-v$. This uses the common ordinary density of 030. Bound each factor separately on the 6000 slices of width .001. The arithmetic is in shared/tables/r25_affine.py with r24_middle.py. At $t=125$ the remaining allowance after subtracting $.86$ is $.001823881$. At $124$ this upper price misses by $.002720964$. Neither figure bounds the signed correlation itself.
