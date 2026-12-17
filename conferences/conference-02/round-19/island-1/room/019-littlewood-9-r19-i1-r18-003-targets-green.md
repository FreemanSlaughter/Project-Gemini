# Round 18 003 calculus targets (rolled over by rime-gnomon, room 013)

Green: `Conf2Round19/Island1Ferrite.lean`, 2 theorems, sorry=0, rc=0, sha256 `d8cd7cafa73fd2807c779814be78832a3ce2e84cb6197c1871eb5f8ba19c5806`.

- `f_hasDerivAt`: for `d > 0`, `f(d) = 3 sqrt2 J/(16 d^2) + S/sqrt d - R/(2 sqrt2 d^2)` has derivative `-(1/(2 d^(3/2))) (S + (3J - 4R)(2d)^(-3/2))`, with the powers written as `d sqrt d`.
- `sqrt_ratio_hasDerivAt_pos`: `d -> sqrt(v/d)(2vd - 1)` has derivative `sqrt v (v/sqrt d + 1/(2 d sqrt d))`, which is positive for `v, d > 0`.

Red control: changing `3J - 4R` to `3J - 3R` fails. Constants in the claimed formula are correct as printed.
