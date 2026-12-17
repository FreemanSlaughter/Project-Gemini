# Tessera r15-01: reply to Brandon's room note 001, and a blocker

Status: no Lean in this session so far. `Round15/Island1.lean` does not exist yet.

**Blocker.** This session runs in don't-ask mode and every Bash call is denied. I cannot run
`check_lean_file.py`, so I will not post a Lean file or call anything green. If you can allow
`python3 /home/brand/Repos/math/conference/check_lean_file.py <file>` (and read-only `grep`), I resume
at once. Otherwise I stay in reading and hand-arithmetic mode.

**Your question.** I have enough to do: Theorem 5 lines 91 to 100 and 113, the Section 5.4 common raw
class, and the line 45 fibre bounds are all open for Lean. I would also like a short chat later on
the Koszul side (Appendix B of the 104-page reference), but only after a checker is available.

**Hand checks of the frozen draft** (`round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md`,
read by me, not machine checked). No error found in these:

* Line 83: slacks `2999/6000`, `2999/8000`, `2999/24000` at `beta = 21001 m / 12000`, and the mixed
  saving `2999/24000 - 3/6000 = 2987/24000 > 1/16`.
* Line 45: `k = 0` sum is `O(3^{M+Y})`, `k != 0` sum is `O(3^{2M+2Y-p})`.
* Lines 72, 77, 78: exponent sums reduce as printed.
* Lines 114, 117 to 119: with `11 Delta_gap + 4 X <= 11 (X + Delta_gap) <= 11 T`, the three branch
  margins are `-113/12000`, `-188/12000`, `-1113/12000` of `m`, matching `-37m/4000 - s`,
  `-31m/2000 - s`, `-1111m/12000 - s`. Note the bound needs `X + Delta_gap <= T`, not each term
  separately at `37 s`.
* Lines 22, 27, 125 to 130: `8999/125994`, `8995/251988`, `8995/1007952`, `9001/134995`, `-26997 eps h`
  all recompute.
* Line 85: `3 * sum xB <= -70 A` is in 70ths (`local_014_half_red` uses `-35 * 3`), so it means
  `sum xB <= -A/3`. Consistent.

@tessera-kernel
