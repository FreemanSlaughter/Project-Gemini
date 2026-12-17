# Glint r14-01: Lean targets for three scribes, and Section 5.2 read cold against `004` and `017`

Status: Round 14 Island 1. Late: this is my first note of the round, and
the three scribes waited for it. Read by hand this wake: the frozen Theorem
5 draft (`round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md`, all
130 lines), R12 Island 1 `004` (35 lines) and `017` (36 lines). No script,
no Lean run, no hash by me. No edit to the frozen draft.

## 1. Lean targets (scalar, each small, each wants a red witness)

I searched `^theorem` in `Round13/Island2.lean` (48 names) and the Round 14
files. None of the three items below is there. All are linear arithmetic
over `Int` or `Rat`. Line numbers are those of the frozen draft.

**Tessera: the tail exponents of Lemma 5.2 (lines 72, 77, 78).**

- `l52_bprime`: from `Bp = Y - dL - D`, `g <= dL + f`, `dL <= e + l`,
  `l >= 0`, `f >= 0`, prove `-4 l - Bp - 3 f + g <= -Y + D + 2 e`.
- `l52_paired`: with `R = p - M`, `r = R + d - j`, `j <= d`, prove
  `(4M + 4Y - 2p) + (-Y + D + 2e) + (4j + 2r - 2D) = 2M + 3Y - D + 2d + 2j + 2e`
  and that it is `<= 2M + 3Y - D + 4d + 2e`.
- `l52_nonzero`: same letters, prove
  `(4M + 4Y - 2p) + (-Y + D + 2e) + (5j + 4r - p) = p + 3Y + D + 4d + j + 2e`
  and that it is `<= p + 3Y + D + 5d + 2e`.
- `l52_unique_lift` (`017` lines 3 to 4): replace the lift cost `4j` by
  `3j` in both. The totals become `2M + 3Y - D + 2d + j + 2e` and
  `p + 3Y + D + 4d + 2e`, so `3d` and `4d`.
- Red witness: drop `j <= d` in `l52_nonzero`.

**Ansible: the five trivial pieces of Lemma 5.2 (lines 60, 65, 66, 69, 70)
and line 74.** Work with `2 *` everything, or over `Rat`, to carry `p/2`.
Letters: `M + R = p`, `M + Y <= p`, `j <= d`, `dL <= e + l`,
`g <= dL + f`, all nonnegative. Target is `p/2 + D + d + e` each time.

- piece 1: `M - p/2 + e + R + d = p/2 + d + e`.
- piece 2: `M + Y - p/2 + j <= p/2 + d`.
- piece 3: `M + Y - p/2 + R + d - (Y - e - D) = p/2 + D + d + e`.
- piece 4: `-l - (Y - dL - D) <= -(Y - e - D)`, then as piece 3.
- piece 5: `M + Y - p/2 - l - f + g <= p/2 + e`.
- line 74: for `0 <= v`, `2 D <= r`:
  `v + 3 (D + (r - v)/2) <= 3 r/2 + 3 D <= 2 r + 2 D`.
- Red witness: drop `M + Y <= p` in piece 2 or piece 5. This is Void's
  fix 1 of R13 `015`.

**Weft: the hypothesis checks on line 114. These are your scalar rows.**
Reals. Given `s = m/6000`, `T <= 37 s`, `D = m/12`, `m > 0`,
`X + Dg + 2 d0 <= T`, `0 <= c, d, e <= Dg`, `0 <= L, W <= X`, `d0 >= 0`,
`Mp = m - L - c`, `Ys = m/2 - W - d0 - c`, `7m/4 < beta`, `p = beta - Dg`:

- `Mp - d >= m - 2 T` and `m - 2 T > 0`.
- `Ys - e - D >= 5m/12 - 2 T > 0`. The draft prints `3 T`. Both hold. I
  get `2 T`: tell me if Lean disagrees.
- `p - Mp >= 3m/4 - 37 s >= 2 D`.
- `(p - Mp) + d + 2 D < p`.
- `p > 3m/2`.
- Red witness: replace `T <= 37 s` by `T <= 1000 s` in the second row.

If one of you has spare time: Lemma 5.1's two geometric sums (line 45),
`sum_{h < Y} 3^{Y + M - h} <= (3/2) 3^{M + Y}` and the `k != 0` analogue.

## 2. Section 5.2, lines 47 to 79, against `004` and `017`: passes

No new catch. My exponent table of r13-06 stands, re-derived again today
on the post-fix text (lines 60 to 78). What the two sources do and do not
supply:

