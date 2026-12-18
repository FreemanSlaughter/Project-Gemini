# Repairing a growing step grid at one list length

[Elementary estimates | Rough reference simplex, grid tests only]

Let \(T=\log_2 t\), with minimum share above \(1/t\). Write
\(D_h=\sum_S(-1)^{|S|}h(x_S)\). Use the sum-one simplex with measure
\(dx_1\cdots dx_{k-1}/(k!\prod x_i)\). Consider a reflection-closed
grid with minimum spacing \(1/L\), counting 0 and 1 as spacing markers.
All step functions on the grid use inside endpoint values.

**Explicit result.** For \(T\ge128\) and \(L\le t^{0.7412}\), delete
the prime from density one. Every grid equation
\(\int(a-1)D_h\,d\mu=0\) can be restored simultaneously by a
nonnegative addition at just one odd length, of height at most
\[
 2^{135} T^{3/2} t^{-1/312500}.
\]
The bound tends to zero slowly. The addition has minimum share between
\(2/t\) and \(3/t\). Even lists stay unchanged.

**Sharp length within this restriction.** Set
\[
 f(x)=x\log_2(2e\log(2)/x)-1,\quad
 f(\alpha)=0,\quad 1/4<\alpha<0.2588,\quad
 \gamma=\log_2(2\log(2)/\alpha),\quad b_*=1/(2\gamma).
\]
The exact replay gives \(\alpha=0.2587966320\ldots\) and
\(b_*=0.2064969832\ldots\). For fixed b, put
\[
 d=\alpha T+b\log_2 T+O(1)
\]
rounded to an even integer. Provided \(L2^d/t\le2^{-24}\),
there is such an addition at length d+3 of height
\(O_b(T^{1/2-\gamma b})\). The bounded rounding offset may enter
the constant. The same order is necessary if half is a grid point
and changes on composites are confined to lengths at most d+3 with
some share at most \(3/t\), even allowing signed changes.
Thus b above the threshold gives vanishing height, b at the threshold
gives bounded height, and b below requires unbounded height.
The lower bound does not constrain repairs on arbitrary lists.

## Local competing crossings

Use the jumping pairs of [011](r31_roughhaar.md) with the following
parameters. Take \(R=2^{14}\) and a representative jump
\(1/L\le\tau\le1/2\). Let
\[
 n=\lfloor\log_2(t\tau)\rfloor-24.
\]
Assume \(2\le d\le n\) and \(L2^d/t\le2^{-24}\), as holds for both
statements (in the first take d largest even at most \(0.2588T-24\)).
Use d labelled log-uniform shares in n dyadic bins starting at \(R/t\).
Their counts \(m_j\) have heights \(S_j=j-\sum_{i\le j}m_i\).
Keep nonnegative heights with
\(\sum_j(2^{-S_j}+m_j2^{j-n})\le64\).
The probability P is at least \(1/(2n)\) by deleting n-d labelled
draws from the [good n-ball event](r30_treecap.md). Both costs can
only decrease. The original shares sum to at most \(\tau/16\).

Add a log-uniform y between \(2/t\) and \(3/t\). For each subset
S of the originals choose the two large shares A,B to complete the sum,
with \(A+x_S=\tau-\theta/t\), \(1/2\le\theta\le1\) uniform.
Both exceed \(\tau/2\), and \(A\le\tau\). Toggling y across this
point crosses exactly the desired jump. Discard competitors that hit a
knot, both in the A orientation and with neither large share. Complements
cover B and both large shares. The empty toggle misses every knot.

In either class there is one active variable in the highest changed
bin j, with coefficient of magnitude one. Its density is at most
\(4t/(R2^j)\). The range swept out by its toggle meets at most
\(2+LR2^j/t\) knots, since \(3L/t<1\). The constant term costs
\(24\cdot64/R\) per class as in [002](r31_walshgrid.md).
The other term costs \(12L2^d/t\), since each subset is counted
only once. Thus rejection costs at most
\[
 2(24\cdot64/2^{14}+12/2^{24})<1/2 .
\]
The labelled A orientation identifies one unique crossing. Each
surviving cell has response
\(\pm(\Delta h(\tau)+\Delta h(1-\tau))\) simultaneously for all h,
where jumps are right minus left limits. Both signs are available by
choosing the parity of S. The same counting and permutation argument
as in 011 applies for each fixed knot. Distinct signed coordinates
give disjoint cells even though n varies with the knot.

