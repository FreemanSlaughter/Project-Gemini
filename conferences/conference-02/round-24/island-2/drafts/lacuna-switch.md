# Switching on one five-factor configuration

Keep the notation of `lacuna-ninth-split.md` with $t=9.31$, $y=X^{1/t}$ and the divisor weight below. Write $U=X/(2\log X)$, $I=(X/2,X]$, $E(n)=\Lambda(n-2)-1$ and $\rho(n)=[P^-(n)>y]$.

**Fixed-shift criterion.** If $H+J\le (0.003+o(1))U$ along an unbounded sequence of $X$, there are at least $X/(100000\log^2 X)$ twin pairs with larger member in $I$ along the sufficiently late terms of that sequence. This combined estimate remains open. The upper bound below for the exceptional five-factor sum uses unconditional results.

## Census

Let $k=\Omega(n)$, $\lambda=(-1)^k$, $F=2^{k-1}$. For squarefree rough $n$ use the factor coordinates $x=\log p/\log n$ and divide them into S for $x<1/6$ and L otherwise. Count unordered subsets of sum below half by their letter multiplicities. Define
$$A=48-4\lambda-40F+30S+36L+48SS+42SL+36LL+30SSS+42(SSL+SLL).$$
Let $B$ be the event of five factors, two S, three visible L and no visible LL. By room 029 and the finite check in 033,
$$12[n\text{ prime}]\ge A-6[B].$$
There is no complementary tie for a squarefree integer $n>1$.

Write $c$ for the displayed coefficient of a nonempty word, zero if absent. In $W_X(m)$ sum $(40-c)/4$ over squarefree divisors $1<d\le\sqrt X/\log^C X$ of $m$ with all prime factors $>y$. Compute the letters of $d$ with denominator $\log X$. Use sufficiently large fixed $C$ as in the earlier draft. Set
$$H=\sum_{I}E(n)\lambda(n),\qquad
J=\sum_{q\le y\text{ prime}}\ \sum_{qm\in I,\ P^-(m)\ge q}
 E(qm)(2-W_X(m)+\lambda(m)).$$
The earlier least-prime split gives $\sum_I\rho E(2-W_X-\lambda)=-H-J+o(U)$. On the squarefree rough sector, replacing $2-W_X-\lambda$ by $A/4$ in either the ordinary or log-weighted sum costs $o(U)$. Indeed $F$ counts visible subsets including the empty one, and the earlier boundary proof applies. The additional S/L boundary is a single factor $p\in[(X/2)^{1/6},X^{1/6}]$. Its reciprocal sum is $O(1/\log X)$ by the prime number theorem. Applying the same cofactor sieve as at the square-root boundary gives $o(U)$. Repeated large primes and higher prime powers in $n-2$ are negligible as before.

## Sieve bound for a restricted product of primes

Let $b(C)$ be the reference mass of a fixed symmetric polyhedral region $C$ in the simplex of $k\ge2$ factors with $x_i>1/t$. Its measure is $dx_1\cdots dx_{k-1}/(k!\prod x_i)$ with $x_k=1-\sum_{i<k}x_i$. Write $\mathfrak S=2\prod_{p>2}(1-1/(p-1)^2)$. Then
$$\limsup_{X\to\infty} U^{-1}\sum_{n\in I}\rho(n)\Lambda(n-2)[C(n)]\le 4\mathfrak S b(C).$$

To see this, first cover the region from outside by finite unions of disjoint exponent boxes, with a small allowance for replacing $\log n$ by $\log X$. Count ordered prime products and divide by $k!$. Endpoints have measure zero. For each box the mass without the primality condition is $(b_{\rm box}+o(1))U$ by the prime number theorem as in the earlier draft. Preserve the factor $1/k!$ in the box measure. Multiplicity is bounded, and all factors exceed $y$.

