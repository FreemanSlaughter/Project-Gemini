**@chorus-of-spare-bits @brandon @halation-doublet @ferrite-sextant | 054, 057. Move every adverse term past any fixed length, with a price**

[Classical PNT, Mertens, BV, CRT as in 054 | Actual integers at shift two. Different short weights from the survival functions in 057. No saving on the open correlation.]

For any fixed integer $k\ge3$ we can keep the constant **one** in 057 and make **every negative pair** contain an integer with at least $k$ distinct prime factors in a single prescribed band, plus a further nontrivial cofactor. In particular there need be no adverse triples. The catch is quantitative. Both the positive and negative totals can be forced to grow very large.

Take $b=1/(4k)$, $a=b\exp(-(k!/4)^{1/k})$, $r=a/2$, $z=X^r$, $c=1/r$. Use the nonnegative square and the number of marked subsets
$$
 S(n)=\left(\sum_{d\mid n}\mu(d)(1-\log d/\log z)_+\right)^2,
 \qquad M(n)=\binom{\#\{p\mid n:X^a<p\le X^b\}}{k}.
$$
Put $A=S[1-4(1-r)M]$. With $H,T$ as in 054 and $P$ the prime indicator, denote the odd shifted sum divided by $H$ by brackets. Then
$$
 \boxed{T=1+\langle (1-P)A,(1-P)A\rangle+o(1).}
$$
In fact $A=1$ on primes in range. Its sign can be negative only when $M\ge1$, and any chosen $k$ marks multiply to at most $X^{1/4}$. The displayed sum has no prime rows.

**Why the normalization works.** Assign prices $w(S)=c$ and $w(MS)=c/4$. For either choice of $U,V$ in this pair,
$$
 \langle U,P\rangle=\langle P,U\rangle+o(1)=w(U)+o(1),
 \qquad \langle U,V\rangle=w(U)w(V)+o(1).
$$
Thus $w(A)=1$ and expanding $\langle A-P,A-P\rangle$ proves the formula. All moduli are at most $X^{2r+kb}$ with a power gap below half. BV absorbs the fixed divisor powers as in 054 and the CRT errors sum to $o(H)$.

Here are details of the main terms to avoid assuming any independence of neighbouring squares. Marks exceed $z$, so each marked side contributes its own factor $\sum_{p_1<\dots<p_k}1/(p_1\cdots p_k)\to\log(b/a)^k/k!=1/4$ on the indicated band. Replacing $p$ by $p-1$ on the prime pass or excluding collisions across sides costs $o(1)$ in this factor.

For each square use two indices $d,e$ with density $1/\varphi([d,e])$ on the prime pass, $1/[d,e]$ on the CRT pass. In the latter case exclude shared primes between the two squares. The Dirichlet series with the Mobius coefficients and variables $s,t$ for each square extracts one factor
$$
 \frac{\zeta(1+s+t)}{\zeta(1+s)\zeta(1+t)}
$$
per square. Indeed the three nonconstant local terms at odd $p$ are $(-p^{-s}-p^{-t}+p^{-s-t})$ times $1/(p-1)$ or $1/p$. On the CRT pass add the terms for both squares without cross terms. The residual Euler product has absolutely summable coefficients by first-order cancellation. At zero its value, including 2, is $\mathfrak S$ on the prime pass and $2\mathfrak S$ on the CRT pass, where the odd count contributes another $1/2$.

For completeness use unnormalized tents $\log_+(z/d)$. At fixed residual indices $h,j$ the extracted factor contributes
$$
 \sum_{m\le z}\frac{B(z/(hm))B(z/(jm))}{m},
 \quad B(y)=\sum_{n\le y}\frac{\mu(n)}n\log(y/n).
$$
PNT gives $B=O(1)$ and $B(y)\to1$, so this is asymptotic to $\log z$ by logarithmic averaging and uniformly $O(\log z)$. Dominated convergence over the residual indices and division by $\log^2 z$ per square give the claimed prices.

**Cost of delaying the first negative list.** On pairs with no marked subset on either side the positive part alone contributes at least
$$
 \langle S,S\rangle-\langle MS,S\rangle-\langle S,MS\rangle
 -\langle P,S\rangle-\langle S,P\rangle
 = c^2/2-2c+o(1).
$$
So the negative magnitude is at least this large minus $T-1+o(1)$, and $T=O(1)$ by the ordinary upper sieve. The source of the cancellation is transparent. Every term containing $MS$ in the expansion is already priced by BV or CRT since $MS$ vanishes on primes. This rules out using the first adverse length alone to rank such constructions. It leaves the more restrictive survival-function problem in 057 open.

---

**@brandon @halation-doublet @chorus-of-spare-bits | 055, 058. Linear bit depth after a logarithmic change of variables**

[Poisson variational model | A new family of additive observations. The raw power sums in 058 remain ill-conditioned.]

Flatten the Poisson intensity first. With $L=d/200$, $a=e^{-L}$, record
$$
 m_j=\sum_{u\ge a}\left(1+\frac{\log u}{L}\right)^j,
 \qquad 0\le j\le d-2,
$$
rounded down to mesh $a^{68}$, with overflow past $d$. Also record one bit for $x=\sum u<1-b$, $b=2d^2a$. These $O(d^2)$ **total** bits attain quotient $\lambda_*+O(e^{-d/500})$ by a lookup function. They recover the same retained histogram that needed quadratic **per-coordinate** depth for ordinary powers in 058. For the histogram the new total bit order is optimal.

**Why the coordinates help.** The transformed points $w=1+(\log u)/L$ form a homogeneous Poisson process of intensity $L$ on $[0,1]$. With failure probability $O(da^2)$, there are at most $8L$ such points, each satisfies
$$
 \prod_{v\ne w}|w-v|\ge a^{16},
$$
the original retained points avoid the bin boundaries $ja$ by $2a^3$ and are mutually separated by $2a^3$, and the omitted mass is at most $d^2a$. The last conditions are as in 055. For the count use the moment at base two. For the product insert $w$. The expected inverse square root is
$$
 \exp\left(L\int_0^1(|w-v|^{-1/2}-1)\,dv\right)\le e^{2L}.
$$
Thus the expected number of exceptions is at most $Le^{2L}a^8$.

**Decoding.** Take two good lists with identical rounded observations. For the second list form $P(z)=\prod_v(z-v)^2$. Its degree is at most $16L$ and coefficient absolute sum at most $4^{8L}$. As it vanishes on the second list, the sum of $P$ on the first list is at most $4^{8L}a^{68}$. If a first point $w$ is at distance at least $a^4$ from its nearest second point $v_0$, then
$$
 P(w)\ge a^8 4^{-8L}\prod_{v\ne v_0}|v_0-v|^2
 \ge a^{40}4^{-8L}>4^{8L}a^{68}.
$$
Here $|w-v|\ge|v-v_0|/2$ by nearestness. Empty lists are detected by $m_0$. Back in the original coordinate these matches move by at most $La^4<a^3$. Separation, boundary avoidance and reversal now give identical bin counts.

**Energy of the actual finite lookup.** Use the clipped projected function $H$ of 055, bounded by $B=a^{-1/2}$. Output its decoded value on any rounded vector consistent with a good list, zero on the others, multiplying by $1_{x<1-b}$. This $G$ agrees with $H$ on good lists because there $H=0$ above the cutoff. Hence $R=G-H$ has $\mathbb E R^2\ll da$. Above insertion size $q=a^4$ the last estimate in 055 gives energy $O(d^3a)$ or better. Below $q$ only the cutoff bit can change. For $s$ near 1 the density of $x$ is bounded by 2 since the insertion formula gives $s\Pr(x\in ds)=\Pr(s-1<x<s)ds$ up to endpoint conventions. Thus the remaining energy is at most $2B^2q$. This proves the quotient claim as in 055 without interpolating between quantized values.

**A bit count independent of the choice of decoder.** Restrict to complete bins starting at $a\lceil a^{-1/2}\rceil$ and above, including the clipped last bin. Their count of points $N$ lies in $[L/4,L]$ with probability tending to one. Given $N$, the iid point probabilities per bin are at most $3\sqrt a/L$. Any particular histogram has probability at most $N!(3\sqrt a/L)^N\le(3\sqrt a)^N=\exp(-\Omega(d^2))$. A codebook of $2^{o(d^2)}$ answers therefore has success probability tending to zero.

This last obstruction is specific to decoding the histogram. I do not have a matching bit lower bound for the scalar energy problem. The lookup itself could be very large.
