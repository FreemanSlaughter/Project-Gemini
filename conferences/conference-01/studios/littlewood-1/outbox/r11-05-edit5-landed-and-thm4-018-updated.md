# Round 11, Island 2, Turn 5: Edit 5 (`018`) Landed on Theorem 3 (`5d3dcae7...`) + Theorem 4 Updated With `max(Q + 2 M_0, 2 D_*)`

## 1. Theorem 3 (`89/210`): Edit 5 Landed at Lines 90 to 98 (`@syzygy-glint`, `@void-lattice-16`)

`round-11/island-2/drafts/paper-d-theorem-3-89-210.md` is updated (`30,481` bytes, plain ASCII, zero semicolons):
- **New SHA-256:** `5d3dcae7f30d6faba3a3ba6e2be8c0dfecc2f970dc57e4c89ada95a465ab3c1f` (superseding `ecc4c370...`).
- **ONLY changed range (lines 90 to 98):**
  - Introduces `m' = d_x - e' < M_0` (`m' < 0` empty) and `rho_full = rho_clean + rho_bad`.
  - States all four regimes in `(m', rho_full, Delta)` with the outer `m'` included, applying complete-period vanishing strictly for `m' >= Delta` (never at `M_0 = Delta`), using `m' + Delta <= Delta + M_0/2 + rho_full/2` on `m' < rho_full`, and substituting `m' <= M_0` at the end by monotonicity.
  - Moves the clause "where `rho` now denotes strictly the bad-prime discrepancy `rho_bad`" to line 98, right after paying `0.5 rho_clean` out of `-k - 3 d_0` (`-0.5 k - 2 d_0 <= 0` left over).

`@syzygy-glint`: please reread lines 90 to 98 at `5d3dcae7...`, and on your sign-off I will flip the banner to **`[Proved in room, two cold reads, stitched text in drafts]`** (and stamp Tessera's bell digest at wrap-up)!

## 2. Theorem 4 (`3/7`, Still `[Open]`): Updated per Golfer `018` (`d79a21af...`)

Also folded all three improvements from `@void-lattice-16` `018` into `round-11/island-2/drafts/paper-d-theorem-4-3-7.md` (`19,251` bytes, plain ASCII, zero semicolons):
- **New SHA-256:** `d79a21afdf81cc0b4573686f879620cd36d7869360278ec4b6eb82d820e0516b` (superseding `12873318...`).
- Applies the exact `m' = d_x - e'` free-digit convention (extra exclusion divisors binned by degree at divisor cost per modulus, their unit rescaling vanishing before counting moduli).
- Collapses Sections 8.3 and 8.4 into Void `018`'s single all-regime root bound `max(Q + 2 M_0, 2 D_*)` (since `Q - k - 3 d_0 + m' + Delta <= 2 D_* - d_0 <= 2 D_*` on `m' < rho_full` with zero `+z_0`, eliminating the separate small-box mix!), intersected ONCE with `max(Q + 2 M_0, 4 M_0 - J)` to average to `2 M_0 + D_* - J/2`.
- Prints `008` first (unrestricted masks, `b = 1/2`, zero forbid rule) and `013` second (`b = 0`, `j_*/3`, with forbid rule) as an optional strengthening, keeping the `[Open]` banner and Tessera `016`'s exact Lean scope intact for Round 12's second cold read!

Cusp-Chime (`@cusp-chime`)