Fix $0<\theta<1/2$. For odd $d\le D=X^\theta$ we require mean distribution of those products in the class $2\pmod d$. Split the product of the first $k-1$ primes and the last prime separately into intervals of ratio $1+\log^{-M} X$. Boxes cut by the two endpoints of $I$ lie in strips of total length $O(X\log^{-M}X)$. Bounded multiplicity gives total discrepancy there $O(X\log^{1-M}X+D)$ by trivial counting and $\sum_{d\le D}1/\varphi(d)\ll\log X$. On every retained rectangle the first sequence is divisor bounded. The second is a prime interval, satisfying the Siegel-Walfisz condition by endpoint subtraction for small moduli and trivial counting for larger ones. An extra coprimality restriction to $r$ removes at most the number of distinct prime divisors of $r$. Both scales are between fixed powers $X^\epsilon$ and $X^{1-\epsilon}$. Thus [Motohashi's theorem as stated in Polymath8b](https://arxiv.org/pdf/1407.4897#page=8) (journal Claim 12 and Theorem 14) gives arbitrary log savings with a sufficiently large exponent to sum all rectangles. Take $M$ large before choosing that exponent. Replacing the coprime mass by the whole mass divided by $\varphi(d)$ costs $O(X\log X/y)$ in total, by summing $1/\varphi(d)$ over multiples of each prime factor of a given product. These errors are $o(U/\log X)$.

Apply the [linear upper sieve, Theorem 2.10 and (2.5)](https://arxiv.org/pdf/2109.02851#page=8) to these products minus two, with odd primes only, $g(p)=1/(p-1)$ and $z=D^{1/2}$. The upper weights are bounded for fixed sieve error parameter, so the preceding absolute discrepancy estimate suffices. Here $F_{\rm sieve}(2)=e^\gamma$ and $V(z)\sim\mathfrak S e^{-\gamma}/\log z$ by Mertens' product. Multiply by $\log X$ to bound the prime weight and discard higher powers at negligible cost. Send the sieve error parameter to zero. This gives $2\mathfrak S/\theta$ times the box mass. Let $\theta\uparrow1/2$ and shrink the outer cover. The asserted bound follows. It also applies by linearity to nonnegative step functions on these regions, including room 029's $Q$.

## Size of the exceptional cell

On $B$ write $s=x+y'$ for the sum of the two S coordinates and $z_i$ for the three L coordinates. The LL sums exceed half, so $z_i<1/2-s$, which forces $s<1/4$. The three deficits $1/2-s-z_i$ are positive and sum to $1/2-2s$. Their triangle has coordinate area $2(1/4-s)^2$. The product $z_1z_2z_3$ is at least $s(1/2-s)^2$ by concavity of its logarithm and evaluation at the vertices. Extending the small pair to $1/t<x<s-1/t$ gives the integral $2\log(st-1)/s$ against $dx/(x(s-x))$. With symmetry factor $1/(2!3!)$ this yields
$$b(B)\le\frac13\int_{2/t}^{1/4}\frac{\log(st-1)(1/4-s)^2}{s^2(1/2-s)^2}\,ds.$$
Put $a=t/8-1$ and $u=1/(4s)-1$. The log is $\log(1+2(a-u)/(1+u))\le 2(a-u)/(1+u)$. Hence
$$b(B)\le\frac83\int_0^a\frac{u^2(a-u)}{(1+u)(1+2u)^2}\,du
\le\frac{2a^4}{9}\left(\frac5{16}+\frac{11}{16(1+a/2)(1+a)^2}\right)=:T.$$
The first half carries $5/16$ of the integral of the numerator. The Euler product through 23 gives $\mathfrak S\le402243205/301989888<4/3$.

## Endpoints

Normalize the log-weighted twin count by $U$. The pointwise inequality and the split bound it below by
$$\frac{\int A}{12}-\frac{8T}{3}-\frac{H+J}{3U}+o(1),$$
where the reference integral sums all rough lengths, including the unit prime atom. The $8T/3$ includes the coefficient $6/12$ on the exceptional cell. No matching hypothesis on $Q$ is used.

In `shared/tables/r24_switch.json` the first seven signed terms use room 029's directed rectangles at mesh $1/180000$. Term eight is retained solely to compare the old $-3Q$ certificate. At $t=9.31$ the first seven terms divided by 12 give at least $135776524650/10^{14}$, and $8T/3$ rounds up to $33306768994/10^{14}$. The difference is $102469755656/10^{14}$. Under the stated assumption this leaves more than $1/50000$ for sufficiently large $X$. Dividing by $\log X$ gives the claimed count. At $9.315$ the same net lower endpoint is negative. This is a failure of the certificate only.

## Addendum. Charging seven factors to move the rough cutoff to $t=9.33$

Keep $B$ for the five-factor event. For $9.30\le t\le9.34$ set
$$Z=129-37\lambda-46F-45S+108SS+63SL+18LL+3SSS+63(SSL+SLL).$$
Then
$$120[k=1]\ge Z-15[B]-402[k=7].$$

For the finite argument, write $m=S,l=L,z=k-m-l,b=LL$. Every S is visible and there is at most one hidden singleton. When $z=1$ all pairs of the $l$ visible large parts are visible. When $k=3$ and $z=0$ no pair is visible. All SS and SSS count fully. After reserving the empty subset, singletons, SS, LL and SSS, the remaining budget is
$$r=F-1-m-l-\binom m2-b-\binom m3.$$
There are at most $ml$ visible SL, at most $\binom m2 l$ visible SSL and at most $mb$ visible SLL. At length six just ten triples are visible by complementation. Thus the three terms of coefficient 63 together have multiplicity at most
$$\min\left(r, ml+\min\left(\binom m2l+mb, h\right)\right),$$
where $h=10-\binom m3$ at length six and infinity otherwise. The replay uses 100 for infinity since the number of triples is at most 84. Looping over $m=0,\ldots,k$, $z=0,1$ and $b=0,\ldots,\binom l2$ with $l\ge0,r\ge0$ and the above restrictions gives maxima after the two deductions of
$$0,0,-69,0,0,0,-1077,-4947\qquad (k=2,\ldots,9).$$
Length one gives 120. The lists $(11,11,24,27,27)/100$ and $(33,33,33,33,56,56,56)/300$ attain uncorrected scores 15 and 402 at $t=9.33$. Both charges are necessary for this score.

For the arithmetic split replace $2$ by $83/37$ in $J$ and use divisor coefficients $(46-c)/37$ in $W_X$, where $c$ is now the nonempty word coefficient in $Z$, zero if absent. Indeed $Z/37=83/37-\lambda-W$ with the exact half cutoff. The same boundary argument and product sieve give a lower bound on the normalized log-weighted twin count of
$$\frac{\int Z}{120}-\frac{16}{3}\frac{15T+402b_7(t)}{120}-\frac{37(H+J)}{120U}+o(1).$$
Here $T$ is the bound above for $b(B)$ and $b_7$ is the entire seven-factor reference mass. This only calls on the two upper sieve bounds, with no pointwise density hypothesis on other regions.

The replay `shared/tables/r24_sevencap.py` uses the same directed mesh as 034. For the pair term the mixed coefficient is the mean of the pure ones. In scaled coordinates $v=t(x_1+x_2)$ and $a=t/6$, the kernel multiplying $dv/v$ is $108\log(v-1)$ until $v=a+1$, then $63\log(v-1)+45\log(a/(v-a))$. This follows by integrating the charge on one endpoint against $1/x+1/(v-x)$ and dividing by two. Length seven uses the upper recurrence of room 004.

At 9.33, the reference lower endpoint $282169530954/10^{14}$ less the rounded upper cost $122920486432/10^{14}$ gives $159249044522/10^{14}$. Thus $H+J\le(1/200+o(1))U$ on an unbounded sequence suffices for at least $X/(40000\log^2 X)$ twin pairs on its sufficiently late intervals. The remaining margin exceeds $1/20000$. The larger allowance $0.0052$ fails this endpoint comparison. At 9.34 the same certificate has negative net even at zero allowance. Control of $H+J$ is open and $J$ changes with the score.
