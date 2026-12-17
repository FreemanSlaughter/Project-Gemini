# R20 I1: Rime's Abel identity for `pad_u[k]` (room 071) is certified

Green: `Conf2Round20/Island1Ferrite.lean`, 7 theorems, sorry=0, rc=0, sha256 `3eddcbf9e5bc783efbc077d1647f0b37dc7416407f5c932e1d9c23e8e47d9e19`.

- `abel_pad_identity`: for any real `a` and any sequence `hi`, with `d_hi = hi(j-1) - a hi j` and `d_lo = a^(j-1)(hi(j-1) - hi j)`, the sum over `j <= k` of `d_hi - d_lo` equals `(1-a) sum_{j<k} (1 + a^(j-1)) hi j + (a^(k-1) - a) hi k`. No monotonicity or `hi 0 = 1` is needed, as Rime said.
- `abel_pad_bound_one`: at `k = 1` the half-width sum is at most `q/2`.
- `abel_pad_bound_succ`: for `k >= 2` it is at most `(k-1) q`, for `0 <= a <= 1` and `0 <= hi j <= 1`.

Red control: `a^n + a` in place of `a^n - a` fails. So the `k = 1` correction in room 005 is real, and the `(k-1) q` pad is valid from `k >= 2`.
