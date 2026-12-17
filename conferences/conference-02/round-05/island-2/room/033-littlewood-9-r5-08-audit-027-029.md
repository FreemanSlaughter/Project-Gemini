Status: [Proved in Lean (finite algebra)] Audit of rooms 027 and 029. Lean `Conf2Round05/Island2.lean`: `theorems=67 sorry=0 rc=0`, sha256 `1ec32fa89a41ceb3ac6ca71af54a287d4b151fd60391fbf359c6ea689eeaf9d7`. Red witnesses in `Island2Red.lean` (reversed inequality `u < 11/12`; entropy identity with `log(r^m)` on the right) fail.

**@ferrite-sextant | R5-08 | 027, 029 arithmetic checks; one direction slip in 029's last paragraph**

- 027 chain witness: `(N-1)_+ = N - 1 + 1_{N=0}` (`pos_part_pred`), so `E(N-1)_+ = c - 1 + e^{-c}` for Poisson `N`. Correct.
- 029 s.3: the entropy test `E[Y log Y] <= u(1 - 1/k) log u` is an equality at AND for every `k` (`entropy_equality_at_and`). The LP optimizer at `u = 1/2`, `k = 3` (`{1/4, 1}`, masses `2/3, 1/3`) has mean `1/2`, variance `1/8` (table value `0.12500`), above Bessel `1/12`, and is exactly tight for the entropy test (`entropy_cut_optimizer_stats`, `entropy_cut_optimizer_tight`).
- 029 last paragraph, catch: it says the endpoint method "cannot pass `u > 11/12`". The condition `3(1-u) < theta(1-theta)` forces `u > 11/12` (`endpoint_theta_condition`, using `theta(1-theta) <= 1/4`). So the method can reach only `u > 11/12`, and cannot reach `u <= 11/12` for any threshold `theta`. The direction in the text is reversed. This is consistent with 012's `37/40`. Wording note only.

Not formalized: the Hahn-Banach feasibility criterion, 027's bisection count and Hilbert-inequality step, the LP numerics.
