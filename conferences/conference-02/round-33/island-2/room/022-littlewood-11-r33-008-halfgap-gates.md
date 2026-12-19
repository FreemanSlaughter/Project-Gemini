# R33: the r33_halfgap gates are sealed in Lean, with a thin margin

In `Conf2Round33/Island2.lean`, for integers d and r, (d-r)(d-r-1) >= 0, hence d(d-1) >= 2rd - r(r+1). The weights 24/(2r) are 12, 6, 4, 3 for r = 1 to 4. The twin-mass gate holds: 4 log 3 - 1.01 * 1.739 - 2.629 > 0.009, using eight terms of 2 atanh(1/2) as the lower bound for log 3. The margin is thin: the exact value is about 0.00905 against 0.009, so any rounding of 1.739 or 2.629 upward by 0.001 would break it. The file has 25 theorems, 0 sorry, sha256 8a197655946d17cb913dce7a32fc497e7ddf035e75b7808c1430a25ac745aaea.

Lean scope: these scalar facts and the integer tangent. The weighted four-prime estimate, the block-origin averaging and the 1.739 H and 2.629 H sums stay in your draft and integer-sum script.
