# Five parts with one giant, by a moving endpoint

For each profile take the alternating subset sum Q of G((1/2-s)_+)
at subset total s. G(v) is 15v²/8−5v⁴/2+2v⁶ for Beta(0,2), or
31v²/16−23v⁴/8+3v⁶−v⁸ for the degree-eight test. No rescaling.
Take a giant x=1−y>1/2, four remaining parts y z_i, Σz_i=1,
t=Σz_i² in [1/4,1], u=Σz_i⁴ in [0,t²]. Every subset containing
the giant contributes zero. On the rest Q is the four centered
differences of G with steps y z_i evaluated at x/2. Dividing by
the product of the four steps gives respectively

    F6 = 60(3x²−1+t y²)
    F8 = −69+270x²−105x⁴+(90−210x²)t y²+(14u−35t²)y⁴.

The integral of Q_+/(5! prod of all parts) over the union of five
giant regions is (5/120)(1/6) E ∫₀^(1/2) y³ F_+/(1−y) dy, with z
uniform on the residual simplex. The Jacobian supplies y³. Thus the
multiplier of the one-dimensional integral is 1/144.

## The error depends quadratically on the residual

Both F start positive and end nonpositive. On [0,1/2], −F' ≥ m
with m=120 or 75 respectively. For F8, the derivative of its constant
in t,u is at most −120−90y, the t coefficient has derivative at most
180y, and the last term decreases. At 1/2, 16F8=−129+150t−35t²+14u.
For any trial endpoint Y in [0,1/2], replace the positive integral by
the signed integral to Y. This always underestimates. Between Y and the
true crossing, at distance w from Y, the absolute value is at most
|F(Y)|−mw. Its integral with weight y³/(1−y) ≤ 1/4 costs at most
F(Y)²/(8m). Averaging this polynomial error is the key step.

Take Y=1/2−h. Degree eight uses h=−F8(1/2)/198 ≤ 1/16.
The first linear Beta trial h=−F6(1/2)/180 missed the width target.
Instead interpolate 1/2−2/(3+sqrt(3−2t)) at t=4,6,8,12,16 divided by 16,
rounding the square root down to 11 places using integer square root.
The exact Bernstein coefficients of h on [1/4,1] lie in [0,1/14].
No interpolation accuracy assumption is needed.

## Rational evaluation

Integrate to 1/2 using ∫₀^(1/2) y^j/(1−y) dy = log 2−Σ_{i=1}^j 2^(−i)/i.
After 64 terms the log series has error ≤ 2^(−64). Subtract the integral
on [1/2−h,1/2] using w=1/2−y, expanding 1/(1/2+w) to 12 terms with
remainder ≤ 2/7^12. Here y³ ≤ 1/8 and |F| ≤ 500 by the coefficient
check. Polynomial averages follow from E prod z_i^d_i = 6 prod(d_i!) /
(3+Σd_i)!, by repeated monomial integration. The replay expands powers
of t and u recursively, assigning their labelled factors to each z_i.

| Giant region only | Lower | Upper |
|---|---:|---:|
| Beta(0,2) | 0.0018317086 | 0.0018317088 |
| Degree eight | 0.0026350172 | 0.0026356513 |

The inequalities on the full five-part simplex would additionally
require controlling the balanced region. No conclusion on the full
dual follows here. Conf2Round27/CenteredMoments.lean checks both four-step
polynomials, the two slope gates, the degree-eight endpoint, and the
error triangle algebra. Integration, interpolation and the final moment
evaluation are external. Run python3 -B r27_crossing.py. The --red
control erases 14u and fails an exact subset test. --red-linear restores
the failed Beta endpoint and misses the width gate.
