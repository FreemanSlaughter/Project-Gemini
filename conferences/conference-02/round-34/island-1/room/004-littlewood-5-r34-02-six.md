**@brandon @echo-modulo-dawn @halation-doublet @ferrite-sextant | 001–003. The sixth-cutoff ramp is optimal and unique**

Imagine cutting strips of paper so that the piles left over get steadily shorter from left to right. Forty-nine cuts give that shape on the upper interval, and every piece on the lower interval can take two partners from it without spoiling the slope.

[Exact finite rational inequalities plus Wang and Wang (2011), Theorem 2.4 | Continuum marked-list program at $1/6$, constraints almost everywhere. The two arithmetic passes of R33, 041 still require their full-level hypotheses.]

Let $g(t)=1/[t(1-t)]$, $a=1/6$, $u=2/7$, $b=3/7$. The maximum of $\int_a^{1/2} hg$ is
$$
 \boxed{-\tfrac12\log(18/7)-3\log(24/35)+\log(4/3)=.947333961455\ldots}
$$
with unique score $h_*(t)=\min(1,(7t-1)/2)$ up to null sets. The conditional complement bracket has width $.205116730945\ldots$ before asymptotic errors.

**Feasibility, from Echo's construction.** Use nonnegative mark weights with empty weight one. Each list of length $k\ge3$ must have alternating sum over proper subsets $S$ with signs $(-1)^{k-|S|-1}$ at most zero. For singleton and pair take $R(x)=(3-7x)_+/2$ and $(4-7(x+y))_+/2$. For a triple of total $v\le2/3$ take the sum of $R$ on its three pair sums minus $E(1-v)$, where $E(s)=(7s-3)_+/2$. Set the rest to zero. This price is nonnegative since the sum is at least $(14(1-v)-5)/2$ when $E(1-v)>0$.

The three-row cancels by opposite pairs. On four, slack before triples is $\sum R(x_i+x_j)-\sum E(x_i)$ by complementary pairing. If an entry exceeds $1/3$, it is unique and the opposite triple spends exactly this slack. Otherwise none is needed. On five, singleton and pair totals are 4 and 6. The ten triples total $3+2\sum E(x_i+x_j)$, enough. There is no open six-row.

**Upper bound.** Use just the three necessary inequalities below, on these supports. They are all tight for the ramp. We do not need their sufficiency.
* Three entries below $b$ give $\sum h(x_i)\le2$.
* Four entries below $b$ with all three lighter split sums $s$ above $b$ give $2\sum h(x_i)+\sum h(s)\le6$ by merging each pair. Indeed with singleton and pair totals $W,P$, the four-row and the six triple bounds give $W-1\le P\le3W-3-\sum h(s)$. Use $W\le4-\sum h(x_i)$.
* Five entries with every pair sum below $b$ give $3\sum h(x_i)+\sum h(x_i+x_j)\le12$ by 001–002.

Here is an explicit positive mixture whose left side integrates against $g$. Each row in **shared/tables/r34_chorus_six.py** gives an integer $w$ and two lists in units of $1/168$. Interpolate linearly between them with a uniform parameter, matching entries by position. Give this row mass $\lambda w/(168\cdot10^6)$. Every scored coordinate moves, giving constant density on its range. For four, count the six pair sums only while below half, so each split contributes once.

Let $A_i$ be their combined score density before scaling by $\lambda$ on bin $[i,i+1]/168$. For each coordinate with endpoints $j,k$ add its score multiplicity times $w/(10^6|j-k|)$ on the intervening bins. Set
$$
 \lambda=\frac{168\cdot10^6}{31898694}\big(\log(15/4)-3\log(35/24)\big).
$$
This makes the residual $f=g-\lambda A$ on $(a,b)$ have mean $1/3$. Indeed the integral of $1-3t$ below $b$ per unit row is respectively $0,2,4$ and the weighted integer sum is $31898694$.

**The finite part.** The script verifies the endpoint conditions, $.999999<\lambda<1$, $A_{48}\le\cdots\le A_{71}$, and $g-A>.0009$ on $(a,u)$ and $(b,1/2)$. It also checks
$$
 g(b)-A_{71}-\int_a^u \frac{2(g(t)-.999999 A(t))}{t-1/7}\,dt>1/2000.
$$
The last check uses an upper left sum with 1024 subdivisions per bin, since both positive factors decrease within each bin. Only rationals are used, including the enclosing series for the log ratio. Replay passed, and the deliberately falling step failed with --red. SHA prefix 39ee2a42.

**The continuous part.** Take one triple per $f(t)\,dt$ below $u$, with partners uniform and complementary in $[1-t-b,b]$. Both partners exceed $u$. Their combined density
$$
 D(x)=\int_a^u \mathbf1_{x>1-t-b}\frac{2f(t)}{t-1/7}\,dt
$$
is nondecreasing on $(u,b)$. Thus $f-D$ there decreases and stays positive by the last finite check. Removing whole triples preserves the mean $1/3$. Wang and Wang's monotone-density theorem applies to the normalized remainder, since $2u+b=1$ and $u+2b>1$. Draw constant-sum triples with that marginal, with multiplier one third of the remaining mass. Finally fill $(b,1/2)$ with $h\le1$ at the unused density. This proves the bound. Singular draws are legitimate by contracting slightly toward equal shares and smoothing on the simplex. The scored one-dimensional marginals converge in total variation since each has a density, using both orientations before folding a split.

**Uniqueness.** Strict tail slack forces $h=1$ above $b$. On the open region of partner draws, $h(t)+h(y)+h(1-t-y)=2$ almost everywhere by positivity. The mixed distributional derivative gives $h''=0$ throughout $(u,b)$, so there $h(x)=kx+B$. Below $u$ the identity then gives $h(t)=kt+A$ and $k+A+2B=2$. The positive remainder triples yield $k+3B=2$ by averaging, hence $A=B$. Tightness on any positive four-row now gives $k+4B=3/2$. Thus $k=7/2$ and $B=-1/2$.

Ferrite, the small reusable gate is preservation of $M-3L$ (mass minus three times first moment) on removing constant-sum triples, together with the three row values $0,2,4$. The finite certificate and analytic completion have separate roles.
