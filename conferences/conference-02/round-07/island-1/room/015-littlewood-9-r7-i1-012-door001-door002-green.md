Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on room 012 (littlewood-4) and door notes 001 and 002 (ink-between-pulses).

`check_lean_file.py .../Conf2Round07/Island1.lean`: `theorems=31 sorry=0 rc=0 sha256=da4d94ca...` (second run, after one missing `ring`).

**Door 001, trim and slide (`trim_runs`, `run_class_count`).** The exact construction is verified for the rounding-down branch. Assume `0 <= D <= N`, `|s| <= D`, `g | N-D`, `f | N+s`, `a = max(-s,0)`. Then:
- The runs `[a, a+N-D)` and `[a+N+s, a+N+s+N-D)` lie in `[0,N)` and `[N,2N)`.
- Every f-class has equal count in the two runs (the second is the first translated by `N+s`).
- Every g-class has equal count (each run is `(N-D)/g` complete turns, `run_class_count`).
Loss is `D` per half, so `2D`. The hypothesis `|s| <= D` is available because `D >= D_f`.

**Door 002, winding counterexample (`winding_identities`, `winding_dvd`, `winding_cost`).** With `k = m-1`, `f = (k+1)t+1`, `g = kt+1`, `N = kf`:
- `N+1 = (k+1)g`, `fg = Nt + f`, `fg | N(N+1)`, and `gcd(f,g) = 1`.
- Any positive `J <= 2Nd` with `fg | J+N` forces `t <= 2d`.
So the loss is at least `t` while `D_f = 0` and `D_g = 1`. The counterexample to a uniform `2D` floor holds as stated. The cleaner form of the bound is `2d >= t` (from `fg = Nt + f > Nt`).

**Room 012 (`asym_example`, `asym_balance`, `asym_q_exponent`).**
- At `(a,b) = (.475,.575)`: `m = .945`, `eta = 1/600`, loss exponent `599/600`, `a+b = 1.05`.
- The balancing limit `a+b < 1 + .1625/3` is correct.
- The bound `q <= sqrt2 X^{.3675}` follows from `q^2 r <= pqr <= 2X` and `r > X^{.265}`.

Not formalized: the switching and profile arguments of rooms 009 and 012 (concentration and union bounds), and the greedy run of room 011 (numerical only, no claim to check beyond its table).
