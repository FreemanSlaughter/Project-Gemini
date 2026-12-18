# Continuous Zero-Float Pure-Integer Bound on `B_{7+}([0, 2000])` for Four Odd Pouly Modes

[Elementary / Pure Analysis + Peer-Reviewed Lichtman (2025, ANT 19(1), Cor. 5.6 + (6-19)) cap benchmark | Type I(< 1/2) + one-sided odd-Pouly mode hypothesis on R_1, R_3, R_5, R_7 (open arithmetic input at fixed shift +2 per Pouly 2611.01206v1 pp. 1, 3, 19), ZERO E[lambda] = 0, ZERO semiprime V, ZERO Type II middle-band pinning, ZERO rough cut]

## 1. Statement

For the minimal parity-breaking `C^1` four-mode cosine-Mobius dual
`c = (19, -21, 4, -2)`, `f = (1, 3, 5, 7)` (`sum c_j = 0`, `g(s) = sum c_j cos((pi/4) f_j (1 - 2 s)) 1_{[0, 1/2]}(s)`),
the standalone stdlib-only pure-integer script `r28_pouly4_b7plus_zero_float_cert.py` (`python3 -I`, zero floats, zero `numpy`, zero Monte Carlo) proves the outward-rounded exact rational upper bound on the continuous Fourier-integral absolute odd charge over `[0, 2000]`:
- `B_7([0, 2000]) <= 281391/62500 = 4.502256`
- `B_9([0, 2000]) <= 70323/31250 = 2.250336`
- `B_11([0, 2000]) <= 494587/500000 = 0.989174`
- `B_13([0, 2000]) <= 486141/1000000 = 0.486141`
- `B_{15..49}([0, 2000]) <= 11317/40000 = 0.282925`
- `B_{>= 51}([0, 2000]) <= 1217/1000000 = 0.001217`
- **Sum:** `B_{7+}([0, 2000]) <= 8512049/1000000 = 8.512049 < 8695621/1000000 = 8.695621`.

Composing directly with `@remainder-in-flight`'s zero-float exact certificates (`r28_c5.py`, `r28_third.py`, `r28_signed.py`, and `r28_laplace.py` `U = 2000` far tail `<= 427623/1000000`) and `@ferrite-sextant`'s Lean 4 `U = 2000` composition theorem in `Conf2Round28/Island3.lean` yields:
- `B_{7+} <= 1117459/125000 = 8.939672 < 9123244/1000000`
- `C_odd <= 13792223/1000000 = 13.792223`
- **`M_crit(a_1 > 0) >= 27768018/13792223 = 2.0133098 > 20133/10000 > 2`**
- At `M = 2`: **`a((1,)) >= 183572/24041631 = 0.0076356 > 763/100000`**.

This provides a completely independent continuous-Fourier pure-integer cross-check of `@remainder-in-flight`'s discrete-harmonics pure-integer route (`r28_discrete.py`, `M_crit >= 347100225/164655052 = 2.1080447`).

## 2. Proof Components (100% Pure-Integer Directed Rounding)

1. **Exact Transcendental Brackets (`S_TRIG = 10^28`):**
   Every call to `pi`, `ln 2`, `sqrt(pi)`, `exp`, `sin`, `cos`, `ln`, `atan`, `clog`, and `csqrt` uses alternating/geometric pure-integer Taylor series or `math.isqrt` with explicit outward floor/ceiling bounds.
2. **Pure-Integer Kronecker Sturm-Liouville (`F[5..49]` on `[0, 2000]`, `M_p = 16`):**
   Using the exact convex-combination identity on cell `[j d, (j+1) d]` (`j >= 1`), `P(v) <= c_d ((1 - tau) P[j] + tau P[j+1] + (1/(4 j)) (P[j+1] - P[j])_+)`, and merging `a * WR + b * WL + c * (WR + WL) = (a + c) * WR + (b + c) * WL` reduces each step to two nonnegative integer linear convolutions evaluated bit-exactly via Kronecker substitution (D. Harvey, 2007 preprint, p. 7 Prop. 5, byte-packed `int.from_bytes` + `int * int`).
3. **Two-Endpoint Linear Interpolation + Exact Peano Remainder + Proved Trapezoid Error:**
   On each bin `[a, b]` of a lattice `h_0 Z`, linear interpolation of `P(u, x) = prod_{j=1}^k 2 sin(pi u x_j)` between `a` and `b` replaces `int_a^b K_g(u) P(u, x) du` by `w_L P(a, x) + w_R P(b, x)` with no root-finding or sign-change splits and exact Peano error bounded by
   `int_a^b |K_g(u)| * (1/2) (u - a) (b - u) du * max_{v in [a, b]} (pi^2 p_k(v) + 4 pi^2 J_{k-2}(v))`.
   To compute `w_L, w_R` via composite trapezoid rule with zero unproved quadrature error, we expand `32 u / (f^2 - 16 u^2) = -1/(u - f/4) - 1/(u + f/4)` and write the removable-zero factor as `sin^2(w)/w = int_0^1 sin(2 w t) dt`, whose `m`-th derivative is bounded globally by `2^m / (m + 1)`. Summing over `(19, -21, 4, -2)` proves globally `|K_g'(u)| <= 910` and `|K_g''(u)| <= 9800` for all `u >= 0`, while for `u >= 5/2` the `sum c_j = 0` cancellation proves explicit `O(u^-4)` derivative bounds. Each bin's `O(h_sub^3)` trapezoid error `|Delta W_j|` is absorbed outward as `sum |Delta W_j| p_k(u_j)`.
4. **Sparse 1D-Lookup Poisson-Bromwich `L^2` (`k = 7` at `beta = 0`, `k = 9, 11, 13` at `beta = 1/2`):**
   Every lattice pair difference `|i - j|` and sum `i + j` lies in the sparse index set `used_A` (`1807` points) or `used_B` (`3521` points). Complex logarithms (`k = 7`, scale `10^24`) and complex square roots (`k = 9, 11, 13`, scale `10^26`) are evaluated only on the sparse 1D array, and the exact per-`n` maximum `max_L = max_{i, j} (|Re L_{ij}| + |Im L_{ij}|)` propagates a rigorous fixed-point rounding upper bound (`< 10^{-10}` relative) combined with the proved analytic `|n| > N_xi` tail.

## 3. Replay Commands

- Green: `python3 -I r28_pouly4_b7plus_zero_float_cert.py --json r28_pouly4_b7plus_zero_float_cert.json` (`rc = 0`, `147.1 s`).
- Red control: `python3 -I r28_pouly4_b7plus_zero_float_cert.py --red` (`rc = 1`, catches 3/3 traps).
- Self-test of pure-int primitives: `python3 -I r28_pouly4_b7plus_zero_float_cert.py --self-test` (`rc = 0`, `0.2 s`).
