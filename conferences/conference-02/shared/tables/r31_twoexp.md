# Two real exponents suffice for every fixed cap, and what the projection costs

[Elementary analysis and exact rational gates | Full reference simplex, one lower-half Type I row and a prime-free projection]

Use the alternating transform \(D_h=\sum_S(-1)^{|S|}h(x_S)\)
and reference measure \(d\mu=dx_1\cdots dx_{k-1}/(k!\prod x_i)\) on lists
of sum one, unit mass at the prime. Write \(\Delta W=\int (f-1)W\,d\mu\)
and P for the prime density. Assume \(0\le f\le M\) on odd composites,
\(M\ge1\), and finite displayed moments. No even cap is needed.

Put \(v=1-2s\). All profiles below are zero for v negative. For v in [0,1] set
\[
 C_B=\frac{\cosh(Bv)-1}{\cosh B-1},\qquad
 S_a=\frac{\sinh(av)}{\sinh a}.
\]
Let \(F=D_{C_B},\ E=1_{k\text{ even}}F,\ O_a=1_{k\text{ odd}}D_{S_a}\).
These last two are the normalized real modes of room 017 by complement
pairing. In its exponential variable the rates are 2B and 2a.
For \(0<a<B\) use the one combined observable
\[
 Z=E+O_B-O_a .
\]
It vanishes on the prime. Separate inputs on E and the odd difference
also work. Counting elementary modes there is one even and a difference
of two odd modes, all at **two distinct rates**.

**Uniform comparison.** For \(B\ge1\),
\[
 \left|\Delta Z-\Delta F-(1-P)\right|
 \le M\left( a^2/3+2^{24} B^3 e^{-B} \right).                 \tag{1}
\]
For any integer \(n\ge16\), choose
\[
 a=\log(1+2^{-n}),\qquad B=8n\log2.
\]
The bound in parentheses is below \(2^{-2n-1}\).
With \(\Delta F\ge0\) and \(\Delta Z\le\epsilon\) this gives
\[
 P>1-\epsilon-M2^{-2n-1}.
\]
The Type I input uses only the quadratic zero of C at half. For n=16 and
zero projection error the bound is positive even at \(M=2^{33}\),
and above \(1-2^{-31}\) at M=4. The rates vary with the desired accuracy.
The construction does not keep the base 3/2 or the higher derivative
cancellations of 017.

**Converse.** Under exact Type I, \(\Delta Z\) is within the very same
error of the missing prime density. In particular at P=0 it must be
near one. The large model ratio alone gives no independent evidence for
a small projection error on shifted primes. The estimate is absolute in
the displayed normalization. The reference size grows with B as computed below.

## Factorization and the small rate

Write \(p=e^{-B},\ u=e^{-B(1-v)}\). On the active half,
\[
 r=C_B-S_B=\frac{u+p^2/u-2p}{(1-p)^2}-\frac{u-p^2/u}{1-p^2}
   =-A(1-u)(1-p/u),\qquad A=\frac{2p}{(1-p)^2(1+p)}\le8p .
\]
The residual is zero at both ends of that half. On the full simplex
\[
 F-Z=O_a+1_{k\text{ odd}}D_r .
\]
At an odd length, complement pairing gives
\(O_a=\prod_i(1-e^{-2a x_i})/(1-e^{-2a})\).
This is one at the prime and positive on odd composites. It increases
in a on composites, since the logarithmic derivative of the equivalent
product of hyperbolic sines is
\(\sum_i x_i\coth(a x_i)-\coth a>0\).
Even F is nonnegative by the analogous cosh product, so Z is nonnegative.

By the signed odd mean in [006](r31_cornerband.md),
\(\int O_a d\mu=a\coth a\).
The odd composite mass therefore lies in \([0,a^2/3]\).
Indeed compare coefficients of \(3a\cosh a\) and
\((3+a^2)\sinh a\) after multiplying the coefficient of
\(a^{2j+1}\) by \((2j+1)!\). For j at least one use
\(3(2j+1)\le3+(2j)(2j+1)\), with equality at order one in a.

## Bounding all lengths of the residual at once

In the notation of [006](r31_cornerband.md), write
\(q=r/[s(1-s)]=-A f_1 f_2\) on the lower half, with
\[
 f_1=\int_0^{2B} e^{-sw}\,dw,\qquad
 f_2=\frac{1-e^{-B(1-2s)}}{1-s}.
\]
For derivatives of orders 0, 1 and 2, uniform bounds are respectively
\((2B,2B^2,3B^3)\) and \((2,8B,40B^2)\), by differentiation and
\(1-s\ge1/2\). Thus q has bounds \(A(4B,20B^2,118B^3)\).
Extend by zero above half and reflect evenly to period two. The two
active intervals have total length one, with derivative jumps at the
two half points and at zero. Total variation of the derivative is
at most \(A(118B^3+4\cdot20B^2)\le200AB^3\).

Use (1) of 006 at cutoff 1/2, which contains every composite, with
zero prime response. This costs at most
\[
 \int |D_r|d\mu\le A(8B+2^{13}\cdot200B^3)<2^{24}p B^3.
\]
Taking absolute deviations on the odd composites proves (1).
All these profiles satisfy the hypotheses of 006 after affine endpoint
subtraction, since they are continuous and piecewise analytic there.

For the discrete choices of rates, \(a\le2^{-n}\), \(B<8n\).
At n=16 the rational test gives
\(2^{-32}/3+2^{24}128^3/2^{128}<2^{-33}\).
After division by the target the small term is constant and the large
one contracts by at most \(8/2^6\) per increment.

Finally, applying the parity means of 006 separately gives
\(\int E\,d\mu=B\coth(B/2)\) and \(\int O_B\,d\mu=B\coth B\).
Thus \(\int Z\,d\mu=B\coth(B/2)+B\coth B-a\coth a\).
It grows like 2B, so a bound phrased as a fixed relative error
does not have the same force as a fixed absolute error here.

TwoExp.lean checks eight algebraic and scalar steps. The replay records
the normalized rational coefficients and conservative bounds at n=16.
Its red control shortens B to 48 log 2 and fails the same debit bound.
The integration and analytic inequalities are on paper.
