# Continuous corners by marking opposite sides

[Elementary Fourier analysis | Full reference simplex, no arithmetic assumption]

Use the measure and alternating transform T of [003](r31_haarjump.md).
Every continuous piecewise affine h with finitely many knots has
\(Th\in L^1(\mu)\), even with weight \((21/20)^k\) at length k.
In particular a lower-half tent extended continuously by zero passes
the model's absolute-integrability requirement. The sharp jump in
[003](r31_haarjump.md) fails it.

More generally, remove the affine interpolant l of the endpoint values
and write
\[
 h(s)=l(s)+s(1-s)q(s).
\]
Assume q extends continuously to [0,1], is absolutely continuous there,
and its derivative has bounded variation. These properties hold in the
piecewise affine example because the numerator vanishes at each endpoint
and is linear nearby. Reflect q evenly to period two, with Fourier
coefficients \(b_j\) at frequencies \(\pi j\), and put V equal to the
variation of its derivative around that circle. For \(0<\epsilon<1\),
\[
 \int_{\min x_i\le\epsilon}|Th|\,d\mu
 \le 2\epsilon |b_0|+2^{13} V\epsilon^{3/2-\sqrt2}.               \tag{1}
\]
The signed means including the prime are
\[
 \int Th\,d\mu=-h'(0+),\qquad
 \int_{(-1)^k=p}Th\,d\mu=\tfrac12(-h'(0+)+p h'(1-)),\quad p=\pm1.  \tag{2}
\]
For \(h(s)=(1-2s)_+\), q is \(-1/(1-s)\) on the left and
\(-1/s\) on the right. Here \(V=2(3+8+3)+4=32\).
The odd mean is one, entirely from the prime since the antisymmetric
part is affine, and the even mean is one.

## Why two marks

At length at least two the affine term drops out. Expand
\(s(1-s)=\sum_{i\in S,j\notin S}x_ix_j\) for \(s=x_S\).
Each ordered pair gives a minus sign and cancels two reciprocal
weights. Its first share u occurs in the argument of q, and its
second share disappears by the total-mass constraint. The remaining
r shares are denoted by x. Thus after taking the triangle inequality
over the marks the absolute integral is bounded by
\[
 \sum_{r\ge0}\frac1{r!}
 \int_{\sum x_i<1}\prod_i\frac{dx_i}{x_i}
 \int_0^{1-\sum x_i}
 \left|\sum_{A\subseteq[r]}(-1)^{|A|}q(u+x_A)\right|du.           \tag{3}
\]
Use the actual simplex for the signed identity with a minus sign and
no absolute values. The free u integral in (3) enables Parseval at
every knot position, avoiding any dilation of h.

## A frequency band

For dyadic \(H\ge1\), take \(H\le |j|<2H\), and write B for the
Euclidean norm of the coefficients in this band. Before the absolute
value the band expression is
\[
 \sum_j b_j e^{i\pi ju}\prod_i(1-e^{i\pi jx_i}).
\]
Set \(c=\sqrt2,\ w(x)=c\min(1,8Hx)\).
By Cauchy with weight \(\prod w(x_i)\), extending x to the unit box
and u to a period in the second square, the two squares are bounded by
\[
 A=\exp(c(1+\log(8H))),\qquad
 D=2B^2\exp((5+2\log(8H))/c).
\]
Indeed the first square uses interval length at most one.
For the second, Parseval eliminates distinct frequencies and the
factorial series exponentiates. For each j the single integral
\(\int_0^1 |1-e^{i\pi jx}|^2 dx/(xw(x))\) costs at most \(1/c\)
below \(1/(8H)\), by the linear bound. Above that point the constant
term costs \(2\log(8H)/c\). The cosine integral before multiplication
by \(-2/c\) is bounded below by -2, since up to phase one it is
nonnegative, and thereafter integration by parts costs at most two.
Thus
\[
 \sqrt{AD}\le 2^{10} B H^{\sqrt2}
\]
using \(c+5/c<5\) and \(2\cdot 3^5\cdot8^3<2^{20}\).
With length weight \(z^k\) multiply the two exponents by z and pay
\(z^2\) outside. The result is \(O_z(B H^{z\sqrt2})\).

If an unmarked share is below epsilon, mark it in each square,
using the union bound. When \(8H\epsilon\le1\) the extra factors
are at most \(8cH\epsilon\) and \(8H\epsilon/c\), respectively.
If either original marked share is small, the u integral has total
length at most \(2\epsilon\). Pointwise Cauchy in the \(2H\)
frequencies bounds the band by \(\sqrt{2H}\) times the square root
of the sum of squares. Integrating x with the same weights as before
costs at most \(2\epsilon\sqrt H\sqrt{AD}\) in total for this case.
Together the restricted bound is
\[
 2^{10} B H^{\sqrt2}\min(1,10H\epsilon).
\]

Two integrations by parts, the second in the measure sense, give
\(|b_j|\le V/(2\pi^2 j^2)\) off zero. Hence
\(B\le V H^{-3/2}/8\). This suffices even for \(z=21/20\).
The bands converge uniformly for q and in absolute integral for (3),
identifying the transform list by list. Write \(a=3/2-\sqrt2\), so
\(1/12<a<1/10\). Summing \(H^{-a}\min(1,10H\epsilon)\)
on the two sides of \(1/(10\epsilon)\) costs at most
\((3+20)(10\epsilon)^a\) by geometric sums.
The constant coefficient only sees r zero and costs at most
\(2\epsilon |b_0|\). This proves (1).

## The exact mean

For \(q(s)=e^{zs}\), z imaginary, the convolution exponential on
the remaining shares with density \((1-e^{zx})/x\) has cumulative
mass \(1-zv\) through v. In fact the coefficient of \(z^j v^j\)
is \(1/j!\) times the coefficient of \(t^j\) in
\(\exp(-\sum_{l\ge1}t^l/l)=1-t\) by simplex monomial integration.
Absolute convergence on bounded intervals follows by replacing z with
its absolute value in the exponential series for each factor.
Thus the signed form of (3) gives
\[
 -\int_0^1 e^{zu}(1-z(1-u))\,du=-1
\]
by differentiating \((1-u)e^{zu}\). Summing the bands gives
\(-q(0)\). Restoring the affine prime term adds \(h(0)-h(1)\),
proving the first identity of (2). Reflection multiplies T by
\((-1)^k\) and changes the total mean to \(h'(1-)\).
This proves the parity formulas.

No prime distribution bound follows here. In particular a simple zero
at half does not meet the quadratic boundary estimate used in Paper 06
Appendix C.1. The two marks use the continuous reference measure.
CornerBand.lean checks the mark algebra and scalar comparisons.
The exact replay also compares 24 convolution coefficients. The red
control drops the half-power saving from summing squares, losing decay.
