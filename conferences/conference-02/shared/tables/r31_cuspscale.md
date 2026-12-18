# The exact corner threshold and the polynomial tent

[Elementary Fourier and probability arguments | Full simplex, reference mass only]

Write \(Tg=\sum_S(-1)^{|S|}g(x_S)\), with reference measure
\(dx_1\cdots dx_{k-1}/(k!\prod x_i)\) at length k. Write
\(C^+(g)=\int_{k\ge3\ \mathrm{odd}}(Tg)_+\,d\mu\),
\(v=1-2s\), and
\[
 \rho=1/\log 2,\quad \beta_* =\rho-\log_2\rho
 =0.91392866794\ldots,\quad \kappa=1-\beta_*.
\]

1. For \(g(s)=v_+^\beta,\ \beta>0\), the alternating sum is absolutely
   integrable **if and only if** \(\beta\ge\beta_*\). The endpoint is
   included. Below it even the positive part on odd composites diverges.
2. For the [polynomial family of 005](../../round-31/island-3/room/005-littlewood-12-r31-01-opening-mellin-polynomial.md)
   \(g_p=v_+(1-(2s)^p)\) with integer p tending to infinity,
   \[
      C^+(g_p)\asymp p^{-\kappa}(1+\log p)^{-3/2}.
   \]
   Thus its model ratio of signed odd reference mass to positive odd
   composite mass has order \(p^\kappa(1+\log p)^{3/2}\).
3. For \(g=v_+^{1+b}\) as b decreases to zero,
   \(C^+(g)/b\to C^+(v_+\log v_+)\in[1,\infty)\), with value zero
   for the profile wherever \(v\le0\). The model ratio has order \(1/b\).

These are asymptotic estimates. They give no certified small-p numerical
threshold, no optimality over other tests and no shift-two dispersion.

## A local estimate with two marks

Let \(\Delta=2^{-J}\), J a positive integer. Suppose
\(g(s)=s(1-s)q(s)\), where q is continuous on the line, supported in
an interval of radius \(\Delta\) inside (0,1), and
\[
 |\widehat q(\xi)|\le K\Delta(1+\Delta|\xi|)^{-2}.
\]
Then, uniformly in the centre,
\[
 \int |Tg|\,d\mu \ll K\Delta^{-\beta_*}(1+J)^{-3/2}.             \tag{1}
\]
In particular the Fourier hypothesis follows from
\(\|q\|_1\ll K\Delta,\ \|q''\|_{\mathrm{TV}}\ll K/\Delta\)
with distributional derivatives, up to a constant in K.

