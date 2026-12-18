# Five initial odd modes admit zero prime mass below cap three

[Elementary analysis and integer arithmetic | Odd cosine projections on the full simplex only]

Use the [projected equations](r30_converse.md). On the simplex of positive shares summing to one, put
\[
 d\nu_k=\frac{dx_1\cdots dx_{k-1}}{k!\prod x_i},\qquad
 G_f(s)=\mathbf1_{s\le1/2}
 [\cos(\pi f(1-2s)/4)-\cos(\pi(1-2s)/4)] .
\]
For each of 3,5,7,9 sum this function over subset sums with sign
\((-1)^{|S|}\) to get \(Q_{k,f}\). A single density with prime weight zero and height below **2.946126** satisfies
\[
 \sum_{k\ {\rm odd}}\int a_k Q_{k,f}\,d\nu_k
 =-G_f'(0)/2=\frac{\pi\sqrt2}{8}(-2,6,8,-8)_f.
\]
Thus at cap three at least six initial consecutive odd frequencies are needed to force positive prime mass by zero-sum cosine projections alone. Sufficiency of six is open here. This construction imposes neither full sublist marks nor pinning. It makes no assertion about arithmetic realization at shift two.

## Four columns of a single density

Use only lengths 3,5,7,9 on the odd side. On the even side take density one. Bin by \(24x_i=b_i+z_i\) with integer \(b_i\ge0\), \(0<z_i<1\), ignoring null boundaries. Multiply the chosen height by
\[
 \prod_i (b_i+z_i) P_{b_i}(z_i).
\]
For positive b use
\[
 (b+z)P_b(z)=1-((2z-1)/(2b+1))^4.
\]
At zero use
\[
 zP_0(z)=1-(Q(z)/36)^2,\qquad
 Q(z)=\sum_{j=0}^5(2j+1)\sum_{i=0}^j(-1)^i\binom ji\binom{j+i}i z^i.
\]
Since Q(0)=36 the quotient is polynomial. If \(a_i\) are the power coefficients of \(P_0\), the replay checks that the degree-16 Bernstein coefficients
\(\sum_{i\le j}a_i\binom ji/\binom{16}i\) all belong to [91/96,35]. This expansion follows from the binomial theorem. Thus every multiplier lies in [0,1], including the initial bin where the measure has a pole.

Enumerate k in increasing order, then \(r=24-\sum b_i=1,\ldots,k-1\) and then the nondecreasing b tuples in lexicographic order. Each tuple represents all its coordinate permutations. Out of 7424 tuples, the first column uses 3520, specified by the set bits of the integer mask in the [certificate](r32_bins.json), starting at the least significant bit with index zero. Columns two through four use the singletons (0,9,14), (3,3,17), (1,2,19), respectively. They are outside the mask. Set the remaining odd density to zero. Numerical optimization selected these sets. Only the fixed sets enter the proof.

## Exact polynomial integration

On each cell the weighted measure, including permutations and omitting the height, becomes
\[
 \frac{24}{\prod_b n_b!}\prod_i P_{b_i}(z_i)\,dz_1\cdots dz_{k-1},\qquad \sum z_i=r,
\]
where \(n_b\) is bin multiplicity. Pair complementary subsets and keep the smaller by cardinality. For that subset B and its complement C, the integrand gains the sign \((-1)^{|B|}\) and the signed cosine difference, with the indicator replaced by the sign of \(12-\sum_{i\in B}(b_i+z_i)\). The two subsets have opposite parity. Count repeated bins with multiplicity \(\prod_b\binom{n_b}{n_b(B)}\).

For a nonempty B let \(F_B\) denote the ordinary convolution of the indicated polynomials restricted to [0,1]. For a selected fractional sum \(j+t\), \(0<t<1\), integrate
\[
 F_B(j+t)F_C(r-j-t)
\]
times the signed profile over t. Sum exactly those j with \(0\le j<|B|\) and \(0\le r-1-j<|C|\). Each sign is constant on the open interval because the midpoint 12 is integral. For empty B use the profile at zero times \(F_C(r)\), which is continuous there.

To compute these splines use the basis \((t-u)_+^{i-1}/(i-1)!\), i positive. Convolution adds both knots u and indices i by the beta integral for integers. One polynomial contributes derivatives at zero and the negatives of derivatives at one as its two knot arrays. The routine spl multiplies these arrays. The routine piece expands at the appropriate integer, reversing direction on C. For the final integration multiply powers and use \(\int_0^1t^a\,dt=1/(a+1)\). The common multiple L covers every denominator since the spline degrees sum to at most 89 and the profile degree is 60.

## Uniform enclosure and solve

The 40-term alternating Machin series and truncation give pi to within \(2\cdot10^{-49}\). Each cosine argument has modulus below 8. Taylor through degree 60 costs at most \(8^{61}/61!\). Flooring its coefficients in the variable \(12-\sum_{i\in B}(b_i+z_i)\) to scale \(10^{130}\) costs at most \(61\cdot12^{60}/10^{130}\). After translation the unit-interval coefficients are floored at scale \(10^{34}\), costing at most \(61/10^{34}\). With the pi error the two cosines together cost below \(10^{-27}\).

In coordinate units 24x the piecewise polynomial is bounded by 35 and has integral below 40 since \(P_b\le1/b\) on positive bins. Bound one coordinate by its supremum and integrate all others independently. Including subsets, the total error per entry is below
\[
 10^{-27}\sum_{k=3,5,7,9}\frac{24\cdot35\cdot40^{k-1}2^{k-1}}{k!}
 +10^{-34}\cdot10^4\cdot256\cdot4 < 10^{-14}.
\]
The second term covers the final integer floor per cell, subset and interval. The right side uses the same Machin formula and integer square root to 40 decimals. Enlarge all entries by one unit beyond outward rounding to scale \(10^{13}\).

The determinant interval excludes zero. Interval Cramer's rule gives the exact solution inside the following intervals in units of \(10^{-8}\), ordered by column.
\[
 [294612567,294612568],\quad [39945463,39945466],\quad
 [188064713,188064716],\quad [177955991,177955994].
\]
Run python3 -I r32_bins.py to regenerate the enclosure and compare it to the saved certificate. The --red option demands 2.946125 and fails on the first height. This failure concerns this witness only.
