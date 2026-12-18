# A finite set of Laplace rates versus the whole family

[Elementary analysis and exact rational checks | Half-level sublist marks,
pinning on [1/4,1/3], cap four, the rectangle directions of r32_cross]

Write R for the **signed rectangle**, the two diagonal units minus the
other two in [001](r32_cross.md), with b,x stepping by u,h respectively
at fixed s. Write
\[
 d=1-s-2b-u,\qquad e=s-2x-h.
\]
All four corners must lie in the open region of 001. Thus u,h,e are
positive and \(d>e+u+h\), by applying the lower bound on x at b+u.
Use [the even rate](cb31_echo_rates.md)
\(E_t=1_{2\mid k}2^{k-1}\prod_i\sinh(tx_i)/(\cosh t-1)\).
The pair measures cancel and the triples are odd. Hence
\[
 R[T]=-24uhe,\qquad
 \frac{\cosh t-1}{8}R[E_t]
 =\sinh(td)\sinh(te)\sinh(tu)\sinh(th).
\]
Indeed each two-share product is half the difference of cosh at
the sum and the gap. Taking a forward difference gives the product
of sinh at the midpoint gap and at the step. The T identity is 001.

## Simultaneous strict decrease

Integrate \(R(b+v,s,x)-\tfrac34R(b,s,x)\) against db ds dx on
\((.341,.342)\times(.161,.162)\times(.050,.051)\), with
\(u=h=.01, v=.02\). The shifted gap satisfies
\(0<d-2v<3d/4\). Strict convexity of sinh on the positive axis
makes **every** even response decrease. T decreases by at least
\(147/5000000000000000\), using \(e\ge.049\).

Start with [the prime-free law](cb31_four.md). The entire pair density,
balanced triples, all marks and pinning are unchanged. The eight
quadruple maps have unit absolute Jacobian in ordered coordinates,
so the density change is at most 8/256 by AM-GM. The sixteen uncanceled
giant triple maps use (b,x) or (b,s-x) up to translation, with remaining
fiber length at most .001. The total density change there is at most
16(.001)/27, less than the available lower slack 1/45 on those triples.
The old quadruples here are at least one and the old upper cap is 72/25.
These estimates also cover a single rectangle with any measurable
weight of magnitude at most one. No specific value of U is prescribed.

## Exact matching of finitely many rates

For prescribed distinct positive rates t_j, use only the unshifted box.
At fixed s, in L² of the b interval subtract from 1 its orthogonal
projection on the span of \(\sinh(t_j d)\). The residual r is nonzero:
an identity on an interval would extend analytically to d=0 where all
these odd functions vanish. The basis is independent by the odd Taylor
coefficients and the Vandermonde determinant in the squared rates.
The Gram inverse therefore varies continuously with s on the closed
interval. Weight the rectangle by \(r/(1+\|r\|_\infty)\) with the
norm in b. This kills every selected response exactly while strictly
lowering T since \(\int r\,db=\int r^2\,db>0\). This matches the
starting law at those rates, with no assertion of reference matching.

## Why the whole family is different

For each rectangle form the signed measure
\[
 \sigma=2^{-4}\sum_{\epsilon\in\{-1,1\}^4}
 (\prod_i\epsilon_i)\delta_{\epsilon\cdot(d,e,u,h)} .
\]
Its bilateral Laplace transform is precisely the four-sinh product.
Moreover \(\int |z|^3 d\sigma=6euh\). Indeed the sign of z is
the first sign by gap dominance, so only the term containing e,u,h
once each survives the signed average. Consequently R[T] is minus
four times this absolute cubic moment. Any finite signed mixture of
legal rectangles fixing all rates (even a set with a finite accumulation
point) gives a compactly supported mixture measure with identically
zero transform, hence all polynomial moments zero. Uniform polynomial
approximation of the absolute cube forces zero T change. This rigidity
is restricted to these moves, with no arithmetic transfer.

Run python3 -I r32_inkcross.py beside the JSON. It checks the affine
box inequalities at the corners, the budgets, and sixteen instances of
the algebraic identities. The --red weight 7/10 fails the rate comparison.
The continuous identities and the projection argument are on paper.
