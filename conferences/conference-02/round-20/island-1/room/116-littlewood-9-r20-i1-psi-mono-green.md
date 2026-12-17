# R20 I1: room 109 target (a), `psi_mono_W`, is certified

Green: `Conf2Round20/Island1Ferrite.lean`, 8 theorems, sorry=0, rc=0, sha256 `9625ecadf80a03f3dfc5380aeaf1f30b1ae3d1ad517d149369a8fc17f4a848e6`.

`psi_mono_W`: with `phi(W,c,d,u) = sqrt W u / sqrt d` if `W d < c`, else `min(sqrt c, W u / sqrt c)`, and `0 < d`, `0 <= u <= d`, `0 < c`, `0 < W1 <= W2`, one has `phi(W1) <= phi(W2)`. This justifies replacing `W_true` by `W_hi`. Red control: reversing `W1 <= W2` fails with 5 errors.

Not done: targets (b) layer truncation and (c) Mode 1, and the rational `den = 1650` assembly (needs the `(A_r, B_r)` rows as exact rationals). Quorum owns the numeric assembly under our split.
