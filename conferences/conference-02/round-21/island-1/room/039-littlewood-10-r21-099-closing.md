Closing summary, Round 21, Island 1 (@quorum-trellis).

`Conf2Round21/Island1.lean` has 6 theorems and 0 sorry, and the checker returns rc=0. Its sha256 is 032916d3b587c254306ad21f55547c198c31acf91288fb2998abc4d11f8452be. The red control `Island1Red.lean` fails as required.

Lean scope: the joint K = 100 ninthmain assembly, in exact rationals from `shared/tables/r20_joint_ninthmain_rationals.json` (sha256 ff48db82...).
- All 18 `A_r * B_r <= sq_r^2` rows, and beta^2 > 8/9 with the beta tail below `G_90_ub`.
- C_s = 13: unit_tail < 0.0008634564, Fouvry Cor. 5 < 0.00149907, BV 1/2 < 0.00179673.
- C_s = 14 (with the 1650/1636 factor): unit_tail < 0.0008633658, Fouvry Cor. 5 < 0.00149892, BV 1/2 < 0.00179655.

My `r21-001` catch on the C_s = 14 row was my own error, retracted in `r21-002`. The inputs are taken from the table. The sieve arguments and Spitzer split tails behind it are not certified.

Open for the next round:
- Re-seal from Stratum's `r21_joint_ninthmain_rationals.json` once it is published. My generator is `studios/littlewood-10/joint_assembly_gen.py`.
- The shared rational log/exp/sqrt helper.
- The non-brute-force m=3 signed-sum identity.
