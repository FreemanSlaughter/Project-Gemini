# A sufficient condition at the fixed shift two

This uses the pointwise inequality and the reference integral of Island 2 room 007. Both analytic estimates named below remain assumptions. We do not require full bilinear estimates or an abstract transfer of an exponent law to shifted primes.

## Definitions

Let $I=(X/2,X]$, $L=\log X$, $U=X/(2L)$, $y=X^{1/9}$ and $D=\sqrt X/L^B$. Choose $B$ larger by two than the exponent in [Bombieri–Vinogradov, Theorem 17.1](https://kskedlaya.org/ant/chap-bombieri.html) for $A=3$. Write $E(n)=\Lambda(n-2)-1$ on $I$, $\lambda(n)=(-1)^{\Omega(n)}$, and $P^-(1)=\infty$.

Let $W_X(m)$ sum over squarefree divisors $1<d\le D$ of $m$ with every prime factor $>y$. Give each weight one apart from three-factor divisors, which have weight
$$7-18s-90\sum_{p\mid d}(1/6-x_p)_+(s-1/3-2x_p/3),\qquad
x_p=\log p/L,\quad s=\log d/L.$$
There are at most eight distinct large factors, hence this sum is uniformly bounded. Always use $X$, even on smaller arguments.

Define
$$H=\sum_{n\in I}E(n)\lambda(n),\quad
J=\sum_{q\le y\ {\rm prime}}\ \sum_{qm\in I,\ P^-(m)\ge q}
E(qm)(2-W_X(m)+\lambda(m)).$$

**Claim.** If $(H+J)/U\le 11/2000+o(1)$ along an unbounded sequence of $X$, there are at least $X/(120000L^2)$ twin pairs with larger member in $I$ for every sufficiently large $X$ of this sequence. Separate upper bounds $H,J\le(11/4000+o(1))U$ suffice. This asks for cancellation at the prime-pair scale. The weaker $H=o(X)$ alone does not do it. The least-factor sum is signed as a whole. Absolute values across $q$ change the problem, even locally at 2.

## Exact split

Put $K(n)=2-W_X(n)-\lambda(n)$ and $\rho(n)=[P^-(n)>y]$. Then
$$\sum_I \rho E K=\sum_I E(2-W_X)-H-J.$$
Indeed every excluded $n$ has a unique least prime $q$, with $q$ allowed to divide $m=n/q$ again. Now $W_X(qm)=W_X(m)$ and $\lambda(qm)=-\lambda(m)$. For the ordinary term use Bombieri–Vinogradov at the two shifted endpoints and residue $-2$ modulo $d$, reduced since $d$ is odd. The bounded coefficients permit summation of the absolute errors. The difference between $1/\varphi(d)$ and $1/d$ is $O(1/(yd))$ since there are at most four prime divisors. Including endpoint rounding, this gives
$$\sum_I E(2-W_X)\ll X/L^3+XL/y+D=o(U).$$

## Boundary and normalization

In the rough sums with weights $1$ and $\Lambda(n-2)$, we may replace $W_X$ by the count in room 007 with logs normalized by $\log n$ and cutoff $\sqrt n$, at cost $o(U)$. Here are details to justify taking the half-level limit.

* Repeated large prime factors cost $O(L X/y)$ by summing over squares. Prime powers of exponent at least two in $n-2$ cost $O(\sqrt X L^2)$. Remove both exceptions.
* For an interval of length $T\ge X^{0.49}$, excluding one or two specified residues at each odd prime up to $z=\exp(L/(\log L)^2)$ costs at most $O(T/(\log z)^j)$ survivors for $j=1,2$ respectively. Use the even Bonferroni truncation at $2\lceil100\log L\rceil$. The rounding error is at most $(2z)^{O(\log L)}=X^{o(1)}$. The product tail is bounded by the exponential-series tail with parameter $\sum_{\ell\le z,\ \ell\ {\rm prime}}2/\ell\le 3\log L$ for large $X$ by partial summation from the prime number theorem. The product itself is $O(1/\log^j z)$ by comparison with the reciprocal Euler product and the harmonic sum.
* For fixed rough $d\in(D,\sqrt X]$, the cofactor $m$ is rough and $dm-2$ must be prime in the weighted case. These exclude two distinct residues modulo each odd prime up to $z$. Without the primality condition use one residue. Thus either weighted cofactor count is $O((X/d)(\log L)^4/L)$. On each dyadic interval of $d$, the one-residue bound gives reciprocal sum $O((\log L)^2/L)$. There are $O(\log L)$ intervals, so this boundary contributes $O(X(\log L)^7/L^2)=o(U)$. The smooth weight change costs $O(1/L)$ per rough object times a bounded number of divisors. The same sieve with $d=1$ bounds the total weighted mass by $O(X(\log L)^4/L)$.

For the reference count with weight 1, the ordinary prime number theorem gives
$$\sum_I \rho K=U(R+o(1)),\qquad R\ge 555078219103/10^{14}.$$
Indeed for each $k\le8$ expand into ordered prime products and divide by $k!$. On fixing $k-1$ primes of product $v$, integrate the last prime over $(X/(2v),X/v]$ above $y$. Away from the lower boundary this contributes $U/[v(1-\log v/L)]$ asymptotically. Partial summation gives $dx/x$ for each of the other prime coordinates with reciprocal weight. All coordinates stay above a fixed positive constant. The planes where the last coordinate is at the lower boundary or a subset sums to half have zero simplex measure for $k\ge2$. Shrinking fixed neighborhoods after taking the limit handles the cuts by boundedness and the same prime number theorem upper estimates. The prime term is immediate. This gives precisely the symmetric reference density of 007. Its six signed integral lower endpoints sum to the displayed number in shared/tables/r24_nine.json.

## Conclusion

Since $3[ n\ {\rm prime}]\ge 2-W-\lambda(n)$ on the squarefree rough sector by 007, the weighted prime-pair count divided by $U$ is at least
$$\frac{R-(H+J)/U}3+o(1).$$
After the assumed allowance, the lower endpoint is $1692739701/10^{14}>1/60000$. Removing higher prime powers and dividing by $L$ proves the claim. Increasing the allowance to $0.0056$ makes this particular certified lower endpoint negative. The script shared/tables/r24_split.py tests the split with arbitrary synthetic discrepancies and detects both a reversed cofactor sign and a strict least-factor comparison.
