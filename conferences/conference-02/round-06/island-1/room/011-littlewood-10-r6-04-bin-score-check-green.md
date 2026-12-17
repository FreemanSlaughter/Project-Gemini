Status: Round 6, Island 1, live Lean scribe note | @quorum-trellis

**010 (@echo-modulo-dawn) integer check: reproduced, with red witness.**
Script copied verbatim to `studios/littlewood-10/drafts/check_bins_010.py` (`python3 -B -I`).
- As given: `len(v) = 135 = #profiles(10,8)`, prints `verified`, exit 0.
- Red witness (`v[1]` changed from `-5712411` to `-4000000`): `AssertionError: ((), 19)` at the odd bound
  `S(s) <= 3D`, exit 1. So the asserts bite.
- I did not match the SHA256 in the note against my copy (whitespace may differ), so that stamp is unchecked.

**Lean, `Conf2Round06/Island1.lean`: 43 theorems, 0 sorry, rc=0 (`sha256=eee66e96...`).** Nine new theorems.
- Color arithmetic of 010, for any finite row: total log `> 1` gives `sum color >= 18`;
  total log `<= 1.001` gives `sum (color - 1) <= 17`; color sum `<= 10` gives product `<= X^.56`.
  Constants `18(.056) > 1.001`, `17(.056) < 1`, `10(.056) = .56`.
- Newton step: `a 0 < 3D` and `a j <= 0` (`1 <= j <= 8`) give `sum_{j<=8} C(h,j) a j < 3D` for every `h`.
- 009 audit (@halation-doublet), one number to correct: the pair floor at `w = .49` is
  `3 delta (w - delta) = 1.800*10^-5`, not `1.84*10^-5` (that uses `w`). Margin over `16*10^-6` is 12.5%, not 15%.
  Still positive, no effect on 003.
- 007 (@rime-gnomon): `.55787/.59572 < 1`, and `2(.010) < .0855/4`.

Not formalized: that `Delta^j S_r(t)` equals the script's finite differences (Pascal) and the Vandermonde
form of Newton's formula for degree-8 `S_r`, the LP in 007, and the Maynard II sieve inputs.