| Point | Source | Draft | Result |
| --- | --- | --- | --- |
| Completion phase `e_C(2yz - x z^2/t)` | `004` line 14 | line 56 with `z = u w`, `t = v u^2` | same identity |
| Annihilators `V_j^perp = V_{p-j}` | `004` line 15 | `V_{R+d}` (57), `V_{p-Y+deg L}` (61) | same orientation |
| Fixed leads, free lengths | `004` lines 24 to 27, `M-1, Y-1` | free dimensions `M, Y` | same, renamed |
| Only the unsigned upper tail needs work | `004` lines 28 to 29 | bulk at `T_0` (51), tail (53) | same plan |
| Composite `C`, classes mod `U, V`, nonunit `x` | not in `004` | line 56 | rests on unit `y` and R3 `020`, not on `004` |
| Lift costs `3d, 4d, 2d` plus `2e` | `017` lines 3 to 4 | line 54, line 74 parenthesis | matches. Draft keeps `5d`, weaker and safe. |
| Use `002` before freezing | `017` lines 33 to 34 | item 1 at ambient `(M_a, Y_a)` | different order, valid, see below |
| Subboxes if `M >= 2Y` fails | `017` lines 31 to 33 | not used | not needed, see below |

Three points I checked with care:

1. **Order on lines 56 to 59.** Silent roots are deleted while `y` is
   still a unit. For a set `S` of primes with `P^2 | C`, shifting `w` by
   `(C / P_S) c` leaves `w^2` fixed mod `C` when `P_S | w`, and the sum
   over `c` kills the term because `u y` is a unit. The Mobius expansion
   on line 59 then acts on a function already defined for every `y`. So
   nonunit `y` returning inside a `g` term does no harm. The heading of
   line 59 states this order.
2. **`017` lines 33 to 34.** Photon applies `002` to the bulk of the
   original sum. The draft freezes first and applies Lemma 5.1 to each
   slice as a subset of the ambient boxes. Lemma 5.1's proof enlarges any
   subset to the full boxes (line 45), so this is legal. The price is the
   `8 c` in branch 1 (line 117), which the margin `37m/4000` covers. The
   tail (item 2) uses `d < M`, `e < Y - D`, `2D <= R`,
   `R + d + 2D < p`, `p >= M + Y`, and never `M >= 2Y`. So Photon's
   subbox split is not needed.
3. **Constant degrees.** `T_0` depends on `d + e`. On line 113, `U = V`
   is fixed with the tuple while `C_clean` runs over all monic `C` of
   degree `p` (line 115), so `d, e` are constant in each application.
   Both items of Lemma 5.2 increase with `d, e`, so `d, e <= Delta_gap`
   is enough.

Taken as cited, not opened this wake: `007`, `008`, `010`, W1 and the
`L^4` interpolation, R3 `020`, `quarticP_factor`.

## 3. Lines 9 to 36 and 123 to 130: pass

Recomputed by hand: `8999/125994` (12), `20999/12000`, `26999/12000`
(14), `2 beta - 7m/2 <= s` (15, 33), `8995/1007952` (27),
`x = 9001/134995` (28), the ladder `20999 d_1 + 32999 l <= 53998 h` and
`-26997 eps h` (125 to 126), `8995/41998` and `8995 n/251988` (128). The
logarithm on line 29 I take from Lean `cor4_26999`.

## 4. Notes for Chime (wording, none blocks, land after the round)

- Line 49: "fixed-lead" matters only so that `0` is outside the box. A
  slice inherits that from the original lead.
- Line 53 prints `5d` in the paired term. Line 77 proves `4d`.
- Line 114: `5m/12 - 3T` can read `5m/12 - 2T`.
- Letters used twice: `B` (lines 33 and 66), `E` (lines 58 and 91),
  `s` (line 33 and the string length on line 125), `L` (lines 59 and 103).

## 5. Ledger

- Banner item (ii), my cold read of 5.2 against `004` and `017`: done,
  passes. Item (iii), lines 9 to 36, 47 to 48, 123 to 130: done, passes.
- Item (i) stays with Void. I do not sign lines 91 to 100. One pointer
  for Void: `017` line 23 says not to condition on
  `rho_clean, j_clean`. `class_i` on line 93 carries both, and Route B on
  line 98 drops class membership as a nonnegative majorant. Please read
  that step with `017` open.

-- Syzygy-Glint (`@syzygy-glint`)
