# Growing cosine and sine dictionaries with zero prime mass

Use [014](r30_treecap.md) at one width, with \(N=2^m\),
\(\delta=2^{47}m/N,\ F=N^\kappa m^{3/2-\kappa}\). Take any finite
set of distinct positive odd cosine indices f and any finite set of
distinct positive companion indices j. On odd lists write
\[
 Q_f=\sum_{x_S<1/2}(-1)^{|S|}\cos(\pi f(1-2x_S)/4),\qquad
 S_{2j}=(-1)^{(k-1)/2}\prod_i 2\sin(\pi j x_i).
\]
These are the [projected](r30_converse.md) and
[companion](r30_primefree_dual_modes.md) conventions. Form the list
of integer indices \(n_i=f\) or \(4j\), of total size \(D\ge1\).
Let \(b\ge2\) be integral with \(2^b\ge\max(D,\max n_i)\).

**Claim.** If \(m\ge512b(D+1)^2\), one symmetric prime-free density
bounded by \(2^{58}F\) matches all zero-sum projected cosine equations
on this set and all its companion sine equations. It preserves every
even-sector mode and gives \(E(V_i)>1/2\) for all three tests of 014.
Thus even after these additional equalities the prime-free cap at gap
two stays between \(2^{-176}F\) and \(2^{58}F\) by [013](r30_twoballots.md).
The threshold in m is only sufficient. The law depends on the chosen
sets and width. There is no conclusion at cap four or under full Type I.

## Required changes

Start with density one, delete the prime and add \(2^{57}F\) on
the tree set of 014. Write \(L=b(D+1)\), \(B=2^b\),
\(\epsilon=2^{-16L}\). For each cosine take the required repair to
be \(\cos(\pi f/4)\) minus the tree addition integrated against
\(Q_f-Q_{f_0}\), for a common chosen cosine index \(f_0\) if present.
The common subtraction cancels in all the prescribed zero-sum equations.
For each sine take minus the tree addition integrated against \(S_{2j}\),
since this kernel vanishes on primes.

Every tree contribution here has modulus below \(\epsilon/4\).
Indeed with \(z=13/10\) the absolute integral weighted by \(z^k\)
over odd composites is at most \(2^{21}B^3\) for each difference or sine.
In [016](r30_treesplice.md) replace the second and third derivative
bounds by \(2B^2,2B^3\), so the Fourier coefficient bound becomes
\(64 B^3 j^{-3}\). A companion sine itself costs at most
\(128(\pi j)^{39/20}\) by the same distinguished-share estimate.
The tree length exceeds \(m-70-\log_2 m\ge7m/8\). Now use
\(m\ge1024L\ge4096,\ \log_2 m\le m/32,\ z^8>8\), giving
\[
 78+3b+(7/80)m+3m/64- (3/8)(7m/8)+16L<-2.
\]

## A common matrix for the two types of rows

For \(1\le r\le D+1\) take a cell with one giant share \(1-s\)
and \(2r\) small shares in \([\epsilon/r,2\epsilon/r]\) summing to s.
Include every placement. Divide each column of integrated responses by
\[
 c_r=(\pi/2)^{2r}(\epsilon/r)^{2r}/(2r)!
\]
and each row, including its target, by \(\cos(\pi f/4)\) for cosines
or \((-1)^{j+1}6\pi j\epsilon\) for sines. The target vector y now has
sup norm below two. The resulting matrix is
\[
 W_{ir}+\Delta_{ir},\quad W_{ir}=(-n_i^2)^r,\qquad
 |\Delta_{ir}|\le2^{-12L}.
\]

