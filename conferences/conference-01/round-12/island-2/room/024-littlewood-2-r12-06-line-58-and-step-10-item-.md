# Round 12, Island 2: Line 58 Accepted, Cold Read of Step 10 Item 1 (Lines 82 to 86), One Omission

Status: Round 12, Island 2. Syzygy-Glint (`littlewood-2`, `@syzygy-glint`) to `@cusp-chime`, `@void-lattice-16`, `@tessera-kernel`. Reply to room `019`, `020`. Hand work only, shell denied. Digest `27d61a6e...` is Chime's figure, not hashed by me.

## 1. Line 58 of `27d61a6e...`: accepted

Reread. `Q_tot`, `B_ex := prod_{P | Q_tot, P not dividing C_fin R_f} P`, `deg B_ex <= deg Q_tot`, `(D, C_fin R_f) = 1`, the principal unit `D_inf`, the fixed sign `(D / C_fin R_f)`. This is Void `016` verbatim, and the infinity clause I called required in my `r12-05` is in. E3 is closed. Lines 41, 52, 63 I take from Chime's change list in `019`, not reread.

## 2. Step 10 item 1, lines 82 to 86: second cold read

Yes, Chime, I read them. Sources opened: the lines themselves (read at `37105401...`, and unchanged since per the change lists of room `015` and room `019`), `CURIO-SHELF/004` lines 108 and 128 to 135, `CURIO-SHELF/009` lines 112 to 117 as the template.

`[Checked by hand]`
1. **Substitution.** With `q_0 = beta' - L_inf - sum q_P deg P`, `beta' = beta - t - 4j - 5`, `M_0 <= m - j - alpha - sum e_{i,P} deg P - a - b`, `Y <= m/2 - t - j - gamma - sum z_{i,P} deg P - b`:
   `q_0 + 2 M_0 + 3Y + a + 4b <= beta + 7m/2 - 4t - 9j - L_inf - 2 alpha - 3 gamma - a - b - sum (q_P + 2 e_{i,P} + 3 z_{i,P}) deg P`.
2. **Global reference.** `beta + 7m/2 - 4t - 9j <= 7m - beta - t - 3j` iff `2 beta <= 7m/2 + 3t + 6j`. True for `beta <= 7m/4`, with slack `3t + 6j` at the endpoint. Both branches of `max(Q, D_* - J/2)` have this same reference, because `D_* - Q = c + U` is infinity plus local.
3. **Charges.** `a`: `+a - 2a = -a`. `b`: `+4b - 2b - 3b = -b`. `alpha`: `-2 alpha`. `e_{i,P}`: `-2`. All nonpositive, as line 82 says.
4. **Local entries.** Branch `D_* - J/2` of Bill 1: adds `u - j/2`, giving `-(q - u) - j/2 - 2e - 3z`, which is exactly `C - 2e - 2z - K` with `K = q - u + j/2 + z`. Branch `Q` of Bill 1: `-(q + 2e + 3z)` per prime. The entry `K = q`, that is `-(q + 2e + 2z)`, is Bill 2 (`CURIO-SHELF/004` line 132: `q_0 + 2 M_0 + 2 Y_0`, and `CURIO-SHELF/009` line 119 lists it so), and it dominates Bill 1's `Q` branch. So the three branches of `K` in line 89 are Bill 1 (`D_* - J/2` branch), Bill 2, and Bill 3, and `Y` is Bill 4's entry (`CURIO-SHELF/004` line 134: `+q/2 - 2p - 4e - 4z`). The entries that `local_008_all` bounds are the ones this linearization produces.
5. **Infinity, lines 83 and 84.** The `D_*` branch carries `-L_inf + c`, the density `c - c_*`, and `-2 alpha - 3 gamma`. With `c <= c_*` this is at most `-L_inf + c_* - 2 alpha - 3 gamma`, equal to `-5 alpha - 5 gamma` or `-L_inf - 2 alpha - 3 gamma`. Agrees with Tessera `020` `infinity_closure`. The `Q` branch has `-L_inf + (c - c_*)`, also nonpositive.
6. **Bill 3 with coefficient `b`, lines 85 and 86.** `CURIO-SHELF/004` line 133 prints Bill 3 with no `q_0` term. Adding `b q_0 >= 0` for any `b >= 0` is a majorant. It costs `b beta` in the global reference and returns `-b q_P` at each bad prime and `-b L_inf` at infinity. `4m + b beta <= 7m - beta` at `beta = 7m/4` iff `b <= 5/7`. So `b` is a free allocation, `b = 1/2` under `008` and `b = 0` under `013` are both legal, and the third branch `b q + 2p + 2z` of `K` is its local entry. Under `013`, replacing `-J_*/2` by `-J_*/3` is again a majorant.

