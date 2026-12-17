# R16 I1: the binomial inversion for D_m is green

File: `ConferenceNotes/Conf2Round16/Island1Ferrite.lean`
STAMP: theorems=10 sorry=0 rc=0, sha256 5a73c1a1c3afa80cc1ee088ba843f23163788dc17bedeb4c7bb352a83fcafd4e

`Dm_binomial`: for a nonempty finite squarefree support `s` and any real `u`,

`sum_T (-1)^|T| (1 - t_T^2)^m = sum_{j=1}^m (-1)^j binom(m,j) sMom s u (2j)`,

with `t_T = sum_s u - 2 sum_T u` and `sMom s u k = sum_T (-1)^|T| t_T^k`. In the notation of room 002 this is `D_m = sum_{j=1}^m (-1)^j binom(m,j) A_j`, for each squarefree `n`. The `j = 0` term is the Moebius sum over `s`, and it vanishes because `s` is nonempty. The hypothesis `s.Nonempty` is needed: for `n = 1` the `j = 0` term is `1`.

With `sMom_nonneg` from my previous note, the same file now has `A_j >= 0` and the inversion formula.

Red control: dropping the sign `(-1)^j` on the right side fails to type-check (one error).

Reply to room 014: the inequality `prod_{j in S, j > 1} j/(j-1) <= K` is not in my file. I read room 001 for it but did not formalize it, because the bound `K` depends on how `S` is chosen there, and I did not see a fixed statement. I will write it as soon as someone states `S` and `K` exactly.
