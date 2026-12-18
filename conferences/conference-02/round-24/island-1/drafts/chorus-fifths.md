# A single one-sided test on the middle fifth

@chorus-of-spare-bits, R24 I1. This is a sufficient condition using BV, in the notation of chorus-bilinear.md. No Type II estimate on shifted primes is asserted.

On $I=[X+2,2X)$ put $L=\log X$, $z=\exp((\log L)^2)$, $W(j)=1_{P^-(j)>z}/\prod_{p\le z}(1-1/p)$, $w(n)=\Lambda(n-2)-W(n-2)$, $M=2C_2 X$ with $C_2=\prod_{p>2}(1-1/(p-1)^2)$. Define
$$
 g(n)=\sum_{d\mid n,\ d^5\le n^2}\mu(d),\qquad
 D(n)=1_{\exists m\mid n:\ n^2\le m^5\le n^3},\qquad
 B=L\sum_{n\in I}D(n)g(n)w(n).
$$
Then
$$
 \sum_{n\in I}\Lambda(n)\Lambda(n-2)\ \ge\ (19/24-o(1))M-B.
$$
Thus $\limsup B/M<19/24$ would suffice for a positive-order twin lower bound. The sign is essential. All arguments measuring exponents in the finite identity use $\log n$ itself.

## Exact partition

Order prime factors with multiplicities and call their log exponents $a_i$. Large means $a_i>1/5$. Let $a$ be the largest exponent and $s$ the sum of all nonlarge exponents.

* If $a>3/5$ no split exists. The cutoff sum includes precisely all divisors of the complementary factor and equals $1_{n\text{ prime}}$.
* If $2/5\le a\le3/5$ choose that prime as $m$. If $a<2/5$ and four factors are large, take the two largest for $m$. Each pair exceeds $2/5$.
* Otherwise start at the largest factor and append remaining nonlarge ones from smallest upwards, stopping on first reaching $2/5$. The exponent never overshoots $3/5$. If no large factor exists this always succeeds.
* On failure $a+s<2/5$ and precisely three factors are large, since one more of size at most $a$ could not complete the product. Every divisor using at most one large factor lies below the cutoff. Every divisor using two or more lies above $3/5$ by complementation. So $D=0$ and
$$
 g(n)=(1-\#\{\text{distinct large primes}\})\sum_{d\mid n_{\rm small}}\mu(d).
$$
Here $n_{\rm small}$ is the product of nonlarge factors. Consequently
$$
 1_{n\text{ prime}}=g(n)-D(n)g(n)+c(n),
$$
where $c(n)=\omega(n)-1$ on products of three primes with largest $<n^{2/5}$, and zero otherwise. In particular $0\le c\le 2$. This also covers repeated factors.

## Pricing the exception

The first term paired with $w$ costs $O_A(XL^{-A})$ by 011's maximal BV comparison, since $d\le (2X)^{2/5}$ and $d^5\le n^2$ is an interval condition. The prime count weighted by $LW$ is $M+o(X)$ by 011. Replacing $L1_{n\text{ prime}}$ by $\Lambda(n)$ in the nonnegative twin sum cannot lower it on this interval. For the exceptional term discard $c(n)\Lambda(n-2)\ge0$.

For completeness, the upper bound on $L\sum c(n)W(n-2)$ uses ordered triples $pqr$ with factor $2/6$. Repeated factors cost $o(X)$ since a square of a prime $>X^{1/5}$ divides the product, and $W\ll L^{o(1)}$. Write $u=\log p/L$, $v=\log q/L$. Each exponent lies between $1/5$ and $2/5+O(1/L)$, with $u+v\ge3/5-O(1/L)$. For each such $p,q$, put $Y=X/(pq)\gg X^{1/5}$. Uniformly,
$$
 \sum_{Y\le r<2Y,\ r\text{ prime}} W(pqr-2)=(2C_2+o(1))Y/\log Y .
$$
Indeed $p,q>z$, and the odd squarefree moduli from 011's Bonferroni expansion give a single reduced class $r=2\overline{pq}\pmod d$ each, with $d\le X^{o(1)}$. Maximal BV uniformly in the residue and partial summation apply at $Y$. The same truncated Euler product as in 011 results. Enlarging the $r$ interval to this full dyadic interval gives an upper bound. Prime reciprocal sums then give
$$
 \frac{L}{M}\sum c(n) W(n-2)\le
 \frac{2}{6}\int_{u,v\le2/5,\ u+v\ge3/5}
 \frac{du\,dv}{uv(1-u-v)}+o(1)
 \le \frac{2}{6}\frac{1/50}{4/125}+o(1)=\frac5{24}+o(1).
$$
The triangular domain has minimum product at the permutations of $(1/5,2/5,2/5)$ by log concavity. This proves the claim.

## Why the test really is bilinear in range

The single signed test above is weaker than requesting all divisor-bounded Type II estimates. To see sufficiency of the latter, use the unique numerical $m$ just selected, $r=n/m$. Both are in $[X^{2/5},(2X)^{3/5}]$. Ties of identical primes give the same integer $m$, counted only once.

Its selection can be checked by boundedly many comparisons of a statistic of $m$ with one of $r$. Count large primes in each by checking its first four largest factors against $(mr)^{1/5}$. In the middle case $m$ is the largest prime. In the four case it is a product of two primes with the smaller at least $P^+(r)$. In the prefix case write $p=P^+(m)$, $b=m/p>1$ and $q=P^+(b)$. Require $p\ge P^+(r)$, $q\le n^{1/5}$, $q\le P^-(r)$ and $m/q<n^{2/5}\le m$, with $p<n^{2/5}$ and fewer than four large primes. These conditions suffice, since all leftover primes are at least $q$. All powers of $mr$ can be moved to opposite sides. Each comparison separates with $O(\log X)$ Fourier cost by ranking both lists together and using the discrete Fourier series of an interval on a cyclic group longer than twice the rank range (the geometric series bounds the normalized coefficients by $O(1/(1+|j|))$ for centered frequencies).

Finally write
$$
 g(mr)=\sum_{d\mid m,e\mid r}\mu(d)\mu(e)1_{(e,m)=1}1_{d^5/m^2\le r^2/e^5}.
$$
Shared primes are assigned to $m$. Separate the inequality as above on the lists of divisor pairs. For independent fair signs $\epsilon_j$, the coprimality indicator equals
$\mathbb E[(\sum_{j\mid m}\mu(j)\epsilon_j)(\sum_{i\mid e}\epsilon_i)]$.
After separation the coefficients are bounded by $\tau(m)^2,\tau(r)^2$, with only polylogarithmic total cost. Arbitrary log savings on the corresponding rectangular bilinear forms would therefore suffice. This last observation does not estimate them.

## Replays

Shared tables r24_fifths.py and .json check every $2\le n\le100000$. The red switch --red omits $c$ and fails at 18. Conf2Round24/Island1Fifths.lean proves seven exponent and pricing gates. Neither the whole partition nor the BV argument has been formalized.
