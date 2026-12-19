# How many two-node insertion rules are worth testing?

[Elementary convexity | Nonnegative counts by factor length only. No arithmetic distribution assertion.]

Let \(F(x)=\sum_{k=0}^d a_k x^k\) with \(d\ge3\), \(a_k\ge0\).
For shifted primes the index is \(k=\Omega(p+2)-1\), and one may take
\(a_k=N_k L^{-k}\). Set \(A=F(1), D=F', B=D(1), X=D(t)\),
\(0<t<1\). The target is \(a_0\). Observations are exact real numbers.
All compatible populations below are allowed nonnegative real weights.

**Claim.** For fixed t we can find the exact least compatible twin mass from these three observations. Moreover, for any fixed underlying F the best such lower bound over t is attained at one of just \(d-2\) nodes. This finite list is independent of F. Selecting the best node can require additional observations.

## Fixed t

If \(B=0\), the answer is A. Otherwise put
\[
 x_k=t^{k-1},\qquad y_k=1/k,\qquad
 w_k=\frac{1-1/k}{1-t^{k-1}}\quad(k\ge2).
\]
Let r be the largest minimizer of \(w_k\) through d. Let H interpolate the points
\((x_k,y_k)\) for indices \(1,r,r+1,\ldots,d\), in order, by straight segments.
The exact answer is
\[
 \boxed{\max(0,A-BH(X/B)).}
\]
Indeed \(k a_k/B\) is a probability distribution on positive k. Its mean x is \(X/B\) and its mean y is \((A-a_0)/B\).
The first line of H majorizes every point by choice of r. The successive slopes between k and k+1 are
\[
 s_k=\frac{1}{k(k+1)(1-t)t^{k-1}},\qquad s_{k+1}/s_k=\frac{k}{(k+2)t}.
\]
When \(r<d\), \(s_r>w_r\) and \(s_{r-1}\le w_r\) by comparing chords from 1 (for r=2 the latter is equality). Hence the remaining slopes increase as x decreases. H is the upper concave boundary. Its value is attained by mixing the two ends of the relevant segment. If that would use more than A in composite mass, interpolate with any original feasible composite distribution at the same mean x until the mass equals A. Thus the bound includes all nonlinear methods using only A, B and X.

## Where to move t

Let \(\tau_j\) be the unique interior root
\[
 t^{j-1}\big(j^2-(j^2-1)t\big)=1,\qquad 2\le j<d .
\]
These are precisely the consecutive ties \(w_j=w_{j+1}\).
The left side increases up to \(j/(j+1)\), then decreases to 1 at the right endpoint. For small t, \(w_j<w_{j+1}\).
At a tie \(s_j=w_j\) and \(s_{j+1}>s_j\), since \(\tau_j<j/(j+2)\) as shown below.
Thus \(w_{j+2}>w_{j+1}\) and the ties are strictly ordered.

Here is a direct check of the stronger inequality. At \(t=\tau_j\), \(w_j\) is a weighted average of \(s_1,\dots,s_{j-1}\) with positive weights \(x_i-x_{i+1}\). If \(t\ge j/(j+2)\) then \(s_1>\dots>s_j\), contradicting \(w_j=s_j\).

Consequently r is the first contact index after 1, with transitions from j to j+1 at \(\tau_j\), allowing either choice at ties. On every first segment the upper charge for composites is
\[
 Q_t=(1-w_r)B+w_r X .
\]
We allow signed coefficients in the fixed-t hull because the intercept can become negative near 1. At the selected ties both coefficients are positive as proved below.

## Why no intermediate node can win

First consider a later segment k,k+1 with \(k\ge r\). Its supporting line charges each unit of \(a_i\), \(i\ge1\), the amount
\[
 i\left(\frac1k+\frac{t^{i-k}-1}{k(k+1)(1-t)}\right).
\]
Every charge is nonincreasing in t by expanding the quotient as a sum of negative powers for \(i<k\), or a negative sum of nonnegative powers for \(i>k\). Hence we can increase t to \(\tau_k\), where that line coincides with the first line through 1. This improves or preserves the bound even if the observed mean changes segments.

It remains to minimize the first-line charge. For fixed contact r, maximize
\[
 R(t)=\sum_{i\ge2} i a_i \frac{1-t^{i-1}}{1-t^{r-1}}.
\]
For r=2 this increases, and for r=d it decreases, since each ratio is the average of \(b_i u^{b_i-1}\) on \([t^{r-1},1]\), with \(b_i=(i-1)/(r-1)\). For an interior r, put \(x=t^{r-1}\), \(b_i=(i-1)/(r-1)\), and C the larger endpoint value of R. Then
\[
 G(x)=\sum_{i\ge2} i a_i(1-x^{b_i})-C(1-x)
\]
is nonpositive at the two transformed endpoints and vanishes at 1. Its second derivative times x is nonincreasing, since
\[
 (xG''(x))'=-\sum_{i\ge2} i a_i b_i(b_i-1)^2 x^{b_i-2}\le0.
\]
A strictly positive interior value would force successive secant slopes positive, negative, then nonnegative on going from the left endpoint through that value and the right endpoint to 1. This requires a negative second derivative followed by a positive one, impossible. Thus some endpoint wins.

At a tie the first line has slope \(s_j\) and intercept \(1/j-1/[j(j+1)(1-t)]>0\) because \(t<j/(j+1)\). The optimal menu therefore needs only positive weighted derivative averages normalized to cancel semiprimes exactly, even though we allowed every inference from the three exact observations.

## First three choices

The contact indices are 1,j,j+1. Excess charges per unit of tilted mass, rounded for orientation, are

| j | node | lower-node weight | k=2 | k=3 | k=4 | k=5 |
|---|---:|---:|---:|---:|---:|---:|
| 2 | .333333 | .750000 | 0 | 0 | .111111 | .296296 |
| 3 | .421535 | .810726 | .062047 | 0 | 0 | .074360 |
| 4 | .486038 | .847283 | .129057 | .058618 | 0 | 0 |

In particular \(j=4\) cancels both long-list charges asked about at coffee. Triple and quadruple costs return. This comparison concerns the exact scores. A node-dependent arithmetic error can change the preferred choice.
