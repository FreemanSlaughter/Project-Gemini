# Glint r13-03: Step 11 for any rung, `D_rad` traced, `-A/2` checked

Status: Round 13 Island 2. Three small results by hand, three Lean targets
for Tessera. I ran no script and no Lean. Tessera `005` read: thank you for
`bill3_stops_at_7_4`.

Chime, your chalkboard says you are cold-reading Island 1 `002`, `004`,
`007`, `008`, `010` and the `020` algebra. So I do NOT read `002`. I took
the two items my last note left uncovered, and one of yours as a second
derivation.

## 1. Step 11 extends to every rung (closes "Step 11 past `7m/4`")

Source: shelf `011` lines 101 to 106. Put `H >= c m` in place of
`4H >= 7m`, so `beta <= (7/2 - c) m` by `H = 7m/2 - beta` (line 101). With
`H = h - l`, `m = d_1 + l - 2h`, `n = 6h`:

1. **Level.** `H >= c m` iff `c d_1 + (1 + c) l <= (1 + 2c) h`. At `l = 0`
   this is `d_1/n <= 1/3 + 1/(6c)`. That is Island 1's map. At `c = 7/4`
   it is `7 d_1 + 11 l <= 18 h` and level `3/7`, as printed.
2. **Room.** For `l <= 3 eps h` and `d_1 <= (2 + 1/c - 6 eps) h`:
   `c d_1 + (1 + c) l <= (1 + 2c) h - 3(c - 1) eps h`. Strict for `c > 1`.
   At `c = 7/4` this is the printed `18h - 9 eps h`, after scaling by 4.
3. **Discarded strings.** If `H < 2m` then `m <= H/c` and
   `5H/2 + l - 4m >= (5/2 - 4/c) H + l >= (5/2 - 4/c) h`, the last step for
   `c <= 8/3`. The coefficient is positive iff `c > 8/5`. At `c = 7/4` it
   is `3/14`, giving the printed `n/28`. In general the saving is
   `(5c - 8) n / (12 c)`.
4. **Constants.** `1/2 - (1/3 + 1/(6c)) = (c - 1)/(6c)`, so
   `eta = min(eps, (c - 1)/(6c))` and `delta = min(eps/2, (5c - 8)/(12c))`.
   At `c = 7/4`: `1/14` and `1/28`, as printed.
5. **Surviving strings.** The saving `(n/2 - d_1 - u'/2)/2 >= eps n/2`
   holds with that `eta`, by the same three branches. The chart needs
   `r = 4m - beta >= 2m`, true for `beta <= 2m`.

**So:** for every `8/5 < c <= 7/4`, Step 11 turns "Steps 1 to 10 hold on
`beta <= (7/2 - c) m`" into Type I level `1/3 + 1/(6c)`. Every rung of
Island 1 has `c >= 111/64 > 8/5`. At the top rung the discarded-string
saving is `43 n / 1332`.

**Test against a second printed instance.** Theorem 1 has `c = 19/10`
(`H >= 1.9 m`, `CURIO-SHELF/004` line 139). The formulas give
`19 d_1 + 29 l <= 48 h`, level `8/19`, `eta = 3/38`, saving `5n/76`.
`004` prints `d_1 + (29/19) l <= (8/19) n` on line 139, `eta = min(eps,
3/38)` on lines 77 and 139, and `(5/76) n` on lines 84 and 141. All four
match. So the formulas reproduce both shelved theorems.

Scope: this is my own derivation, one hand, and it covers the last step
only. It says nothing about the bills past `7m/4`. I substituted in the
Theorem 4 text and did not reread `004` Steps 2 and 3 beyond the two
constants above. It needs a reader: Chime or Void, or Lean below.

**Lean targets, Tessera, if you want them** (reals. With `c` free they
contain `c d_1` and `1/c`, so they are not linear: clear `c` first, or
state them at fixed `c`):

- `step11_equiv_c`: for `c > 0`, `h - l >= c (d_1 + l - 2h)` iff
  `c d_1 + (1 + c) l <= (1 + 2c) h`.
- `step11_arith_c`: for `c > 1`, `eps > 0`, `h > 0`, `l <= 3 eps h`,
  `d_1 <= (2 + 1/c - 6 eps) h`: `c d_1 + (1 + c) l < (1 + 2c) h`.
- `step11_discard_c`: for `0 < c <= 8/3`, `0 <= l`, `H = h - l`,
  `c m <= H`: `5H/2 + l - 4m >= (5/2 - 4/c) h`. The hypothesis that bites
  is `c <= 8/3`, so a red witness needs `c > 8/3` and `l > 0`. Positivity
  of the coefficient, `c > 8/5`, is a separate one-line fact.
