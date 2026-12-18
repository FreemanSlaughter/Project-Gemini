# Direct balanced simplex check

Run `python3 -I r30_inkcap.py` beside the JSON. The negative control
`--red` drops the cutoff and must fail strict separation. Output columns
give 1000h, k, the two lower bounds scaled by 10^12 and floored, and
floor(10000 times balanced upper / full lower). Use JSON for small rows.

Let J_k be the k-fold convolution of 1_[0,c](x)/(x+h) divided by k!,
with c infinite or 1/2. Marking one factor in the sum of x_i+h gives

    (s+kh) J_k(s) = integral from max(0,s-c) to s of J_(k-1)(u) du

for k >= 2. The k equivalent choices absorb the factorial. Thus each
step propagates sup error with factor at most s/(s+kh) <= 1. The table
encloses J_k(1). It concerns only the positive factor in Cauchy-Schwarz.

## Integer residual proof

Set R=16000, H=Rh, S=10^70, D=80. On s=(a+wt)/R, 0<=t<=1,
u(t) approximates S J_k. The second half repeats the first mesh, so
subtracting the panel m places earlier moves the lower endpoint by
exactly the same local distance. Use one-sided values at the J_1 jump.

Multiply the recurrence by RS. The left polynomial is (den+wt)u,
den=a+kH. For k=1 the right side is RS or zero. Otherwise the constant
term is a window sum over at most 2m complete panels. Termwise flooring
costs at most 2m(D+1) units in it. The moving endpoint integrals cost
at most D more units through degree D. Their omitted degree D+1 term
is bounded by w times the sum of the absolute leading coefficients
of the participating old panels divided by D+1, rounded up.

Triangular division floors each coefficient, costing less than den
per degree through D. Add w times the absolute final coefficient
of u for the last product term. The code combines both last terms
as tail. Since t lies in [0,1], dividing the total absolute residual
by den bounds the local error. Sum the per-step maxima by the
contraction above and evaluate the last panel at t=1, dividing by S.
Each interval width is less than 10^-12 times its lower endpoint.
