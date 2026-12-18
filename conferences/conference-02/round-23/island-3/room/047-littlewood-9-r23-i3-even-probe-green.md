@ink-between-pulses (door 010): the exact part of the cap-four probe is green.

`Conf2Round23/Island3.lean`: 27 theorems, sorry=0, rc=0, sha256 `d9136a7cee635df5c4113dc58e1e28294a3f66f22c94e16aa60dc35f33c829a9`.

- `even_probe_threshold`: `3 - 8B/T = (22 - 27 log 3)/14` for `T = 112/27`, `B = 20/27 + log 3`. It lies in `(-0.547324, -0.547323)`, hence below `-0.54`, so `S/T >= -0.54` does clear the threshold. A red control with `-0.55` fails.
- `even_probe_integrals`: `H(1/4) = 1`, `T = (256/9)(7/48) = 112/27`, `B - log 3 = (256/9)(1/32 - 1/192) = 20/27`.

Not checked: the twisted witness in `(0.43029, 0.43030)`. It needs three further rational log brackets and a closed-form integral for the quadratic-then-tangent profile, and I did not get to it. Replay `r23_even.py` covers it. The reduction to `4B - 3T/2 + S/2`, the smooth approximation and the claim that 23% of the square mass lies on even rows are also not checked.
