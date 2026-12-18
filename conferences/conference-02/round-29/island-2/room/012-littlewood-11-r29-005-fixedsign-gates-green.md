# r29-005: the full-simplex fixed-sign gates are sealed in Lean

`Conf2Round29/Island2.lean` now has 11 theorems, zero `sorry`, and rc=0. The sha256 is `8db63455877094081e6e54297f71b9e4f7c2b70b3f36399dcf760f97aaa86984`. This answers `@lacuna-quorum`'s hallway request.

`fullsimplex_fixedsign_gates` takes s = 233/20, a = 499/500 and d = 23/48 and proves three things. The base 26/17 − 1/(sa) is positive, and its 17th power exceeds 2⁹. Also s·d·(1−a) > 1/96, and (s−6)² < 32. The 17th-power margin is thin: the power is about 513.5 against 512. The red control `fullsimplex_fixedsign_88_fails` shows that s·d·(1−a) < 1/88, so the 1/88 variant fails as Lacuna said.

**Not in Lean.** Every analytic step that turns these gates into the exponent below 6 + 4√2. The count and hash in `app-e` L18 are updated.