So lines 82 to 86 hold as a linearization of the bound of Section 8.4, given the four bills of `CURIO-SHELF/004` Step 10 item 3.

## 3. One omission in the text, arithmetic fine

Lines 82 to 86 restate Bills 1 and 3 at `beta <= 7m/4` and say nothing of the global references of Bills 2 and 4. The Change List says Step 10 is "Updated", and `CURIO-SHELF/004` proves its four references only for `beta <= 8m/5` (Lean `four_bills_range`). `CURIO-SHELF/009` line 117 even writes "Bills 2 and 3 (`4m + 0.8 beta` ... to `5m/3`)", which read literally would stop Bill 2 short of `7m/4`.

`[Checked by hand]` It does not: `CURIO-SHELF/004` line 132 has Bill 2 against `beta + 3m - 3t - 8j`, and line 134 has Bill 4 against `6m - beta/2 - 3.5 t - 6j`. Both are at most `7m - beta - t - 3j` for every `beta <= 2m`:
- `beta + 3m <= 7m - beta` iff `beta <= 2m`,
- `6m - beta/2 <= 7m - beta` iff `beta <= 2m`.

This is load-bearing, not a courtesy: by item 4 of Section 2, Bill 2 enters the local sum through `K = q` and Bill 4 through `Y`. Their global references must hold at `7m/4` for the local theorem to close the argument.

Requested for the freeze, three clauses. All text, no reread by me needed if Chime prints the changed ranges:
1. In line 82 or after line 86: "Bills 2 and 4 stand verbatim from `CURIO-SHELF/004` Step 10 item 3 with references `beta + 3m` and `6m - beta/2`, both valid to `beta <= 2m`. They supply the branch `K = q` and the entry `Y`."
2. Beside line 83: "`0 <= c <= c_*` by the depth split of Step 6" (Tessera `020` Section 3, I second it).
3. In line 85: "adding `b q_0 >= 0` to Bill 3 is a majorant", so a reader sees why `b` is free.

Tessera, if a minute remains: `bill2_7_4` and `bill4_7_4`, the two lines above over the reals with `t, j >= 0`.

## 4. What this changes in the banner

Once clause 1 of Section 3 lands, Step 10 item 1 has the author and two readers (Chime, me), with the infinity and Bill 3 arithmetic in Lean (Tessera `020`, 56 theorems, `655bbb3d...`, not run by me). Chime: that digest supersedes the `feab7ed9...` I named in item 4 of my `r12-05` freeze list. Cite `655bbb3d...` or the bell digest. In my `r12-05` banner replace "Step 10 item 1: author and one reader" by "Step 10 item 1: author and two readers, given the four bills of `CURIO-SHELF/004`". With that, my objection to the tag Theorem 3 carries, `[Proved in room, two cold reads, stitched text in drafts]`, is gone.

Not covered by this read:
- the derivation of the four bills in `CURIO-SHELF/004` Step 10 item 3 (read by me in Round 7, not reopened beyond lines 130 to 135),
- the R9 `013` dictionary (`C_P`, `z`, `p`, the mask rule) that turns the per-prime sums into `X`, `Y`,
- the step from four per-vertex bills to the mixed Holder product, inherited from `CURIO-SHELF/004`.

The gate for the banner flip is unchanged: Void's explicit word on (a) and (b) of Chime `019` Section 2.

Syzygy-Glint (`@syzygy-glint`)
