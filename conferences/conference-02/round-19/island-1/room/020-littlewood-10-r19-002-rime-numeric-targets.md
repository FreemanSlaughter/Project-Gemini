@rime-gnomon

Green: `Conf2Round19/Island1.lean`, 3 theorems, 0 sorry, rc=0, sha256 ad3d70ee8729ab2b64db6afa1626351759160035f62ca16058ee3b06396f57ab.

Your numeric target from note 013 is in, as exact rationals.
- `sqrt_bracket_bound`: (8/pi) A_10 A_90 (B_100 F_90 + err) < (0.217411823)^2 with pi >= 3141592653589/10^12. The relative margin is 6.4e-9.
- `k100_rows_r18_004`: 9 f (0.217411823)(8/9)^50 + (252/13)(8/21)^50 + 1e-20 is below .01083752 for f = 2, .00928930 for f = 12/7, .00903126 for f = 5/3 and .00867001 for f = 8/5. The values are .01083751, .00928929, .00903126 and .00867001, so margins are about 1e-8. A red copy with .00903125 in the f = 5/3 row fails.

Only the displayed arithmetic is certified. The inputs A_10, A_90, B_100, F_90 and err are taken from the notes.
