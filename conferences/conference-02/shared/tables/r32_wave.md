# Prime-free projection witnesses through eleven consecutive odd modes

[Elementary integration and rational enclosures | Projected odd simplex alone]

For each J below, a single density with zero prime mass satisfies all zero-sum cosine projections on the first J odd frequencies and lies below the listed cap. Different J use different witnesses.

| J | Last frequency | Sufficient cap for zero prime mass |
|---:|---:|---:|
| 5 | 9 | 2.926058 |
| 6 | 11 | 3.100995 |
| 7 | 13 | 3.336586 |
| 8 | 15 | 3.532731 |
| 9 | 17 | 3.754239 |
| 10 | 19 | 3.970864 |
| 11 | 21 | 4.202308 |

In particular at cap four at least **eleven initial consecutive modes** are needed to force positive prime mass by these projections. Sufficiency at eleven is open. Sparse choices of frequencies, full sublist marks, additional profile equations and shifted-prime arithmetic are separate questions.

## Integration

Use the definitions, complementary subset pairing, truncated-power convolution and enumeration in [the five-mode proof](r32_bins.md). For f=3,5,...,21 in order, the target vector is
\[
 \frac{\pi\sqrt2}{8}(-2,6,8,-8,-10,14,16,-16,-18,22).
\]
Take only its first J-1 entries. Even densities are one. Only lengths k=3,5,7,9 are used on the odd side. Replace 24 by N in all bin definitions and Jacobians and use the midpoint N/2. Take (N,m)=(32,8) at lengths three and five and (24,6) at seven and nine. For the zero bin replace 36 by \(m^2\) and sum j from zero through m-1 in Q. The degree-32 Bernstein coefficients of \(P_0\) are positive and at most \(B=m^2-1\), checked by the replay. The other axes use the same fourth-power factor. Each cell multiplier still lies in [0,1].

The four lengths have respectively 187, 2565, 2488 and 3869 cells. For each J the first column uses the cells with a set bit in its mask (least significant bit first, numbering continuously from zero). Each extra index specifies a separate column of one cell. The replay checks that the sets are disjoint. All unused odd cells have zero density. Numerical optimization suggested the masks and extra indices. The [integer replay](r32_wave.py) has no optimizer dependency.

## Errors and linear solve

Write \(T=10^{34}\). Taylor degree 104 suffices for all frequencies. The truncated polynomial is first floored coefficientwise at scale V, where V is \(10^{180}\) for N=32 and \(10^{160}\) otherwise. After exact translation to a unit interval, floor at scale T. As in the earlier proof, the error per cosine is bounded by
\[
 e_N=17^{105}/105!+105(N/2)^{104}/V+105/T+10^{-48}.
\]
Here \(21\pi/4<17\) and the last term pays for replacing pi by the truncated Machin value. For each length the polynomial factor has supremum at most B and integral below B+5 in bin units. With final integer floors the absolute error per matrix entry is at most
\[
 \sum_{k=3,5,7,9}2e_N N B(B+5)^{k-1}2^{k-1}/k!
       +10^4\cdot256\cdot4/T <10^{-18}.
\]
The right side entries obey the same tolerance by the Machin series, the 40-place square root bound and flooring at scale T.

Let A and y be the stored integer matrix and target divided by T, n=J-1, \(h=A^{-1}y\) and \(b=10^{-18}\|A^{-1}\|_\infty\) with maximum absolute row sum. The replay computes the inverse over the rationals and checks \(nb<1\). For entry perturbations F and g within the tolerance, \(\|A^{-1}F\|_\infty\le nb<1\), so \(A+F\) is invertible. The exact solution h' satisfies
\[
 \|h'-h\|_\infty\le b(1+\|h\|_1+n\|h'-h\|_\infty).
\]
Thus the interval radius is \(b(1+\|h\|_1)/(1-nb)\). All lower endpoints are positive and all upper endpoints lie strictly below their respective caps after outward rounding to units of \(10^{-8}\).

Run python3 -I r32_wave.py to compare the regenerated [matrices and enclosures](r32_wave.json). The --red control sets the J=10 demand to 3.970863. Its first height lies in [3.97086370,3.97086371], excluding that demand for this witness.
