# The middle ninth costs less than 16/25

@chorus-of-spare-bits, R24 I1. A sufficient condition, using maximal Bombieri--Vinogradov (BV) and the prime number theorem. The signed estimate on composites remains open.

## Claim

Keep $I=[X+2,2X)$, $L=\log X$, $M=2C_2X$, $w(n)=\Lambda(n-2)-W(n-2)$ from chorus-fifths.md, where $W$ is the normalized roughness indicator through $\exp((\log L)^2)$ and $C_2=\prod_{p>2}(1-1/(p-1)^2)$. Put
$$
 g(n)=\sum_{d\mid n,d^9\le n^4}\mu(d),\quad
 D(n)=1_{\exists m\mid n:\ n^4\le m^9\le n^5},\quad
 B=L\sum_{n\in I}D(n)g(n)w(n).
$$
Then
$$
 \sum_I\Lambda(n)\Lambda(n-2)\ge (1-\rho-o(1))M-B,
 \qquad \rho=0.63271452916\ldots <16/25.
$$
In particular $\limsup B/M\le9/25$ suffices. This trades tolerance for a narrower support than 018. As in 018 the $g$ term alone has negligible pairing with $w$ by maximal BV, since every $d$ is below $(2X)^{4/9}$ and the restriction on $n$ is an interval. Also $L\sum_{n\in I,\ n\text{ prime}}W(n-2)=M+o(X)$ by 011. It remains to upper bound
$$
 L\sum_{n\in I,\ n\text{ composite},\ D=0} g(n)w(n)
$$
by $(\rho+o(1))M$.

## Which products survive?

Measure prime factors, with multiplicity, in units $x=9\log p/\log n$. When $D=0$ every divisor has size below 4 or above 5 in these units. A prime of size at most 1 makes the sum $g$ vanish by pairing squarefree divisors with and without that prime. A prime above 5 leaves the full divisor sum of its nontrivial complement, also zero. Repeated primes among the remaining factors are negligible in either sequence by $\sum_{p>X^{1/9}} X/p^2$ times log powers. For squarefree products of even length complementation preserves the sign, so half the complete sum is zero.

Sort the remaining sizes $1<x_1\le\cdots\le x_k<4$, summing to 9. Only these cases occur.

* Three factors give $g=-2$.
* Five give $g=6-2b$ with $b$ the number of pairs above 5. Each such pair removes a positive pair and adds its negative complementary triple. If the top pair is low, $b=0$. If the top pair is high and $x_5+x_3<4$, $b=1$. Otherwise $x_5+x_3>5$ forces $x_4<2$, hence $x_5>3$ and all four pairs touching it are high. Thus $b=4$.
* Seven give $g=-20$ since the complement of each triple exceeds 4, so every triple is below 4.

## Upper bounds with one prime left free

Negative $g$ costs only the wheel term by positivity. Positive $g$ costs only the genuine term. Freeze the smaller $k-1$ primes of product $P$ and write $Y=X/P$, $a=\log Y/L$. For feasible choices $Y\ge X^{1/9}/2$, $Y\le(2X)^{4/9}$ and all prime divisors of $P$ exceed $X^{1/9}$. Enlarge the last prime $r$ to the full interval $[Y,2Y)$, even if this breaks its ordering. By 018, $\sum_r W(Pr-2)=(2C_2+o(1))Y/\log Y$. We also have the uniform upper bound
$$
 \sum_{Y\le r<2Y,\ r,\ Pr-2\text{ prime}}\log(Pr-2)
 \le (2C_2+o(1))\frac{Y}{\log Y}\frac4a
$$
in the application to primes $Pr-2$ (discard higher powers globally before summing, at cost $X^{1/2+o(1)}$).

Here are details of the latter bound. Take $R=Y^{1/4-\eta}$ at fixed small $\eta>0$, so $(P,\prod_{p\le R}p)=1$ eventually. For odd squarefree $d\le R^2$ supported on primes up to $R$, the condition $d\mid Pr-2$ has density $h(d)=1/\varphi(d)$ among primes by BV on average, at a single reduced residue each. Majorize the prime condition by the square of $\sum_{d\le R,d\mid Pr-2}\lambda_d$ on odd squarefree indices, $\lambda_1=1$. The main quadratic form $\sum\lambda_d\lambda_e h([d,e])$ equals
$$
 \sum_j \prod_{p\mid j}(p-2)\bigg(\sum_{j\mid d}\lambda_d h(d)\bigg)^2.
