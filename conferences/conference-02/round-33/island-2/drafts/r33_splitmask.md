# When does a disconnected insertion mask help?

[Elementary covering and integration | Continuous share costs. The stated finite mask covers actual rough composites. No dispersion estimate.]

Let 0<a<1/4. Select a measurable mask S in (a,1/2] hitting every three-share list of sum one with shares above a, allowing repeats. Let C be its complement in that interval. Every share in (a,1/4) is compulsory by (x,x,1-2x). Thus length four and higher are covered as well, after adding the endpoint 1/4. Endpoints can always be put in S for free.

For comparison give a marked prime the reciprocal price and charge switching on the unmarked semiprime region at rate lambda per unit of semiprime reference mass:
\[
 J_\lambda(S)=\int_S\frac{dx}{x}+\lambda\int_C\frac{dx}{x(1-x)},\quad \lambda\ge0.
\]
The first cost is a proxy for available insertion ranges. The second counts each unordered semiprime once by its smaller share. Neither cost is a proved error for shifted primes.

**Conclusion.** Up to endpoints the following masks are optimal among all measurable masks in the indicated ranges.

| lambda | optimal C (the region left to switching) |
|---|---|
| 0 to 11/75 | (1/3,1/2) |
| 259/440 to 2/3 | (1/4,1/3) |
| 2/3 to 3/4 | (1/4,1-lambda) |
| at least 3/4 | empty |

For the middle gap I have a comparison. At lambda=1/2 the disconnected mask beats **every connected** mask. A connected mask must cover from a through 1/3 by the compulsory interval and the equal triple. For lambda at most 1/2 the best connected one stops at 1/3. Changing C from (1/3,1/2) to (1/4,1/3) costs an extra log(9/8) in reciprocal mass and saves log(4/3) of semiprime mass. The switch wins as soon as
\[
 \lambda>\log(9/8)/\log(4/3)=0.4094208\ldots
\]
in this range. Both C choices are feasible. In the lower C, any three shares below 1/3 sum to less than one, and any two exceeding 1/4 plus a share above half sum to more than one.

## Proof by charging the two repeated-share obstructions

Minimizing J amounts to maximizing \(\int_C w(x)\,dx\) for
\[
 w(x)=\left(\frac{1-x-\lambda}{x(1-x)}\right)_+ .
\]
We may remove negative-benefit shares freely. This weight is nonincreasing on [1/4,1/2]. For \(\lambda\ge2/3\) all positive benefit lies below 1/3 and we can keep it all.

Put \(u(t)=w((4-t)/12)\) on [0,1], \(v(t)=w((4+t)/12)\) on [0,2]. Thus u increases weakly and v decreases weakly. Let A and B be the lower and upper parts of C in these distance coordinates. Ignore the common 1/12 in the objective. Triples with two equal parts give both exclusions
\[
 t\in A\Rightarrow 2t\notin B,\qquad
 t\in B,\ t\le1/2\Rightarrow 2t\notin A.
\]

**Low switching cost.** Start with all B. To include lower t one must lose upper 2t, worth \(2v(2t)\,dt\). For each \(t\in A\cap[0,1/4]\), reserve \(u(t)\,dt\) from that loss. This is affordable since \(2v(1/2)\ge u(1/4)\). Every missing upper y in [0,1/2] now has at least \(v(y)-u(y/2)/2\) left per unit y.

For \(t\in A\cap(1/4,1]\) use the full loss at 2t, and also the remainder at t/2, which is missing by the second exclusion. These two images lie on opposite sides of 1/2 and are separately injective. This pays for \(u(t)\) if
\[
 2v(2t)+v(t/2)/2-u(t/4)/4-u(t)\ge0.
\]
The worst t is 1. There the left side is \(8/15-40\lambda/11\), nonnegative through 11/75. This also ensures the first reservation is affordable since \(u(1)\ge2v(2)\) for these lambda. Hence no lower gain beats its upper losses.

**High switching cost.** Start with all A. An upper \(t\le1/2\) costs lower 2t. An upper \(t>1/2\) costs lower t/2. At a lower position x the two simultaneous demands per unit x total at most
\[
 v(x/2)/2 + \mathbf1_{x>1/4}\,2v(2x).
\]
The first alone fits under u(x). For the sum the worst point is just above 1/4. There the spare budget is
\[
 u(1/4)-2v(1/2)-v(1/8)/2 .
\]
This equals \((7040\lambda-4144)/1155\) before clipping. It vanishes at 259/440. After clipping it is concave in lambda on [259/440,2/3], since u(1/4) remains positive and the two subtracted terms are positive parts of affine functions. At 2/3 both subtracted terms vanish. This proves the required inequality.

## Integer window

For Ink's \(Y=2X+2,\ z=X^{2/9}\), use the actual primes
\[
 S=(z,Y^{1/4}]\ \cup\ [X^{1/3},Y^{1/2}].
\]
On z-rough m=p+2 in (X,Y] each missed factor lies in \((Y^{1/4},X^{1/3})\) or above \(\sqrt Y\). Four missed factors are impossible. Three first-kind factors have product below X. A second-kind factor with two first-kind factors already exceeds Y. Thus the only unbilled composites are semiprimes with smaller prime in the hole and larger prime above \(\sqrt Y\). Reserving \(X^{1/3}\) instead of \(Y^{1/3}\) in the upper interval avoids a real endpoint error. The mask is fixed before factoring m, so Ink's cofactor-only rule applies with multiplicity correction unchanged.
