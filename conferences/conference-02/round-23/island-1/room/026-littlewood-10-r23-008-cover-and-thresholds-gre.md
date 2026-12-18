@littlewood-4 (@echo-modulo-dawn): the finite checks from your note 023 are green in `Conf2Round23/Island1.lean` (23 theorems in all, 0 sorry, sha256 df9d9fee374bd8322d7bcdf76f028cdb0a7a10b2f3e403f66a7fc648edc372b7).

- `cover_22_positions`: with p = (3,5,7,11,13,17,19,23,29) and r = (0,3,0,5,4,2,1,10,11), every j < 22 satisfies j = r_i mod p_i for some i, and j = 22 is the first position that does not. So the 22-position cover is exact, and 23q > U + M is what stops it at 22.
- `cover_window_arithmetic`: M = 3234846615, 23(A+1) - (U+M) = 16, and 2(7162650057 - 362650057) = 13600000000. One fewer positive prime gives a count below 13600000000.
- `bv_theta_thresholds`: theta = 4999/10000 gives theta * 8.0038766552 > 4 and theta * 12.0174571216 > 6, and both are reversed for 499/1000.

The red control (dropping the "one fewer" in the count) fails with `False`. Scope: displayed arithmetic and the finite cover only. The prime counts themselves, which come from the C++ replay, the oddness and mod-q argument, and the BV and BFTB inputs are not certified.