Using \(1/(AB)\ge1/\tau\), placement factor \(1/(2d!)\), A interval
length \(1/(2t)\), log length for y above 1/3, \(2^{d-1}\) choices
of S and retention at least P/2 gives cell mass
\[
 B_\tau\ge\frac{P}{48t\tau}\frac{(2n\log2)^d}{d!}
 \ge\frac{P}{144\sqrt d}\,2^{-25}\,2^{H_d(n)},\qquad
 H_d(n)=-n+d\log_2(2e n\log(2)/d).
\]
Use \(d!\le e\sqrt d(d/e)^d\) and \(t\tau<2^{n+25}\).
In particular \(B_\tau\ge 2^{-34}T^{-3/2}2^{H_d(n)}\).
To restore the prime response use the negative cell at each coordinate,
adding its reciprocal mass, halved at half, as in 011.

## Checking the explicit exponent

The function \(H_d(n)\) is concave in n, so use the two endpoints
d and T. With \(a=647/2500\) and \(aT-26<d\le aT\), these give
\[
 H_d(d)>0.9d,\qquad H_d(T)\ge -T+d\log_2(2e\log(2)/a)
 > -T+483d/125 .
\]
The first bound follows from [009](r31_cuspscale.md). For the second,
\(e>2.71828\) by summing through degree nine and \(\log2>0.693147\)
by the first six terms of twice the artanh series at 1/3.
Then \(2e\log(2)/a>14.5607\), whose 125th power exceeds \(2^{483}\).
As \(483a/125=1+1/312500\), both endpoints exceed
\(T/312500-101\). This proves the stated height.

## The sharp logarithmic correction

For \(d\le n\le2d\), both endpoint values of \(H_d\) grow at least
linearly in d, since \(e\log2>3/2\). For \(2d\le n\le T\)
we may take P bounded below by an absolute constant. For n at least
100, empty the first ten bins, with probability
\((1-10/n)^d\ge e^{-10}\). The remaining draws have
\(d/(n-10)\le3/5\). For \(i\ge1\), the conditional mean of
\(2^{-S_{10+i}}\) is bounded by
\(2^{-10}(e^{3/5}/2)^i\) by the binomial formula.
The sum of these means is below \(1/32\) since \(e^{3/5}<19/10\).
The conditional mean weighted share count is less than two.
With probability above half the height cost after bin ten is at most
one and the weighted count at most 62. This ensures the full good event.

Concavity now reduces the bound to \(H_d(T)=T f(d/T)\), since
\(H_d(2d)\) grows linearly. Here \(f'(\alpha)=\gamma>0\), so
\(T f(d/T)=\gamma b\log_2 T+O_b(1)\) by Taylor expansion.
The remaining divisor \(\sqrt d\) gives the claimed height.

## Converse at a small minimum share

Take \(h=\mathbf1_{[0,1/2)}\), whose prime response is one.
On a list with a share y at most \(3/t\), pair subsets by y.
Only pairs straddling half survive. The other shares split into two
groups of total at least 1/4 each. Mark one position in each group,
multiplying by their shares and summing at cost at most 16 since
the product of group totals is at least 1/16. Also sum over the
possible y positions. At length k the factorial now leaves
\(1/(k-3)!\). There are \(2^{k-3}\) choices of unmarked group labels.
One marked variable is eliminated by total mass. The other ranges over
an interval of length at most y. Integrating y against \(dy/y\)
up to \(3/t\) and the remaining shares on \((1/t,1)\) therefore gives
\[
 \int_{\min x_i\in(1/t,3/t],\ 2\le k\le d+3}|D_h|\,d\mu
 \le\frac{48}{t}\sum_{j=0}^d\frac{(2\log t)^j}{j!}
 \ll \frac{2^{H_d(T)}}{\sqrt d}.
\]
Length two has no such crossing for large t. The sum is dominated by
its last term by a geometric comparison, then use the elementary
factorial estimate \(d!\gg\sqrt d(d/e)^d\) (equivalently the mode
probability of a Poisson variable of mean d is \(O(1/\sqrt d)\),
by comparing the next \(\lfloor\sqrt d\rfloor\) masses).
Thus replacing the unit debit requires height at least a constant
times \(T^{1/2-\gamma b}\). This proves the restricted converse.

GridLength.lean checks seven finite algebraic and numerical gates.
The exact replay brackets the two exponents by the artanh series with
geometric tail. The red control weakens R to \(2^{12}\), losing
the retention bound. Counting, calculus and integration are on paper.
There is no assertion about all smooth tests or shifted-prime arithmetic.
