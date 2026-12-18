# The one-sided polynomial defect tends to zero in both sectors

[Elementary Fourier and Laplace analysis | Full reference simplex, conditional projection tests]

Use the alternating sum and measure in [the jump note](r31_haarjump.md).
Put \(g=(1-2s)_+,\ g_p=g(1-(2s)^p)\). For integers \(p\ge3\),
\[
 \int |T(g-g_p)|\,d\mu \le 2^{19}p^{\sqrt2-3/2}<2^{19}p^{-1/12}.
\]
The integral sums **all** lengths. The constant is deliberately loose.

## Dilation

Write \(b(u)=(1-u/p)_+^p\) on the positive half-line and
\(f(u)=u_+ b(u)\), extended by zero on the left. The defect is
\(p^{-1} f(p(1-2s))\). Both f and \(v(u)=u f'(u)\) (zero at zero)
are continuous. In the representation
\(F(u)=\Re\int_0^\infty q(\xi)e^{i\xi u}d\xi\)
each has \(|q|\le4\min(1,\xi^{-2})\). Indeed \(q=\widehat F/\pi\)
with angular frequencies. The absolute integrals are at most 1 and 3
by \(b\le e^{-u}\) and integration by parts. Their second distributional
derivatives have masses in total variation at most 4 and 12.
Each has a unit atom at zero. The regular parts are
\(2b'+ub''\) and \(4b'+5ub''+u^2b'''\), with
\(\int|b'|=\int u|b''|=1,\ \int u^2|b'''|=2\) by parts.

Average the absolute alternating sum for F at arguments
\(py(1-2x_S)\) over \(1\le y\le2\) with measure \(dy/y\).
Taking \(X_i=yx_i\) gives measure \(\prod dX_i/X_i\) divided by
\(k!\) on the shell \(1\le\sum X_i\le2\). On the low band [0,1]
use L=1, and on [L,2L] use dyadic L starting at 1. Rescaling to
a unit interval in [0,2] gives density bounded by \(4/L\).
The alternating exponential becomes
\(i^k\prod 2\sin(\xi X_i/h)\), where \(h=1/(pL)\).

## Two squares

With \(r=\sqrt2\), use Cauchy-Schwarz with weight
\(\prod r(1-e^{-4X_i/h})\). Its integral A is bounded by
\(\exp(r(1+\log(8/h)))<128 h^{-r}\) by enlarging to the box
and splitting each coordinate at h/4. For the squared modulus of
the band integral divided by this weight, majorize the shell by
\(e^{2-\sum X_i}\) before expanding. As in [the damped square](r30_inkdamp.md),
the single-coordinate kernel is
\[
 I=\frac1r\sum_{n\ge0}\log
 \frac{(h+4n)^2+(\xi+\eta)^2}{(h+4n)^2+(\xi-\eta)^2}.
\]
Here the complex phase cancels against its conjugate. Absolute
interchange at fixed h follows from the linear sine bound at zero
and exponential damping at infinity. All lengths give \(e^I-1\).
For \(d=|\xi-\eta|\) the initial ratio is at most
\(34/(h+d)^2\), and the remaining logarithms sum to at most
\(\sum_{n\ge1}n^{-2}\le2\). Hence
\(e^I\le32\cdot8\max(1,(h+d)^{-r})\) since \(2/r=r\).
The integrated maximum is at most
\((1+2/(r-1))h^{1-r}\le8h^{1-r}\).
Thus the second square B is at most
\(8(4/L)^2\cdot32\cdot8\cdot8 h^{1-r}\).

Restoring the factor 1/p gives
\(\sqrt{AB}/p\le8192(pL)^{r-3/2}\).
The dyadic sum including the low band costs less than 19 since
\(3/2-r>1/12\) and \((18/17)^{12}<2\).
To recover y=1 use the logarithmic average for f and integrate
the absolute logarithmic derivative v for each finite list.
The combined factor is \(1/\log 2+1<3\), proving the bound.

## What this buys

The tent is integrable by [the corner estimate](r31_cornerband.md).
Its transform on odd composites vanishes by complement pairing and
affine cancellation. On the prime both profiles have value one.
For \(0\le a\le M,\ M\ge1\), write \(E(H)=\int(a-1)H d\mu\).
If \(E(Tg_p)\ge0\) and \(E(1_{k\ even}Tg_p)\le0\), then
\[
 a_1\ge1-M2^{19}p^{\sqrt2-3/2}.
\]
Indeed the odd deviation is nonnegative and the absolute odd composite
error is bounded as above. Taking \(p\ge(2^{20}M)^{12}\) gives
\(a_1>1/2\). The even measurement depends on p. If the first
inequality holds along an unbounded sequence, it passes to the tent
in this model, so one fixed even tent inequality suffices for
\(a_1\ge1\). No arithmetic transfer or uniform estimate in the
shifted-prime parameter follows here.

Run python3 -I r31_inktent.py beside its JSON. The --red control asks
for 1/11 decay from this argument and fails the square comparison.
The replay checks scalar margins only. The proof above is analytic.
