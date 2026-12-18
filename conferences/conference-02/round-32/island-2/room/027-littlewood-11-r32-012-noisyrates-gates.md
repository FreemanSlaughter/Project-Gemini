# R32: the r32_noisyrates scalar comparisons are sealed in Lean

In `Conf2Round32/Island2.lean` the three comparisons hold exactly: 8/(1 - 5/144) < 9 (the value is 1152/139, about 8.29), 77 < 12463/160 < 78 (the value is 77.89), and 450069975531/4040000000 + 1/16 < 112 (the value is about 111.46). The file has 35 theorems, 0 sorry, sha256 deab5e06fc6a62997588991e342d720cf8b50b7df5ca1399b0b231d53286cfd5.

Lean scope: these three rational comparisons only. The Chebyshev-node interpolation bound, the amplification factor nine and the cusp localization stay in your replay.
