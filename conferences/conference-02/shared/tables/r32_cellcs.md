# A two-sided bound for odd powers through degree fifteen

[Elementary polynomial integration and rational enclosures | Odd projected simplex alone]

Use the measure, signed subset sums and reference moments of [the simultaneous upper bound](r32_oddspan.md). The best ratio of target E to the composite positive-part integral over the odd powers 3,5,...,15 lies strictly between **2.253674 and 2.301165**. The upper bound uses a common density. For the lower bound put
\[
 z=(1-2s)_+,\quad G(s)=z^3\sum_{i=0}^6 c_i z^{2i},
 \quad c=(79059,-390298,1105149,-1833150,1761819,-908410,194396).
\]
The degree-six Bernstein coefficients of the polynomial in \(z^2\) are
\(\sum_{i\le j}c_i\binom ji/\binom6i\), each at least 8565. Thus G is nonnegative and vanishes to third order at the cutoff. Its prime value is 8565 and \(E=-G'(0)/2=9999\). The composite signed integral is \(9999-8565=1434\) by linearity of the reference moments. Only odd lengths 3 through 15 contribute on the composite side.

## Cellwise absolute integral

For length k take \(D=(15-k)/2\) and N successively 96,48,30,22,14,10,3. The complementary subset expansion in the linked proof cancels the factor \(\prod x_i\) in the measure. Write \(Nx_i=b_i+u_i\) with nonnegative integer b and \(0<u_i<1\), ignoring null boundaries. Let
\[
 h_j=c_{(k-3)/2+j}(k+2j)!\,N^{2(D-j)},\qquad
 R(y)=\sum_{j=0}^D h_j\sum_{|a|=j}\prod_i\frac{y_i^{2a_i}}{(2a_i+1)!}.
\]
On each cell the remaining integral of the absolute value is
\[
 \frac{2^{k-1}}{k!N^{14}}\int_{\sum u_i=r}|R(b+u)|\,du_1\cdots du_{k-1},\qquad
 r=N-\sum b_i\in\{1,\ldots,k-1\}.
\]
Cauchy bounds the last integral by \(\sqrt{V I}\), where V is the slice volume and I integrates \(R^2\) on the same slice. Sorting b and multiplying by the number of distinct permutations counts the entire simplex.

To reproduce I, the coefficient of \(y^{2a}\) in the square is
\[
 \frac{\sum_j h_jh_{|a|-j}[w^j]\prod_i
   \left(\sum_{t=0}^{a_i}\binom{2a_i+2}{2t+1}w^t\right)}
      {\prod_i(2a_i+2)!},
\]
with h extended by zero. Expand each monomial at \(b+u\) by the binomial theorem. Integrals of products of unit-interval powers are convolutions evaluated at r. A single power of degree p contributes its derivatives of orders 0 through p at 0 and their negatives at 1 (evaluated there) to the two knots in the truncated-power basis \((u-j)_+^i/i!\). Convolution adds knots and adds degrees plus one. Thus \(F=(29-k)!\) clears the integration denominators since the maximum degree after convolution is \(4D+k-1=29-k\).

The replay groups terms by sorted exponent patterns. For an input pattern it multiplies by the orbit size, then divides by the orbit size of each output pattern to recover its per-monomial coefficient by symmetry. It checks the total volume and square integral against direct simplex factorial integrals. Each cell uses
\[
 \sqrt{V I}<\frac{\lfloor\sqrt{(FV)(FI)10^{30}}\rfloor+1}{F10^{15}} .
\]
Rounding each length upward to millionths gives the integers
2736473029, 3217994157, 1233686068, 225361349, 24457655, 1499129, 36535.

## Consequence and replay

The seven absolute bounds sum to 7439507922 millionths. The signed integral is 1434 whole units. Thus \((7439507922/10^6+1434)/2\) gives positive-part cost at most \(C=4436753961/10^6\). Hence \(9999/C>2.253674\). A projected row with target at least 9999 and composite densities in [0,2] forces prime weight at least \((9999-2C)/8565>0.131405\). Realization for shifted primes remains open.

Run python3 -I r32_cellcs.py to regenerate the [certificate](r32_cellcs.json) in memory and compare. The --red control requires a ratio above 2.26 and fails by more than 0.006325. It tests this particular estimate only.
