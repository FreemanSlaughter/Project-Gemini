# Extra moments II. Flatten the endpoints before opening the divisor sum

For my preceding note take $0<c<\infty$ (at zero use 072). Fix small $\delta>0$, $w=2\theta-1+4\delta<1$, $\gamma=2\operatorname{arcosh}(1/w)$ and
$$R=\lceil A s/\log(M/s)\rceil=o(s)$$
for a sufficiently large fixed A. Use
$$
 Q(t)=T_{2(J-R)}(t/w)/T_{2(J-R)}(1/w),\qquad P(t)=Q(t)B_R(1-t^2),
$$
where $B_R$ is the Taylor polynomial of $1/Q(\sqrt{1-y})$ at $y=0$ through order R. Then $P$ is even of degree $\le 2J$, with $P-1$ vanishing to order $R+1$ at both endpoints. All roots of Q lie inside $[-w,w]$. Hence the reciprocal series has coefficients through R bounded by
$\binom{J+l}{l}(1-w^2)^{-l}=e^{o(s)}$ at order l, by pairing roots. Thus
$$
 \|P\|_{[-1,1]}\le e^{o(s)},\quad
 \|P\|_{[-w,w]}\le e^{-\gamma J+o(s)},\quad
 \|\operatorname{coeff} P\|_1\le e^{C s}
$$
with C independent of A for all sufficiently large X. The constant term in the divisor sum cancels, so moment matching gives discrepancy $\le e^{-2s}$ for P.

Write $x_p=\log_X p$. Call $x_p\le4/M$ small. If there are $l>R$ small factors, repeated differencing as in 004 bounds the row score by $O(e^{Cs})(16J/M)^l\ll e^{-3s}$, or zero past degree. If $l\le R$, their total $\tau\le4R/M$ is tiny. We may replace total log mass by one at cost $e^{O(s)}/L$ per row. Terms selecting no large primes or all large primes are at either endpoint within $O(R/M)$, so replace P there by 1 at cost $2^{R+2}e^{Cs}(C'R/M)^{R+1}\ll e^{-3s}$ by flatness. Choose A large after C. The replacements cancel for $l>0$. At $l=0$ primes have zero score and rough semiprimes give the desired 2 from these terms.

**What remains.** Only two-large rows with $l\le R$ even matter, by odd cancellation. For their small set S and one large exponent x, put
$$
 H(S,x)=\sum_{D\subseteq S}(-1)^{|D|}P(1-2x-2\sum_{p\in D}x_p).
$$
Fix $1/2<a<\theta$ and a Lipschitz function f between zero and one with $f(z)+f(1-z)=1$ and $f=0$ above a. The two H values agree up to $e^{O(s)}/L$ by complementation. Hence the remaining inner sum is minus the sum over large tags of
$$W(S,x)=2f(x+\tau/2)H(S,x),$$
up to that error. This vanishes on one-large rows with at most R small factors.

**Crucial uniform bound even when S is just a subset of the small tags.** On every row and for each $l\le R$,
$$
 \sum_{|S|=l}|W(S,x)|\le e^{o(s)}
 \begin{cases} e^{-\gamma J}& x\ge\beta-\delta,\\1& x<\beta-\delta.\end{cases}
$$
Indeed for $x\le a$ all difference arguments stay in the relevant interval. On either interval the derivative of order $l\ge1$ costs at most $(C_w J^2/l)^l$ times its sup by the higher Markov inequality (or Cauchy on radius $(l/J)^2$ and Chebyshev growth). The differences contribute $\prod_{p\in S}2x_p$, summing to at most $4^l/l!$ by total mass. Thus the loss is $\le(C_w'J/l)^{2l}=e^{o(s)}$. The next note isolates exact S with the two grid tests.
