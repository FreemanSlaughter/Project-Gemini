# Empty blocks: an upper-bound observable that excludes rigid rows

[Elementary integer inequality plus float quadrature of one reference integral | Rows and prices of r33_halfgap.md. Two open hypotheses. No estimate at shift two.]

## The inequality

For integers \(d\ge0\) and \(r\ge1\),
\[
 d\le\frac{d(d-1)}{2r}+\frac{r+1}{2}\,[d\ge1].
\]
At d=0 both sides vanish. For \(d\ge1\) it is \((d-r)(d-r-1)\ge0\).
Round 33 used the same tangent with the constant \((r+1)/2\) charged to
every block, occupied or not.

## The floor

Keep the blocks, prices r and pair target of r33_halfgap.md. Add one
hypothesis, an upper bound on occupied blocks with the same weights:
\[
 \sum_{\rm blocks}\frac{r+1}{2}[d\ge1]\le(1+\eta+o(1))
 \sum_{\rm blocks}\frac{r+1}{2}\left(1-e^{-\mu_m}\right).
\]
The right side is what independent hits at the design mean would give.
In units of H it tends to \((1+\eta)G'\) with
\[
 G'=\int_2^8\frac{r+1}{u}\left(1-e^{-u/2}\right)dW(u)=2.26614,
\]
against G=2.62495 without the exponential. Summing the inequality,
\[
 T/H\ge4\log3-1.01\,E-(1+\eta)G'-o(1).
\]
With E=1.73689 this is .374 at \(\eta=0\), .329 at .02, .261 at .05,
.147 at .10 and zero at \(\eta=.165\). Without the occupancy
hypothesis the same line gives .015.

## Linear program check

r34_occupancy.py lets every row cell choose any law on hit counts and
minimises the prime mass. With unweighted occupancy and the 1% pair
target it returns .296, .227, .157 at \(\eta=0,.05,.10\) and .018 at
.20, at the sieve-lower mass. With pair slack 25% it returns zero at
every \(\eta\), and occupancy alone returns zero. So the occupancy
bound sharpens a tight pair target and does not replace it.

## What kind of hypothesis this is

It is an upper bound on a count of blocks, each block being a stretch
of \(\lceil\log^2X/(2\mathfrak S_2)\rceil\) consecutive integers q in a
least-factor row that contains at least one q with q and mq-2 prime.
The reference value \(1-e^{-\mu}\) is the Poisson prediction and is not
proved for the primes. A rigid row has no empty blocks, while the
reference leaves 16.8% of all blocks empty, most of them at small u.
The integral G' is a float quadrature without an interval bound.
