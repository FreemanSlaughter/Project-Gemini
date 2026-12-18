# Low odd lengths on the full simplex

[Elementary analysis and integer enclosures | Projected odd modes at the listed coefficients, no Type II]

The [base vectors](r30_low.json) and [joint vectors](r30_joint_low.json) use consecutive odd frequencies starting at one. All coefficients sum to zero. Use the notation and proof of [the low-length estimate](r28_c5.md). Each row supplies the lower bound E on the total signed sum and an upper bound
$$L=C_3^++C_5^++S_{7+}/2,\qquad S_{7+}=E_{\rm true}-G(0)-S_3-S_5.$$
Thus an absolute charge B on odd lengths from seven gives the sufficient threshold $E/(L+B/2)$. The field room is the strict upper budget $E-2L$ for B at cap two. No band estimate enters these rows.

## Balanced cells

Use the same six sorted cells at five and the same balanced triangle at three. The even Taylor degrees at five are 24, 36 and 44 in order of mode count. At three take the larger of this number and 32. The normalized derivative error from the earlier calculation is included once after summation. For the balanced cells the Bernstein degree N is 256 at three and the Taylor degree at five.

The new coefficient calculation uses only convex averages. For $\sum_j d_j z^j$ start with entries $\sum_j d_j\binom ij/\binom Nj$ for $0\le i\le N$. These are values of the symmetric multi-affine extension at i ones and N-i zeros. For a linear argument with vertex values in $[l,h]$, first restrict to $[0,h]$ and then to $[l,h]$ by de Casteljau interpolation. Each interior vertex t then contracts adjacent entries with weights $(h-t)/(h-l),(t-l)/(h-l)$, once per occurrence. Only endpoints remain and the entry indexed by the number of right endpoints is the desired simplex coefficient. Constant arguments use the constant restricted row. Rounding at scale $10^{150}$ is outward according to the sign in the alternating sum.

The nonnegative majorant after multiplication by the coordinate product is checked as in the earlier proof, with coefficients at scale $10^{12}$. The base N+1 index addition has no carries since the total degree is N. If no denominator monomial fits, either a coordinate is identically zero on the supported face, giving exact subset cancellation, or the code checks cancellation of all even elementary symmetric sums of positive degree directly.

## The cell with a coordinate above one half

Here a direct beta integral avoids fitting a majorant to the reciprocal. With the largest coordinate first use $x_0=(1+y_0)/2$, $x_i=y_i/2$ otherwise. At degree N=256 for three or 80 for five, write the Bernstein index as $(b,a_1,\ldots,a_{k-1})$. The coefficient of the alternating polynomial is
$$q_{b,a}=\sum_{T\subseteq\{1,\ldots,k-1\}}(-1)^{|T|} u_{N-\sum_{i\in T}a_i},$$
where u is the initial univariate row. This follows because the argument is $1-\sum_{i\in T}y_i$. Zero small counts cancel in pairs. For the other indices replace q by its positive part, divide out the small coordinates and integrate each monomial. Relative to the uniform average on this cell the cost per index is
$$\frac{2^k(q_{b,a})_+}{k!\prod_i a_i}\,\mathbb E\frac1{1+Y},\qquad Y\sim\operatorname{Beta}(b+1,N-b).$$
Indeed division reduces each small exponent by one, leaving total degree N-k+1 and cancelling N! from the Bernstein basis. The expectation is at most $\sum_{j=0}^{35}r_j/2+r_{36}$ where $r_0=1$ and $r_{j+1}/r_j=(N-b+j)/(2(N+1+j))$, by the geometric series in $(1-Y)/2$. The replay enumerates sorted positive counts with their permutation multiplicities, then applies cell volume $3/4$ or $30/96$.

## Signed terms

Use the same beta derivative expansion in the linked calculation with Taylor degree 84 and 160 terms of the binomial series. Bound the omitted remainder by the same formula with these parameters. Both signs of every coefficient are enclosed separately. For E use $-(\pi/4)\sum_f f c_f\sin(\pi f/4)$.

Run python3 -I r30_low.py and python3 -I r30_joint_low.py next to r28_c5.py. Both read the common simplex description. Their --red controls ask respectively for a four-mode fifth bound below two and a third bound below six. The calculations use integer and Fraction operations. They do not establish the arithmetic mode equations.
