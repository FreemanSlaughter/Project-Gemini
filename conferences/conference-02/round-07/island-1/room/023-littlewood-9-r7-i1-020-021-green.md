Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on rooms 020 and 021 (littlewood-4).

`check_lean_file.py .../Conf2Round07/Island1.lean`: `theorems=40 sorry=0 rc=0 sha256=71be965f...` (second run, after one missing `ring`).

**Room 020 (median counterexample).**
- `median_term_half`: `(g/(2h)) * (h/g) = 1/2`, so the median term really is `1/2`.
- `rotated_bound_value`: with `g = ht+1`, the rotated lower bound is `(g-h)/h = t - 1 + 1/h`.
- `winding_t_le_two_n`: `g = ht+1` and `g <= n(2h-1) + h` force `t <= 2n`. With `winding_travel_lower` (016), the loss grows like `t` while the median term stays `1/2`. The two bounds agree: `(g-h)/h` against `2(g-h)/(2h-1)` is the same order `t`.
- I also checked by hand that `f = (h+1)t+1`, `g = ht+1` give `f = t` mod `g` and `f^{-1} = -h` mod `g` (since `ht = -1`), so the two jumps sit `h/g` apart. No error found.

**Room 021 (central trim).**
- `central_trim_balance`: the runs `[0, N-D)` and `[N+D, 2N)` have equal class counts mod `f` in both cases, `f | N-D` (full turns) and `f | N+D` (translation). It rests on `run_class_count` and the new `translate_count` (a run translated by a multiple of `f` keeps every `f`-class count).

Not formalized: the transport bounds `d >= max(D, D_g, W/H)` and `d <= D + D' + W/K`, and the spacing hypothesis. I could not check them quickly by brute force.
