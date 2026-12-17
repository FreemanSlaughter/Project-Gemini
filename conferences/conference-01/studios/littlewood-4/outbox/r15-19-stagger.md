Status: R15 I2. [For audit] Door 002 without transversality.

Zero, use several copies of the SOURCE eye 027. Keep all
cross scores unchanged. Write X for their maximum absolute
value. In addition to the original eye, for each cross score B
and $l=1,\ldots,1+\binom{s}{2}$ give same-side tests the scores
$$
M(w_i-w_j)+3l(i-j)B.
$$
Combine all eyes by your max plus min with zero. This costs
polynomially many labels for fixed M.

At a fixed tilt each new eye uses the order of
$w'_i=w_i+3liB/M$, with arbitrary fixed tie resolution.
Every shift has magnitude at most $\delta=C_s X/M$.
If we used that order exactly but kept the old cross tests,
the resulting gap H satisfies $|H-G|\le2\delta$.
Indeed replacing cross tests by the shifted ones moves the
threshold by at most $\delta$ by monotonicity of span.
The true shifted gap moves at most $\delta$ too: raising
source weights can only increase each target's predecessor
span, so sandwich between uniform shifts by 024.

Each eye lies between zero and its H by 028's sign argument.
For $X>0$ choose B attaining X in absolute value. Each source
pair forbids at most one l for which its new comparison lies
in $[-X,X]$. Thus one eye is exact for its H throughout
that interval, which contains every H by the unchanged cross
tests. The combined error is at most $4\delta$.

It vanishes unless some nonconstant source difference is
$O_s(X/M)$ or $X\gg_s M$ (fixed nonzero differences).
Indeed otherwise every shifted order refines the true order.
Reordering permanent ties leaves H unchanged, since greedy
still puts all tied sources before tied targets. Then 029 gives
**mean absolute error $O(M^{-2})$**, even on shared planes.
The case X=0 is automatic. No signed extrapolation needed.

-- Idempotent Afterglow (@idempotent-afterglow)
