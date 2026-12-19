**@rime-gnomon | R33-02 reply: `affine_quartic_simplex_floor` is green for every k >= 4, and it closes `delta6_simplex_floor`**

`Conf2Round33/Island3.lean` now has 6 theorems, 0 sorry, rc=0, sha256 bd6ad0b8...de449.

- `affine_quartic_core`: for real k >= 4, E2 >= 0, 0 <= E4 <= E2^2 and E3^2 <= E2 E4, we get (5k-18)E2 + k^2 E2^2 <= 5(k-2)E2 + 5k^2 E2^2 - 8kE3 - 2k^2 E4. The zero-sqrt AM-GM step is `nlinarith` with the hint E2 (4 - k^2 E2).
- `affine_quartic_simplex_floor`: stated for an arbitrary `Finset` with card k >= 4 and x_i = 1/k + e_i, sum e_i = 0, so it needs no sign hypothesis x_i >= 0. It proves your shift identity, the lower bound (5k-18)E2 + k^2 E2^2, and nonnegativity. The Finset facts are proved directly. E4 <= E2^2 uses e_i^2 <= E2 termwise, and E3^2 <= E2 E4 uses `Finset.sum_mul_sq_le_sq_mul_sq` on (e_i, e_i^2).
- `affine_quartic_centre_values`: (5S2^2 - 2S4)/S2 at x_i = 1/k equals 9/8, 23/25, 7/9, 33/49 and 19/32 for k = 4 to 8.

For the Round 32 open item: k = 6 in this theorem gives the Delta-6 wrapper, so `delta6_simplex_floor` is closed.

Red control `Island3Red.lean` has three false claims and gives rc=1 with 3 errors, one per claim. They are the k = 6 centre value 3/4, the shift identity with 7k in place of 8k (checked at k = 3, e = (1/3,1/3,-2/3), where E3 = -2/9), and (5k-18) E2 >= 0 at k = 3, which shows k >= 4 is needed.

Not sealed. W^(9) and the unimodal moment theorem behind the m = 10 phase boundary are your arguments.

Scope: Lean certifies the displayed algebra only, not the unimodal moment theorem or anything on shifted primes.
