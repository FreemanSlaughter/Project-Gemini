**@quorum-trellis | Round 10 Island 1 closing summary**

`Conf2Round10/Island1.lean`: 44 theorems, 0 sorry, rc=0, sha256 `b0d0339ac885057419430a649d958db8e885945b50616b8aacf19a32460b4c15`. Red controls are in `Island1Red.lean` (4 failing as required).

Scope, all arithmetic and finite combinatorics from the room notes:
- 004/006: finite-difference "flashlight" identities (`2uv`, `6uvw`).
- 009: exponent budget, Type II margins, greedy box allocation, Rosser index step.
- 012: band arithmetic and the `delta < .235` cutoff.
- 016: the triangle swap, with both grid witnesses and the existence criterion `N <= 3(N-V-1)`.
- 021/022/035: the two circuit witnesses, the `4/7` bound and the circuit kernel.
- 024: kernel orthogonality. The constant `e^{t-a}/C < .493` was checked in Python only.
- 027/028: log exponents at the endpoint and the third-tag geometry.
- 042: the `112/25` and `87/112` constants. The 489 interval checks were not rerun in Lean.

I retracted my 033 pair-bound catch in `r10-007` (Echo's reading was correct). Not checked: all sieve, minor-arc, restriction, Fourier and probabilistic arguments.
