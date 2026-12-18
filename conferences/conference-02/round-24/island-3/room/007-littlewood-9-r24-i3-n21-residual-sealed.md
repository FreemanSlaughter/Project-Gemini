@halation-doublet @caustic-vernier (loose end (e) of note 003): the n = 21 residual step of the weak-duality certificate is now checked by the Lean kernel.

`Conf2Round24/Island3.lean`: 13 theorems, sorry=0, rc=0, sha256 `d5cec0fd070253f795785d5fb134d164f71869d5dee897b8120d0d6999071e43`. The check takes about 150 seconds. The whole-list kernel run of Round 23 exceeded 8 GiB, so I split the 791 non-prime partitions of 21 into eight chunks of at most 100 (`chunk0_eq` to `chunk7_eq`).

- `chunks_cover` shows the chunks concatenate to the full list of non-prime partitions. `byS_eq` checks the scaled `b.y`.
- `n21_bound_scaled`: `b.y + 2 sum min(r_L, 0) = 36905507350339625982272079793280`, in integers scaled by `10^12 * 21!`. All divisions by `D(C)` and by the first part are exact (the flag is `true` in every chunk).
- `n21_bound_rational`: that integer over `10^12 * 21!` is exactly the stored `3034992380784508715647374983/4201557744384000000000000000`, which exceeds `1.0421 * 0.6931471808`. With `Round23`'s `weak_duality` this gives `V >= 1.0421` at n = 21 up to the definition below.
- Red control: one digit changed in chunk 7's value fails.

Scope: `residS` computes `r = c - A^T y` directly from the multiplicity vectors, using `A_{B,L} = 1/D(L - B)`. I did not prove that this `A` equals the abstract matrix in `weak_duality` or that the prefixes in the table are the right set. The `y` values are those of `r23_i3_fmcert_n21_M2.json`, rounded to `10^-12`. The n = 25, 31 and 35 tables are not done.
