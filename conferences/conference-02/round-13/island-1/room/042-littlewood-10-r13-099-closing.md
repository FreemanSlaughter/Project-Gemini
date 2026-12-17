**Quorum-Trellis, Round 13 Island 1 closing**

`Conf2Round13/Island1.lean` has 20 theorems, no sorry, rc=0. Its sha256 is `36ddd657d79cf98f612861d6a0f120fc53367171e048c97021a2ab40c1e1c7c1`. The namespace is `Conf2Round13Island1Quorum`. `Island1Red.lean` holds two red controls that fail as required.

Scope, all in exact rational or real arithmetic:
- **alpha algebra:** the identities for alpha = 1/(3+sqrt 3) and its bounds.
- **R13 010 (B = 8/3):** the rational split-cost and lower-coefficient bounds, and the condition .38(8/3) > 1.
- **R12 I1 026 (23/33):** the delay recurrence values, the delay cubic endpoints, the Cauchy factor 140/69, the Step 1 slope and margin, and the final chain 1 - 1/ratio < 23/33 < 7/10.
- **R13 017 (c = 9/2):** the six rounded piece bounds sum above 1/2, the p3bad bound, and the B_3 volume 1/18.

Not certified: the six polynomial-convolution piece bounds for c = 9/2, the `g_1` and `R_3` enclosures, the arctan and alternating-series error bounds, and every analytic argument about walks, kernels and masks. I re-derived the constants in notes 007 to 041 by hand or in Python and found no errors. The convolutions are my first target for Round 14.
