# The random crystal and the half-a-hit law

[Elementary, with one simulation as a check | A model of hits inside one least-factor row. No estimate at shift two.]

## The half-a-hit law

Let \(g(v)=n(2v-n-1)\), \(n=\lfloor v\rfloor\), the least factorial
second moment of an integer count of mean v. With \(\theta=v-n\),
\[
 g(v)=v^2-v+\theta(1-\theta)\le v^2-v+\tfrac14=(v-\tfrac12)^2 .
\]
So for every \(\mu>0\) the law on two adjacent integers with
\(g(v)=\mu^2\) has mean \(v\ge\mu+\tfrac12\). Since
\(g(\mu+1)\ge\mu^2+\mu\) we also have \(v<\mu+1\), hence
\(n-1\le\mu\), and for \(j\ge3\) the j-th factorial moment is at most
\((n-1)^{j-2}\) times the second, so at most \(\mu^j\). Every
coincidence count of every order is at or below its Poisson value at
mean \(\mu\), and the mean is half a hit too large.

## The random crystal

Fix a period B and an integer \(n\ge2\). Choose n independent uniform
points in [0,B) and repeat the same motif in every period, with a
uniform shift. Then

* every window of length B contains exactly n points, wherever it starts;
* the density of ordered pairs at separation a is exactly \(n(n-1)/B^2\)
  for every 0<a<B, because the difference of two motif points is uniform
  modulo B;
* at separation exactly B every point has a partner.

So below the cutoff B the pair density is flat and equals that of
independent hits of mean \(\mu=\sqrt{n(n-1)}\), while the true mean is
\(n\ge\mu+\tfrac12\). A pair bound at each separate gap below B, at
Poisson strength with no slack, does not see it. A non-integer mean is
reached by alternating stretches with n and n+1. Different rows may use
independent motifs, so aggregate counts in residue classes are not
affected. r34_crystal.py checks the first two items for B=1000, n=3 over
400 motifs: 8000 sampled windows all held three points, and the pair
density in nine gap bins was between 5.6 and 6.3 against 6.

## Why reweighting the gaps cannot help

A test of pair density by a kernel f is a valid constraint on every
stationary row when the Fourier transform of f is nonnegative. If f is
supported on [-B,B] then \(f=h*\tilde h\) with h supported on an
interval of length B, so \(\int f=(\int h)^2\le B\int h^2=Bf(0)\), with
equality for the triangle. The ratio \(Bf(0)/\int f\) is the constant
in front of the mean in the resulting bound, so the triangle, which is
block totals averaged over origins, is already the best kernel. This is
the one-dimensional case of the linear programming bound for packings.

## The trade between gap length and floor

With blocks of \(bL^2/\mathfrak S_2\) integers the number of blocks in
units of H is \(b^{-1}\int_2^8dW/u=.83547/b\). Half a hit in each is
.41773/b. Hence hypotheses consisting only of upper bounds on
coincidences at gaps below \(bL^2/\mathfrak S_2\), together with the
\(4\log3\) mass input, are consistent with twin mass
\[
 4\log3-3.49168-.41773/b
\]
or less. That is .067 at b=1/2, .485 at b=1, .694 at b=2 and it is zero
at b=.4627. The 1% target of r33_halfgap.md with its four prices proves
.015 at b=1/2, so little is left to gain there.

## Limits

The crystal is a model of one row. Its compatibility with the marks
below half level is not examined, so "consistent" above means consistent
with the hypotheses named and no more. The simulation is a check on the
two identities and proves nothing by itself.
