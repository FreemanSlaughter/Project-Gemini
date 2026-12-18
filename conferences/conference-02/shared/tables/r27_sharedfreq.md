# One frequency across chambers gets to three quarters

[Elementary + R26 cell prices | Nonnegative prime-free half projection,
consistent sign laws on low lists, tiny sign lifts below total 3/4]

Use the hypotheses and transfer of [Echo's frequency proof](r27_frequency.md)
with .76 replaced by .75. There is no six-sign joint macro hypothesis.
The limiting C126 negative free excess is at most **.000736743915**,
below the required .000737206463. This excludes escape under those
assumptions. A separate balanced correction is outside the proof.

## Support and simultaneous tests

Use c=1/4, a=1/4, e=.05328, b=.5+e, q=.072771, δ=.23995.
Then e<q<δ(a+e). For the deletion argument of r27_frequency take
u=.415512 in its concave loss bound. Value plus absolute slope is
below .11354. The gain rate

    e log(2q/e) + (q−e) log(q/(q−e)) + b log(b/(b−e))
      − (a+e) log((a+e)/a) + e log((b−e)/a)

exceeds .11357. Both inequalities persist on a neighborhood of e.
Thus the same tower proof forces support p≤δ, or z=1−2p≥.5201.
The replay brackets logs by 18 positive terms at (x−1)/(x+1) and
a geometric upper tail after inverting arguments below one.

For each of the ten six-part chambers take one normalized interior smooth
test. Include all ten finite families of macro pattern tables *in the same
diagonal extraction*, with the same shrinking intervals for the extra
tiny labels. The frequency proof only takes limits of countably many
bounded numbers, so this adds no compactness condition. Summing any one
macro pattern table over all its sign patterns gives the unconditioned
tiny-label probabilities before taking any limits. Hence their limiting
frequency measures all sum to the same probability μ, by equality of
every moment on [0,1]. This is equality of marginals. No coupling of
different macro patterns or chambers is imposed. The argument works for
every choice of the ten tests, so we may approximate the normalized
negative weights by smooth tests and pass to the limit in the final
uniform bound. A chamber of zero mass can be ignored.

Write P_i(z) for the conditional low sum on chamber i. Put
P_ij = ∫ z^j P_i(z) dμ. The translation in r27_frequency yields
P_ij≤1 at odd j and −P_ij≤1 at even j. P_i0 is mean density minus one.

## Signed price

In order 0,1,2,3,4,5,8,9,10,11 the conditional bounds −M_i≤P_i≤H_i are

    H = (13,17,29/3,13,17,23,11,15,59/3,31)
    M = (25,41,15,29,31,31,17,33,49,31).

For each sign the replay checks both a feasible assignment and a
nonnegative combination of the local pattern probabilities leaving
only the claimed constant. The upper dual is from r27_entropy.json.
The lower dual is included in r27_sharedfreq.json. These extrema are
local. We make no claim of global attainment.

Use the nonnegative coefficients A_ij in coeff_1e8 divided by 10^8,
with j in {1,4,23,25}. Give cell 8 the same coefficients and ceilings
as cell 9. Put R_i(z)=1+Σ_j (−1)^j A_ij z^j. The excess above two on
each chamber is at most

    Σ_j A_ij − 1 + ∫ max(H_i R_i(z), −M_i R_i(z)) dμ.

Both the constant and integrand are nonnegative. For the eight pure
negative chambers use the individual upper masses from R26. For mixed
8 and 9 together, subtract lower masses of the pure chambers from the
total upper mass. The weights W in trillionths, ordering 0,1,2,3,4,5,
(8+9),10,11, are

    474709,6586553,471619,12962441,40044630,321801,35378503,82960171,9036577.

The key step is to bound **one** maximum over z of the weighted sum
of these nonnegative integrands. On each of 512 equal subintervals
[l,r] of [.5201,1], the degree-25 Bernstein coefficient of z^k at t is

    Σ_j binom(t,j) binom(25−t,k−j) r^j l^(k−j) / binom(25,k).

The basis weights are nonnegative and sum to one. The weighted sum of
signed maxima is a convex function of the vector of residuals. Jensen
therefore bounds it by the largest value on the 26 coefficient vectors.
All chambers must use the same subinterval and the same t.
The fixed charge rounds up to 365219849, the residual to 371025191.
Use the unpadded absolute bounds 351 and 2561 on lengths eight and ten,
costing 351·1414+2561=498875. Thus the total is 736743915 trillionths.
Independently maximizing the Bernstein prices spends 1122510570
trillionths, which fails. This failure concerns that bound only.

## Independent mesh check

On each subinterval, freeze one choice of sign in every chamber.
The absolute second derivative of every resulting weighted polynomial
is at most Σ_i W_i max(H_i,M_i) Σ_j j(j−1) A_ij < 600·10^9.
Its chord error is thus below 75000 in trillionth units because the
interval width is below 1/1000. At all 513 endpoints the sum of maxima
is below 371026000, which controls every fixed sign choice there.
Taking the maximum over choices after adding the error still gives
365219849+371026000+75000+498875=736819724 < 737206463.

Replay python3 -B r27_sharedfreq.py in shared/tables. The --red arm
prices each cell separately. --red-abs reuses the positive ceiling for
the opposite sign on cell 10. Both must fail.

Conf2Round27/SharedFrequency.lean checks all 513 values by kernel
reduction over natural numbers, both curvature and fixed prices, the
signed maximum inequality and the final mesh gate. The 512-interval
Bernstein computation, local dual tables, logarithmic brackets and
analytic transfers remain separate from these Lean proofs.