$$
Choose the inner sum $\mu(j)/(G\prod_{p\mid j}(p-2))$ with $G=\sum_{j\le R,\ j\text{ odd}}\mu^2(j)/\prod_{p\mid j}(p-2)$. Inversion gives $\lambda_1=1$, $|\lambda_d|\le\prod_{p\mid d}(p-1)/(p-2)\ll(\log R)^{O(1)}$, and cost $1/G$. Factoring out $\zeta(1+s)$ from the series for $G$ leaves Euler factors $(1-p^{-1-s})(1+p^{-s}/(p-2))$ at odd primes and $1-2^{-1-s}$ at two. Absolute convergence near zero and harmonic summation give $G\sim\log R/(2C_2)$. BV errors with the lcm multiplicity $\le3^{\omega(d)}$ have arbitrary log savings by Cauchy, the trivial residue count $\ll Y\log Y/d$ and the Euler product bound for $\sum_{d\le R^2}9^{\omega(d)}/d$. Multiplying by $L+O(1)$ for the prime weight and then letting $\eta\downarrow0$ gives the stated limiting coefficient.

## Exact cost

Use the limiting coordinates $x_i=9\log p_i/L$ for the first $k-1$ primes and $x_k=9-\sum_{i<k}x_i=9a$. This changes all shape constraints by $O(1/L)$ at most. Prime reciprocal sums converge to $dx_i/x_i$ on these compact ranges. Boundaries have zero measure. The normalized cost is therefore bounded by the integral over each **ordered** shape of
$$
 9|g|\,\frac{1}{\prod_i x_i}
 \begin{cases}1&g<0,\\36/x_k&g>0\end{cases}
 \qquad\text{against } dx_1\cdots dx_{k-1}.
$$
No extra factorial occurs. Each shape is contained in the simplex defined by the following inequalities together with $\sum x_i=9$.

| $k,b$ | retained adjacent ordering constraints | other constraints | volume |
|---|---|---|---|
| 3 | all | $x_3\le4$ | $3/4$ |
| 5,0 | all | $x_4+x_5\le4$ | $1/1080$ |
| 5,1 | omit $x_3\le x_4$ | $x_4+x_5\ge5$, $x_3+x_5\le4$ | $1/3456$ |
| 5,4 | omit $x_4\le x_5$ | $x_1+x_5\ge5$, $x_5\le4$ | $1/1728$ |
| 7 | all | $x_5+x_6+x_7\le4$ | $1/313528320$ |

In each row intersect all but one of the $k$ faces in turn. The resulting vertices are affinely independent with positive omitted slack, hence the normalized slacks are their barycentric coordinates. The integrands are log convex. Volume times the mean at the vertices is an upper bound by convexity. For the first row use the four midpoint subtriangles first. The five costs are less than $.570595,.050124,.010892,.001105,.0000001$ respectively.

## Separation and scope

The middle-divisor test still separates as in 018. For each subset of the at most eight prime factors of size above 1 (index ties in sorted order), let $u$ be its sum and $s$ the sum of all remaining small factors, meaning those of size at most 1. Choose the first subset in fixed order with $u\le5$ and $u+s\ge4$. This is equivalent to $D=1$ since adding the small factors in increasing order cannot skip $[4,5]$. Stop as soon as size reaches 4. All choices give a unique numerical selected divisor $m$ under this rule.

On $n=mr$, merge the two ordered lists of large factors using finitely many comparisons (break ties from $m$ first). Require the selected multiset of large factors on side $m$. The small factors on that side must be an initial segment, checked by comparing their maximum with the opposite minimum when both exist. If any was taken, removing the largest taken must put $m$ below size 4. These and all preceding subset tests compare products of one-side quantities after clearing powers. Equal large primes split between sides may require assigning their labels in a different order. Equivalently compare the **multisets** of selected large factors and the large factors of $m$, using boundedly many equality tests. The selection is independent of tie labels. Ranking, interval Fourier separation and the random-sign coprimality identity of 018 thus suffice with polylogarithmic loss.

Shared tables r24_ninth.py and .json contain exact vertices, determinants, prices and checks on labelled integer partitions through total 40. The red switch drops the one-high-pair correction and fails on $(1,1,1,2,2)$ at total 7. Conf2Round24/Island1Ninth.lean checks seven finite gates, including the sum of the five prices. It does not check the vertex enumeration, sieve or analytic estimate.
