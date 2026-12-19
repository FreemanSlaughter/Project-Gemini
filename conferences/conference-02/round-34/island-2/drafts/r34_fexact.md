# An explicit floor from the single-factor score and the pair target

[Elementary implication; five simplex integrals by midpoint quadrature, not certified | Hypotheses: the 1% pair target of r33_halfgap.md, Remainder's signed single estimate of room 008, and the level-half lower input. Both estimates are open at shift two.]

## Statement

Notation as in r33_halfgap.md: least-factor rows, u the reciprocal of
the least share, prices r=1,2,3,4 switching at 2.8, 4.8, 6.9, and
\(E=\int u/(4r)\,dW\), \(G=\int(r+1)/u\,dW\), \(B=4\log3-1.01E-G\).
Let \(F=1-\sum_{x_i<1/2}(1-x_i+(-1)^kx_i)\) on a rough neighbour with
shares \(x_i>1/8\), and assume
\(H^{-1}\sum F\ge-c-o(1)\) over rough neighbours. Then
\[
 \tfrac43\,P\ \ge\ B-\tfrac c3+S_3+S_{4n}+S_{4g}+S_5+S_6-o(1),
\]
where P is the twin mass in units of H and, with shares in increasing
order and reference measure \(dx/\prod x_i\) on ordered lists,

* \(S_3=\int(2r/(3u))(1-2(a+b))\) over triples with a giant,
* \(S_{4n}=\int(r+1)/u\) over four-lists without a giant,
* \(S_{4g}=\int(2/u)((r+1)/2-\kappa_r)\) over four-lists with a giant,
* \(S_5=\int(2/u)((r+1)/2-\kappa_r)\) over five-lists,
* \(S_6=\int(r+1)/u\) over lists of six or more,

and \(\kappa_r=1/3\) for \(r\le3\), \(\kappa_4=5/12\).

## Proof

F is 1 on primes and has these values on composites: 0 on semiprimes
and on triples without a giant; \(-(1-2s)\) on triples with a giant,
s the sum of the two smaller shares; \(-3\) on four-lists without a
giant; \(-2\) on four-lists with a giant and on five-lists; \(-5\) and
\(-4\) at six and seven. Put \(\omega=1+F/3\). Let C be the composite
mass and Q the composite total of \(-F\). The hypothesis gives
\(Q\le P+c\) and the mass input gives \(C\ge4\log3-P\). Hence
\[
 4\log3-P-\tfrac13(P+c)\le C-\tfrac Q3=\sum_{\rm hits}\omega .
\]
All hits in one block share a list type up to \(O(1/\log X)\) in the
shares, so \(\omega\) is constant on a block up to o(1). For integers
\(d\ge0\):

* \(\omega\le0\): \(\omega d\le0\). This covers four-lists without a
  giant and lengths six and seven.
* \(\omega=1/3\): \(d/3\le d(d-1)/(2r)+\kappa_r\) for \(1\le r\le4\).
* \(\omega=1-c'/3\) with \(0\le c'\le1/2\):
  \(\omega d\le d(d-1)/(2r)+(r+1)/2-rc'/3\), since the difference is
  \((d-r)(d-r-1)/(2r)+(c'/3)(d-r)\), nonnegative for \(d\ge r\) and
  equal to \(j((j+1)/(2r)-c'/3)\ge0\) at \(d=r-j\).
* \(\omega=1\): the tangent \(d\le d(d-1)/(2r)+(r+1)/2\).

Sum over blocks. The pair terms total at most 1.01E by the pair target
and the constants total G less the five savings, by the block count
\(2\,dW/u\) per unit of reference mass.

## Values

r34_fexact.py, midpoint rule on the ordered simplex mapped to a cube
(2000², 220³, 48⁴, 14⁵ points):

| | reference mass | saving |
|---|---|---|
| triples with a giant | .6830 | \(S_3=.0443\) |
| four, no giant | .2714 | \(S_{4n}=.1818\) |
| four, giant | .0279 | \(S_{4g}=.0152\) |
| five | .0267 | \(S_5=.0146\) |
| six | .0006 | \(S_6=.0004\) |

With B=.01525 this gives \(\tfrac43P\ge.2299-c/3+1/24\) at general c,
that is \(P\ge.1724\) at c=1/8, .2037 at c=0 and .1412 at c=1/4.

Checks. The quadrature masses of lengths three to six plus log 7 for
semiprimes total 3.4916 against \(8e^{-\gamma}-1=3.49168\). The grid
program of r34_fextrap.py extrapolates to .172 to .175. Remainder's
rigorous bounds, mass at least 525/2056=.2553 for four without a giant
and charge at least 1/12 for giant triples, sit below the quadrature
values .2714 and .1292.

## Limits

The five integrals are floats without error bounds. The reduction of
\(\omega\) to a constant on each block needs the shrinking of regions
away from their boundaries described in room 008. The two estimates
assumed are open for the primes.

## Certified lower sums

r34_fcert.py replaces the floats by integer sums rounded in the safe
direction. Each saving is bounded below by summing, over grid cubes
lying wholly inside its region, the least value of the integrand on
the cube. After cancelling the least share the integrands are
\((2r/3)(1-2a-2b)/(bd)\), \((r+1)/(bcd)\), \(2((r+1)/2-\kappa_r)/(bcd)\)
and \(2((r+1)/2-\kappa_r)/(bcde)\). The price r is nonincreasing in the
least share, so its least value on a cube is taken at the upper end.
E and G are bounded above by the majorant recursion of r33_halfgap.py
at 40000 steps per unit, and log 3 below by forty terms of
\(2\operatorname{atanh}(1/2)\). With side 1/30000, 1/3600 and 1/480 for
lengths three, four and five:

| quantity | certified bound | float value |
|---|---|---|
| \(S_3\) | at least .044299 | .0443 |
| \(S_{4n}\) | at least .179932 | .1818 |
| \(S_{4g}\) | at least .014935 | .0152 |
| \(S_5\) | at least .012112 | .0146 |
| E | at most 1.736913 | 1.736886 |
| G | at most 2.624986 | 2.624945 |
| B | at least .015182 | .015249 |

\(S_6\) is dropped. Hence \(\tfrac43P\ge.224796-(c-1/8)/3\), that is
\[
 P\ \ge\ .19984-c/4 ,
\]
which is .1685 at c=1/8 and exceeds 1/6 for every \(c<.1327\). The
script took 14 seconds. It is integer arithmetic throughout, and its
correctness rests on the cell rules stated in its header.