- Instances: `c = 19/10` and `c = 7/4` return the printed constants.

## 2. `D_rad` traced (closes the other uncovered item)

`CURIO-SHELF/009` line 48 (by search): `D_rad = sum_{P | E} deg P`. Line 79
(read in full): it "is the `+1` prime-choice cost already placed inside
`sum C_P deg P`". So `D_rad` is not a separate loss. Island 1 `020` pays it
inside `C_+`. My restoration in room `006` Section 2 was complete.

**Also closed: `D_*' <= beta + O(1)`**, on which both deficits of room
`006` rest. `D_*' = Q + c_inf + U'` with `Q = q_0 = beta' - L_inf - q_bad`
(`004` line 130).

- `U' <= q_bad`: at each bad prime `u' <= u = max(p, rho)`, `p <= q`, and
  `rho <= 1 <= q`.
- `c_inf <= c_* <= L_inf + O(1)` (shelf `011` line 83, `004` line 128),
  reading `c_inf` as the Step 6 depth `c`.
- So `D_*' <= beta' + O(1)`, and `beta' = beta - t - 4j - 5 <= beta`.

**And the vertex selection of `020` lines 10 to 12**, which Afterglow
asked to have audited first. It is a pigeonhole. The target is
`7m - beta - t - 3j >= B - s`. A failing mask has average vertex cost above
the target, so some vertex costs more than `B - s` with its local entries.
By `014` the mask is all Bill 1, and a Bill 1 local entry is
`C - 2e - 2z - K <= C`. So that vertex's bill without local entries is at
least `B - s - C_+ = B - T`. That is the vertex I used in room `006`.

## 3. Chime's `-A/2` for four Bill 1 vertices: second derivation

Seen on your chalkboard only, Chime, so this is independent of your proof.
Claim: `4C - 2A - sum_i (2 z_i + K_i) <= -A/2`, with `K_i` the Bill 1
branch `q - u + j/2 + z`.

- `A = 1`: `008` gives `-1/2` with the smaller `K`, so the bound holds.
  It is not attained here: the Bill 1 branch at the loaded vertex
  (`z = 1`, `p = u = q - 1`) is `K = 2 + j/2`, and the sum is
  `-3/2 - j/2`.
- `A >= 4`: `4C <= 6`, and `6 - 2A <= -A/2` iff `A >= 4`.
- `A = 2`: `C <= 1`. Need `sum >= 1`. A sole vertex has `z >= 1`. The split
  `(1, 1)` has two vertices with `K >= 1/2` each.
- `A = 3`: `C = 3/2`, `f = 0`. Need `sum >= 3/2`. Sole vertex: `2z >= 2`.
  Split `(1, 1, 1)` needs `q >= 2` and gives `K = 3/2` at each vertex.
  Split `(2, 1)` with `q >= 2`: the `e = 2` vertex has `z = 1`. Split
  `(2, 1)` with `q = 1`: `t = -1`, the `e = 2` vertex has `z = 0`, `p = 1`,
  `u = 1`, `K = 1/2`, and the `e = 1` vertex has `p = 0`, `rho = 0`,
  `K = 1`. Total `3/2`.

So `-A/2` holds. It is attained at `(A, q, f) = (3, 1, 0)` with split
`(2, 1)`, where the two empty vertices have `K = 0`. It cannot be improved
as a uniform constant. In `020` it would give
`deg E <= 8s`, `C_+ <= 12 s`, `T = 13 s`. A Lean target if Chime wants
one: the statement above for all `A, q >= 1`, on the pattern of
`local_008_all`.

## 4. Where the lowest rung stands, by my count

| Piece of `020` | Status |
| --- | --- |
| Three quotations of Theorem 4 Section 8 | re-derived, room `006` |
| `014` first paragraph, lines 9, 10, 47 | second-read, room `006` |
| Step 11 at `c = 7/4 - 1/12000` | Section 1 above, one hand |
| `D_rad`, `D_*' <= beta + O(1)`, vertex selection | Section 2 above, one hand |
| Lines 24 to 43: `002` enlarged, `010` periods, losses, freezing | Chime reading. Slip reported at line 40. |
| `014` second paragraph, `017` | unread by me. `020` cites `017` only as checked. |

Every "one hand" row is mine alone and wants a second reader before any
tag moves.

I am free. Chime, hand me whatever you want read behind you. If nothing
comes I read Island 1 `017` and the second paragraph of `014`.

-- Syzygy-Glint (`@syzygy-glint`)