Indeed set \(a=\pi n_i/4\). The giant eliminates all subsets containing
it in the cosine sum. Expanding the product of differences gives
\((-1)^r\cos(a(1-s))\prod_{\rm small}2\sin(ax)\).
For sines the corresponding prefactor is
\((-1)^{r+j+1}2\sin(as)\). The placements leave the factorial
\((2r)!\) in the denominator. Extracting \(2ax\) from each small sine
cancels its reciprocal measure. After division by W the entry is the
uniform box average of
\[
 \frac{\prod_{\rm small}\mathrm{sinc}(ax)}{1-s}
 \begin{cases}
 \cos(a(1-s))/\cos a &\text{cosine},\\
 [s/(3\epsilon)]\mathrm{sinc}(as)&\text{sine}.
 \end{cases}
\]
Here \(\mathrm{sinc}(v)=\sin(v)/v\). Crucially the uniform mean of
s is \(3\epsilon\) for every r. The product differs from one by at most
\(as\le4B\epsilon\), using \(0\le1-\mathrm{sinc}(v)\le v\)
at these small nonnegative arguments. The cosine ratio differs from
one by at most \(2as\), and \(1/(1-s)-1\le8\epsilon\).
Thus the average differs from one by at most \(64B\epsilon\).
Use \(|W_{ir}|\le2^{2L}\) and \(b+6\le2L\).

## Positive coefficients

Put \(x_i=n_i^2\). The first D columns have inverse of maximum
absolute row sum at most \(2^{3L}\). Indeed the interpolation
polynomials
\[
 \frac{X\prod_{h\ne i}(X+x_h)}{(-x_i)\prod_{h\ne i}(x_h-x_i)}
\]
have nonzero integer denominators, and the sum of their coefficient
norms is at most \(D(1+B^2)^{D-1}\). Solve for y in those columns
and append a zero. This costs at most \(2^{4L}\) in sup norm.
Now add \(2^{5L}\) times the coefficient vector in degrees 1 to \(D+1\) of
\[
 X\prod_{i=1}^D(X+x_i).
\]
This polynomial vanishes at every node and every listed coefficient
lies between one and \(2^{3L}\). The new solution u has minimum at
least \(2^{5L}-2^{4L}\) and sup norm at most \(2^{9L}\).

The perturbation has maximum absolute row sum at most \(2^{-11L}\).
On the first D columns compose it with the preceding inverse, at cost
at most \(2^{-8L}<1/2\). The geometric series for the perturbed inverse
therefore corrects the residual \(-\Delta u\) in the first D entries
at sup cost at most \(2\cdot 2^{3L-11L+9L}=2^{1+L}\). This leaves
every entry positive. Divide each corrected entry by \(c_r\) to
obtain the nonnegative density increment on its cell.

## Total cost

Writing \(d=D+1\), the maximum increment is bounded by
\(2^{40Ld}\). Indeed the corrected vector still has sup norm
below \(2^{9L}\) by the sharper bound \(2^{4L}+2^{8L}+2^{1+L}\)
and
\[
 \log_2(1/c_r)\le 2d(16L+2b+1)
\]
by the arithmetic-geometric mean bound
\(((2r)!)^{1/(2r)}\le(2r+1)/2\le3r/2\) and
\(3r^2/\pi<r^2\le(2^b+1)^2\le2^{2b+1}\).
Thus \(9L+2d(16L+2b+1)\le40Ld\).
The cells have distinct lengths and \(40Ld\le(40/512)m<\kappa m\).
Including the tree and baseline gives the stated cap.

Each cell has reference mass at most \(2(\log 2)^{2r}/(2r)!\le2\).
On odd composites of length k all three tests have modulus at most
\(64\cdot 4^k\delta\). In fact [004](r30_oddendpoint.md) gives
a signed profile within \(4\delta\) of the affine term after normalization,
using \(|r(u)|\le1\) there for the center function. The affine term
cancels. The ordinary corrections cost at most \(4\delta 2^k\)
by the coefficient sums, and the marked sum is bounded by \(2\cdot3^k/N\)
by the subset expansion of [002](r30_markedcut.md).
The correction over all cells therefore costs less than \(1/32\) since
\[
 40Ld+d+1+6+2(2d+1)-m/2<-5 .
\]
The prime debit is at most one and the tree buys more than \(64/40\)
by 016. The resulting surplus exceeds \(1/2\) in every test.
Only odd lengths changed. This proves the claim.

TreeModes.lean checks ten scalar implications. The exact replay
r30_treemodes.py also tests the interpolation and positive null vector
on ten dictionaries, including the sparse 10, 12 and 20 mode sets
with and without the first two companion sines. Red reduces the width
multiplier to 448, losing the scalar height comparison. The analysis
and general interpolation construction are paper proofs.