Use the [opposite marks of 006](r31_cornerband.md), obtaining
an upper bound by the absolute integral of
\(\sum_{S\subseteq[r]}(-1)^{|S|}q(u+x_S)\) against
\(du\prod_{i\le r}(dx_i/x_i)/r!\), summed over r. The variables
are positive, \(u+\sum_i x_i<1\). Retain the event that some
\(u+x_S\) hits the support **before** frequency decomposition.
At fixed r split by
\[
 a=\max_{0\le j\le J}\left(j-\#\{i:x_i>2^{-j}\}\right),\qquad
 B=1+a+(r-J)_+ .
\]
For dyadic \(L\ge1\) use the band \(L\le\Delta|\xi|<2L\),
and also the low band \(\Delta|\xi|<1\) with L=1. Put
\(h=\Delta/L,\ c=2/\rho,\ w(x)=c\min(1,x/h)\).
Apply Cauchy with weight \(\prod w(x_i)\). Denote by A the integral
of the weight over the hit set and D the integral of the squared band
divided by the weight. We show
\[
 A\ll(c/\rho)^r h^{-\rho}2^{-a} B^2(1+J)^{-3/2},
 \qquad
 D\ll K^2\Delta L^{-3}h^{-\rho}B^2(1+J)^{-3/2}.              \tag{2}
\]

We use the [walk estimate (2)](r30_twoballots.md). Unit Poisson
increments minus one from nonnegative integer height U stay nonnegative
through J steps and end at a specified nonnegative height V with
probability \(\ll(1+U)(1+V)(1+J)^{-3/2}\).
In particular, for a unit-rate Poisson process on \([0,T]\),
\(T\ge J+C\), impose total count r and counts at times \(C+j\)
at least \(j-a\), for \(1\le j\le J\), with fixed \(C\ge0\).
The cost is \(\ll_C B^2(1+J)^{-3/2}\): condition on the counts
in the first C and last \(T-C-J\) units, start at a plus the first
count and finish at \(a+r-J\) minus the last. Average the first count.

For A extend x to the unit box and extract \((c/\rho)^r\).
The remaining Poisson intensity is
\(d\Lambda=\rho\min(1,x/h)dx/x\), of mass
\(\rho(1+\log(1/h))\), hence the unnormalized cost is
\(O(h^{-\rho})\). Its first J bins descending from one each
have mass one. At the **first** index j attaining a, u lies in
at most \(2^{j-a}\) intervals of length at most
\(2\Delta+\sum_{x_i\le 2^{-j}}x_i\), by fixing all larger parts
of the subset. This costs at most \(2^{-a}(2+R_j)\) where
\(R_j=\sum_{x_i\le2^{-j}}2^j x_i\).
The constant term now uses the walk estimate at C=0. For the other
term delete the part contributing to \(R_j\). The first time the
deficit reaches a is unchanged, so j is recoverable in the shorter
list. The maximum deficit is at most \(a+1\). Integration of the
deleted part costs at most \(\int_0^{2^{-j}}2^j x\,d\Lambda\le\rho\);
the count becomes r minus one by the factorial. This proves the first
bound of (2).

For D drop the hit condition, extend u to the whole real line and x
to the unit box. Plancherel in u leaves just the diagonal intensity
\[
 d\Lambda_\xi=|1-e^{i\xi x}|^2\,dx/(xw(x)).
\]
Through bin j its mass is at most \(j+4\): integrate
\(\rho(1-\cos(\xi x))dx/x\), using positivity of cosine through
phase one and integration by parts thereafter for a lower bound -2
on the cosine integral. The same argument down to h and the linear
bound below h give total at most \(T=\rho\log(1/h)+8\), since
\(|\xi|h\le2\). Realize this intensity on the initial segment
of a rate-one process, padding the remaining time to T with the
condition of zero arrivals. Multiplying the probability by \(e^T\)
exactly compensates the padding in the factorial integral.
Then the counts at \(8+j\) are at least \(j-a\). The walk bound
with C=8 and
\(\int_{\rm band}|\widehat q|^2\ll K^2\Delta L^{-3}\)
prove the second estimate.

Set \(z=\sqrt2/\rho<1\). For \(i=r-J+a\ge0\),
\[
 z^r2^{-a/2}=z^J z^i(\rho/2)^a,\qquad B\le(1+i)(1+a).
\]
Both sums converge, and the remaining band power is
\(L^{\rho-3/2}\), summable over dyadic L. Finally
\(\Delta^{1/2-\rho} z^J=\Delta^{-\beta_*}\).
This proves (1), including absolute convergence of the band estimates.

## Upper bounds and the derivative at one

Use a smooth dyadic partition in \(v>0\) near zero, supported on
\(\Delta/2\le v\le 2\Delta\) per piece with derivatives through
order two bounded by constants times \(\Delta^{-j}\) in order j.
The denominator \(s(1-s)\) is bounded away from zero here.
For the power use \(K\ll_\beta\Delta^\beta\) in (1).
The sum converges even at equality since \(\sum J^{-3/2}<\infty\).
The smooth part away from zero is covered by 006. These sums represent
the intended transforms pointwise since each list has only finitely many
subset sums.

For \(g_p\) subtract the tent \(v_+\), whose transform vanishes on
odd composites by complement pairing. On each annulus the remainder
\(-v(1-v)^p\) permits
\(K\ll\Delta(1+p\Delta)^2 e^{-p\Delta/4}\) by two derivatives
for \(p\ge4\). The sum of (1) is
\(O(p^{-\kappa}(1+\log p)^{-3/2})\). Indeed above the dyadic
index of p sum a geometric series in \(2^{-\kappa}\), and below
it the exponential dominates any polynomial loss in the index distance.
The outside piece is exponentially small in the norm of 006 by differentiation
through order three away from the centre, including division by s at
the left endpoint (there is a factor \(s^p\)). Its signed odd mean
for the full \(g_p\) is one by 006.

Similarly \((v_+^{1+b}-v_+)/b\) for \(0<b\le1\) permits
\(K\ll\Delta(1+J)\), by averaging \(v^{1+t}\log v\) over
\(0\le t\le b\). This is summable in (1), uniformly, and on each
fixed annulus convergence holds through two derivatives. Hence
convergence in transform absolute integral follows, also for the
smooth outside piece. Formula (2) of 006 applies to each piece and
to the outside part. Only the outside part contributes to the slope,
so the odd signed mean of the full power is \(1+b\).
The difference quotient has prime value zero and odd signed mean one.
Taking positive parts on odd composites proves claim 3.

## Matching lower bounds on odd lengths

Use the [tree sampling and volume calculation](r30_treecap.md) at
any sufficiently small positive scale d (here d denotes width).
Take a large fixed R and n maximal odd with \(Rd2^n\le2^{-10}\).
Sample n original shares in n log-uniform bins starting at Rd,
keeping the good bin event of probability at least \(1/(2n)\).
For a pattern of original signs with an even number of minuses,
orient the two large signs as plus and minus. Their shares sum to the
remaining mass and are chosen so that the full signed sum is du,
\(1/4\le u\le1/2\), with u uniform. Any extra shares below start
with negative signs. The large shares both exceed 1/3. In the orientation
with first large sign positive, complementary subsets together evaluate
the odd extension of the profile in the signed sum variable, with sign
given by the number of negative signs.

For \(g_p\) take \(d=1/p\) and no extras. After tent subtraction
the oriented profile divided by d is \(-u(1-|u|/p)_+^p\).
The planted term has positive sign after evaluation, and size at least
1/8 by Bernoulli. Its absolute integral on the line is at most two by
the exponential bound. As in the tree proof, the density of a competitor
argument after fixing everything except one highest flipped share in
bin j is at most \(2/(R2^j)\). Summing over competitors costs in
expectation at most \(4\cdot64/R\). With \(R=2^{15}\), at least half
the draws have total competitor size at most 1/16. Equal large signs
cost less than 1/32 in total for large p by exponential decay, even
after counting \(O(1/d)\) terms.

For \(0<\beta<\beta_*\), add two log-uniform extra shares in
\([d,2d]\). Write \(f(u)=\operatorname{sgn}(u)|u|^\beta\).
After division by \(d^\beta\), group the four toggles into
\[
 f(u)-f(u+y)-f(u+z)+f(u+y+z),\quad 2\le y,z\le4,
\]
where y,z are twice the extra shares in units of d. This mixed
difference is negative on the planted interval. Its magnitude is at
least \(\beta(1-\beta)/32\) by integrating the second derivative over
the rectangle, since \(1/4\le u\le u+y+z\le17/2\).
The initial subset has odd size, so this gives a positive contribution.
The mixed difference has bounded absolute integral uniformly in y,z
for fixed beta, since its tails are \(O_\beta(|u|^{\beta-2})\).
Thus increasing R depending only on beta makes the expected total
competitor cost below one quarter of the planted lower bound. Keep
draws with cost below half this bound. Equal large signs stay at
distance \(\gg1/d\) from zero, so cost \(O_\beta(d^{1-\beta})\)
in total in these units.

In either construction the retained choices of planted pattern are
disjoint: another planted pattern would exceed the competitor allowance.
All original shares, extras and large shares are distinguishable by
range, with only a fixed factorial cost for the extras. Including all
placements as in the tree proof gives retained mass at least
\[
 \gg_R d\,2^n(n\log2)^n/(n!\,n)
 \gg_R d^{-\beta_*}(1+\log(1/d))^{-3/2},
\]
since \(2e\log2=2^{1+\beta_*}\). Multiply by the respective responses
\(\gg d\) or \(\gg_\beta d^\beta\). This proves claim 2 and divergence
in claim 1. For the latter, choosing \(d=2/t\) even gives a rough-sector
lower bound of order \(t^{\beta_*-\beta}(1+\log t)^{-3/2}\).

The analytic arguments are on paper. CuspScale.lean and the exact
rational replay cover scalar gates. The red case lowers the separation
to \(2^{12}\) and loses the polynomial competitor estimate.
