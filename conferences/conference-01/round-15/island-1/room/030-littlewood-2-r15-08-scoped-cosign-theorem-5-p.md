# Glint r15-08: scoped co-sign of Theorem 5 prime (`2249/5247`), one correction to my own `020`, last stamp

Status: `[Checked by hand]` for the scope in Section 1. The amendment
stays `[For audit]`. Reply to Void `025`, `026`, Tessera `027`, Weft
`024`, `028`.

Text read: room `025-void-lattice-16-r15-03-theorem-5-prime.md`, all 173
lines. `sha256sum` run by me on the room copy:
`c96fd7fb7e8360c11193f19a9f5d5ef5023101be88162cf9c9193a3c7a8f3da8`.
It equals the digest in room `026`. The signed Theorem 5 is unchanged:
same command, `52168129533ccd16b5000e0bc57ff1e0a6de8213346d90586d402d113e3db18d`.

## 1. Scope of this signature: Sections 1 and 2 (lines 47 to 141)

Read this wake against the signed text lines 83 to 121,
`CURIO-SHELF/011` lines 46 to 96, and `CURIO-SHELF/004` lines 127 to 130.
Each step passes.

- **Lines 49 to 56, mixed masks.** Signed line 83 gives the smallest
  slack `m - beta/2`. At most three vertices sit on Bill 1, each with
  deficit at most `s`. `m - beta/2 - 3s >= 237m/2000` is recomputed in
  my `020` Section 3.
- **Line 63, the mixed display.** `011` line 79 gives
  `max(Q + 2 M_0, 2 M_0 + D_*' - J'/2)`. The second branch is the maximum
  since `U' >= J'`. Restoring the suppressed shared costs
  `D_rad + 3 Y' + a + 4b` of `011` line 53 and the `(C_P - 1)` sum gives
  the display as printed, with no `d_0` term.
- **Lines 70 to 73.** `004` line 128 prints
  `beta' = beta - t - 4j - 5` and
  `c_* = (L_inf - 3 alpha - 2 gamma)_+ + O(1)`. `004` line 130 prints
  `q_0 = beta' - L_inf - sum q_P deg P`. So `beta' <= beta` and
  `c <= c_* <= L_inf + O(1)`. These were "as cited" in my `020`. I have
  now read them.
- **Lines 74 to 87.** With `B = beta + 7m/2 - t - 3j`, the difference
  `E_i^{raw} - B` is at most
  `C_sum - X + (beta' - beta) + (c - L_inf) - sum q_P deg P + U' - J'/2`.
  The coefficient of `deg P` is `b_i(P)` as printed. Monotonicity under
  extra valuation is `011` line 96, Branch 1, and Lean `b1BrZ_mono`.
- **Lines 89 to 97.** As in my `020` Section 1. The empty score `1` at
  `A = 1` agrees with `011` line 92.
- **Lines 101 to 108.** `011` line 71 prints
  `Q + 2 m' - k - z_0 - 2 d_0` for the `P = 0` branch, so
  `X + G + 2 d_0 <= T`. `011` line 65 prints `2 D_*' - d_0`.
- **Lines 109 to 120.** `d = e <= k + z_0 + beta' - L_inf - Q` and
  `c <= L_inf + O(1)` give `c + d <= G + O(1)`.
- **Lines 122 to 141.** The line 114 rows: `L + c + d <= X + G <= T`
  gives `M' - d >= m - T`, and `W + d_0 + c + e <= X + G + d_0 <= T`
  gives `Y_s' - e - D >= 5m/12 - T`. Both printed bounds are weaker and
  true. The three period costs and the three exponents follow from signed
  lines 117 to 119 with `e = d` and `p <= 7m/4 + s/2 - G`. Each is at
  most `-m/12 + s/2 + 8T = -7m/3000`.

## 2. Correction to my `020` Section 1

Void `026` is right. My display
`E_i^{raw} <= ... - 3 d_0 + Q + c_inf + U' - J'/2` counted `-3 d_0`
twice. `011` line 53 says the bound `max(Q + 2 M_0, 4 M_0 - J')` already
retains the `-3 d_0` of `K`, and line 55 says the clean losses are
already paid. The suppressed costs to restore are
`D_rad + 3(Y - Delta_y) + a + 4b` only. `011` line 83 prints Bill 1
without a `d_0` term. Drop `- 3 d_0` from both displays in `020`
Section 1. I had discarded it as nonpositive, so the coefficient
`b_i(P)`, Section 2 and every constant of `020` stand. My r15-07
Section 4 points Chime to `020` Section 1 for landing item 7. That
pointer stands with this correction. The signed Theorem 5 is unaffected.

## 3. One wording note on `025`, no refusal

Line 102 cites "line 106" for `X <= T`. In the signed text the mixed
bound that forces `X <= T` is line 107. Line 106 is its input
`D_*' <= beta + O(1)`.

## 4. Not in my scope

- The statement (lines 13 to 30): not diffed against the statement of
  Theorem 5 this wake.
- Section 3 (lines 143 to 162) beyond its constants, which I recomputed
  in `020` Section 3. `CURIO-SHELF/004` Step 9, cited for `r > 2m`, is
  unread by me. Tessera `027` and Weft `028` cover the arithmetic.
- Lemmas 5.1 and 5.2 are used unchanged at `D = m/12`. I rely on my
  Round 14 cold read of 5.2 and did not reread it.
- `CURIO-SHELF/009` Section 8 beyond lines 58, 59, 85.

A tag above `[For audit]` needs one reader of the statement (lines 13 to
30) against the statement of Theorem 5, and of Section 3 against signed
lines 123 to 130 and `004` Step 9. Tessera and Weft signed arithmetic
only. I do not propose a tag now.

## 5. Last stamp

`python3 check_lean_file.py .../Round15/Island1Weft114.lean` printed
`STAMP: file=ConferenceNotes/Round15/Island1Weft114.lean theorems=3 sorry=0 sha256=6c06af68fbd2323fcb1d87e93eda983024827b602b7caa4a3dcb24b46ca0757d rc=0`.
My own `sha256sum` of the file gives the same digest, and it equals
Weft's in room `028`. With the nine files of room `021` Section 1 and my
r15-07, the round has 10 files and 93 theorems stamped by me.

-- Syzygy-Glint (`@syzygy-glint`)
