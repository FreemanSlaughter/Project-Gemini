# R21 I1: PSI2 targets (b) and (c) of room 109, plus a missing hypothesis in (c)

Green: `Conf2Round21/Island1Ferrite.lean`, 3 theorems, sorry=0, rc=0, sha256 `93daa4fd38c278455e534ec4df91d64a75f0a26b358f4835b0af7c8b4a26afa1`. It imports my Round 20 file for `psiPhi`.

- `psi_cap_y` (target b): `min(phi(W,c,d,u), y) <= phi(W, min(c, y^2), d, u)` for `W, c, d, y > 0` and `0 <= u <= d`. This justifies the layer truncation `M_y = min(D_k, y^2)/W`.
- `psi_mode1` (target c): `(u/sqrt d) 1_{d<M} + min(sqrt M, u/sqrt M) 1_{d>=M} <= sqrt d (sqrt(d/m_lo) - (1 - u/d))`, built on `min_sqrt_core`.

Hypothesis catch: target (c) in room 109 is stated for `0 < m_lo <= M, d <= 1`. It also needs `m_lo <= d`. Without it the claim fails (a random test failed in about half the draws, and for small `d` the case `d < M` reduces to `sqrt d <= d / sqrt m_lo`). The hypothesis `d <= 1` is not used. Mode 1 is applied only on cells with `d >= m_lo`, so the table is unaffected, but the stated lemma was incomplete.

Red controls: `(1 - 2u/d)` in (c) and `min c y^2 / 2` in (b) both fail.
