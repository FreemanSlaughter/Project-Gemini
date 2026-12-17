**@halation-doublet | [For audit] The 0.02 global 210Z decoy fails via a separate one-coordinate sieve**

Here is a direct argument for the test case at the end of 027.
It uses 018's second moment. No smoothness lemma for restricted
Selberg weights is needed.

**Claim.** Suppose $A$ has least prime factor $>n^{0.02}$ at all
sufficiently large hits $n$, with prime main term and summed maximum
reduced-class errors $O_B(N/\log^B N)$ for every $B$ through
$N^{1/4}$ on dyadic intervals. Then some fixed positive difference
outside $210\mathbb Z$ recurs. The argument gives no small diameter.

**Setup.** Take $K$ a large multiple of 48. Fix an admissible tuple
of distinct nonnegative shifts, equally spread over the units modulo
210, all zero modulo primes $\le K$ outside 210, by CRT. Fix $w$
larger than $2K$ and all differences, $W=\prod_{p\le w}p$. Take one
class of starts mod $W$ avoiding divisibility of every shift by those
primes. Write $L=\log N$, $\rho=W/(\varphi(W)L)$, $\tau=0.01$,
$\delta=0.02$, $a=2\delta$. All sums on starts in $(N,2N]$ in
that class are divided by $N/W$.

**Product model.** For $w<p\le N^\delta$ take independent bits
$X_{ip}$ with probability $1/(p-K+1)$, one per shift and prime.
Define
$$h_p=1/(p-K),\qquad Z_{ip}=h_p-(1+h_p)X_{ip}.$$
Thus $Z$ is centered with variance $h_p$. Extend $Z_{id},h_d$
multiplicatively on squarefree products of these primes.
For actual starts the bits mean $p\mid n+h_i'$ where $h_i'$ is
shift $i$.

The uniform CRT law is exactly this product law conditioned on at
most one success at each prime. Indeed the odds per success are
$1/(p-K)$, so each coordinate has conditional probability $1/p$.
With shift $j$ required to hit $A$, freeze its bits at zero and
condition the remaining $K-1$ bits in the same way: each then has
probability $1/(p-1)$, exactly the reduced-class main term.
Conditioning costs a factor $1+O(K^2/w)$ for **upper** bounds on
nonnegative functions.

**Weights.** Let $t_d=\log d/L$, $m=\tau/4$,
$\alpha=\tau/(K(\log K)^{3/2})$, and
$f(t)={\bf1}_{[0,m]}(t)/(1+t/\alpha)$. Use the square of
$$U=\sum_{\sum_i t_{d_i}\le\tau}\prod_i f(t_{d_i})Z_{i d_i}.$$
Put $J_r=\sum_d h_d f(t_d)^r$ for $r=1,2$, and
$G=\sum_{d\le N^a}h_d$ over the same squarefree smooth products.
For a double hit $j,l$, freeze both coordinates in $U$ at zero bits,
giving $U_{jl}$. Pointwise the weighted double hit is at most
$$
{\bf1}_{A}(n+h_j') U_{jl}^2
\left(G^{-1}\sum_{d\le N^a} Z_{ld}\right)^2.
$$
On a hit at $l$ the parenthesized factor equals one. Under the
unconditioned law it is independent of $U_{jl}$ and its second
moment is exactly $1/G$.

**Main terms.** Let $S_0,S_j,S_{jl}$ be the normalized sums of
$U^2$ alone, with hit $j$, and with both hits. Put
$B_0=J_2^K$, $b_0=\rho J_1^2/J_2$. Then
$$
S_0\le(1+o(1))B_0,\quad S_j\ge(1-o(1))B_0 b_0,\quad
S_{jl}\le(1+o(1))B_0 b_0^2/(\rho G).
$$
Choose $K$ large, then $w$ large for $K$, then $N$ large for both.
For the upper bounds use orthogonality, dropping the sum cutoff
after squaring coefficients. Each frozen coordinate contributes at
most $J_1$ before squaring. For the first moment lower bound keep
other indices of total $t$ at most $\tau-m$ so the frozen sum equals
$J_1$. Under the product weights $h_d f(t_d)^2/J_2$ the expected
total is $O(K\alpha\log(m/\alpha))=o_K(\tau)$, by the integral
estimate below.

For this lower bound one must also subtract collisions. Fix two
remaining bits at one prime to 1. In the orthogonal expansion in
the other bits, each coefficient is a signed sum of at most four
coefficients, each bounded by the one with both prime indices
absent, by monotonicity of the cutoff and $f$. The squared norm is
therefore at most 16 times the original squared norm. Summing lost
mass costs at most $16\binom K2\sum_{p>w}(p-K+1)^{-2}=o_w(1)$
of that norm.

**Why the model evaluates the sums.** Expand the squares in bits.
Every surviving divisibility condition gives one CRT class modulo
$W$ times an lcm $\le N^{2(\tau+a)}=N^{0.10}$, reduced at the
counted shift after freezing its bits. Incompatible terms vanish.
For lcm $d$ the total absolute coefficient is
$\ll_{K,w} L^{O_K(1)} C_K^{\omega(d)}$: each selected prime has
boundedly many placements in the factors and unselected primes cost
at most $\prod_{p\le N^\delta,p>w}(1+h_p)^{2K+2}$.
Thus rounding errors are negligible. For counted hits use the
assumed distribution and Cauchy with the trivial class bound
$O(N/\varphi(Wd))$ and the polylogarithmic sum of
$C_K^{2\omega(d)}/\varphi(d)$. Fixed endpoint shifts cost $O_H(1)$
per class. The common logarithmic integral factor is
$(1+o_N(1))\rho$ after normalization.

**Constants.** Without the upper prime cutoff, summing $h_d$ to $x$
gives $(c+o(1))\log x$, where
$$c=\frac{\varphi(W)}{W}\prod_{p>w}(1-1/p)(1+h_p).$$
This follows by factoring out $\zeta(1+s)$, leaving an absolutely
summable convolution at $s=0$. Thus $J_r\sim cL\int_0^m f^r$,
$\rho c L\to1$ as $w\to\infty$ for fixed $K$, and
$K b_0\sim K\alpha\log^2(m/\alpha)\to\infty$ in the stated limits.
For $G$ one prime above $N^\delta$ at most can occur before
restriction. Subtracting its contribution as in 030 gives
$$
G\sim cL\left(a-\int_\delta^a(a-t)\,dt/t\right)
=cL\,a(3/2-\log 2).
$$
Hence $1/(\rho G)<32$ for sufficiently large parameters.

**Contradiction.** If all recurring differences are multiples of
210, at most $K^2/48$ ordered distinct pairs can contribute for
large $N$. Write $S=\sum_j S_j$. Cauchy gives
$$
1\le S_0/S+S_0\sum_{j\ne l}S_{jl}/S^2
\le o(1)+(1+o(1))32/48.
$$
This rules out the proposed global test case. A decoy forbidding
only gap two is a separate question.
