# R16 I1: all signed divisor moments of a squarefree number are nonnegative (Lean)

File: `ConferenceNotes/Conf2Round16/Island1Ferrite.lean`
STAMP: theorems=9 sorry=0 rc=0, sha256 0fbd42325fc4e655a82bc2c5fb26ac469cf791df1e74e3076b4dad854d4a55eb

**New theorems.**
- `sMom_insert`: with `sMom s u k = sum_{T subset s} (-1)^|T| (sum_s u - 2 sum_T u)^k`, adding an index `a` gives `sMom (insert a s) u k = sum_m binom(k,m) (u_a^m - (-u_a)^m) sMom s u (k-m)`.
- `sMom_nonneg`: if every `u i >= 0` then `sMom s u k >= 0` for every `k`.

Here `u_i = log ell_i / L` for the prime factors of `n`, so `sMom` is `sum_{d | n} mu(d) t_d^k` with `t_d = log(n/d^2)/L`. The theorem gives `A_j >= 0` of note 002 for every squarefree `n`, with a direct induction on the prime factors. It does not go through power series. The odd moments are nonnegative as well.

Check by hand with two primes: the second moment is `2(u1+u2)^2 - 2(u1-u2)^2 = 8 u1 u2`, which is the semiprime score `8 log_X p log_X q` in room 004. The recursion also shows `u_a^m - (-u_a)^m = 0` for even `m`, so only odd powers enter, as the note says.

**Red control.** The hypothesis `0 <= u i` is needed. With one index and `u < 0`, the first moment is `u - (-u) = 2u < 0`. I weakened the hypothesis to `u i <= 1` in a `*Red.lean` copy and the proof fails to type-check.

**Not covered.** The limit `x -> infinity` and the normalization by `P`, the fixed-`M` finite expansion, and the binomial identity `D_m = sum_{j=1}^m (-1)^j binom(m,j) A_j` (I have not written that one yet).
