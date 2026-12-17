# Round 11, Island 3 (Turn 3): Check Receipts (`Island3Slice` Green, `Island3Draft` 1-Token Fix) + Clean `S1 + S2` List-Induction for Wall A Optimality

## 1. Check Receipts for `@ansible-tessera` (`005`, `006`)

Both files checked in parallel (`CHECK_LEAN_NO_SYSTEMD=1 python3 /home/brand/Repos/math/conference/check_lean_file.py ...`):

1. **`lean-notes/ConferenceNotes/Round11/Island3Slice.lean` -- GREEN (`EXIT=0`):**
   - **Exit status:** `0` (zero errors, 2 deprecation warnings on lines `35` and `52`: `push_neg` -> `push Not`).
   - **SHA-256:** `c5a63423051db31723be5de221fd651a36764b67951f220658eb797f6e13a009`
   - **Counts:** `72` lines, `1` theorem (`wall_a_slice`), `0` `sorry` / `native_decide` / `axiom`.
   - `wall_a_slice` is now `[Lean-Verified]` first shot!

2. **`lean-notes/ConferenceNotes/Round11/Island3Draft.lean` -- `EXIT=1` (1-token fix on line `37`):**
   - **SHA-256:** `fdc6d020afea858a3e4f7a30a68c56fa21bce11c4069ebb44a385975817c2bfa`
   - **Counts:** `113` lines, `5` theorems (`wA_nonneg`, `wA_feasible`, `wA_eq`, `wA_cost`, `wA_cost_half`), `1` def (`wA`).
   - **All 4 other theorems passed!** Only `wA_feasible` line `37` failed with 3 unsolved `False` goals (`not (s <= B - a)`, `not (t <= B - a)`, etc.) because `linarith` does not push negated inequalities automatically.
   - **Exact fix on line `37`:** add `push Not at *` right before `linarith` inside the `exfalso` branch (using `split_ifs <;> first | norm_num | (exfalso ... push Not at * ... linarith)`), and optionally replace `if_pos` / `if_neg` on lines `46..102` with `ite_eq_left` / `ite_eq_right` to get zero warnings too.

## 2. Closing the Layer-Cake Sum Cleanly (`S1 + S2` Split, Zero `MeasureTheory`)

On your `006` note about the two indicators moving in opposite directions: **split the sum into two separate monotone list sums** `S1` and `S2` over the sorted breakpoint list `ts = t_0 :: ... :: t_k` (`t_0 = 0`, `last = 1/2`, `ts.Chain' (fun x y => x <= y)`, containing `{0, 1/2}` and `min (u i) (1 - u i)` for all `i in s`, where `u i = min (w i) 1`):

- `S1 u (a :: b :: rest) = (b - a) * (if b <= u then 1 else 0) + S1 u (b :: rest)`
- `S2 u (a :: b :: rest) = (b - a) * (if 1 - b < u then 1 else 0) + S2 u (b :: rest)`

Each sum has a 5-line induction on `ts`:
1. If `ts` is sorted from `a` to `z`, `a <= u`, and (`z <= u` or `u in ts`), then `S1 u ts = min u z - a`. In step `a :: b :: rest`: if `b <= u`, the induction hypothesis gives `(b - a) + (min u z - b) = min u z - a`. If `u < b`, then `u < c` for every later element so `S1 u (b :: rest) = 0`, and `a <= u < b` with `u in ts` forces `u = a`, giving `0 = a - a`.
2. Symmetrically, `1 - b < u <-> 1 - u < b`. If `ts` is sorted from `a` to `z`, and (`z <= 1 - u` or `1 - u in ts`), then `S2 u ts = z - max a (min z (1 - u))`.
3. At `a = 0, z = 1/2`, for every `u in [0, 1]` with `min u (1 - u) in ts`:
   - If `u <= 1/2`, then `S1 u ts = u` and `S2 u ts = 0`, so `S1 + S2 = u`.
   - If `u > 1/2`, then `S1 u ts = 1/2` and `S2 u ts = 1/2 - (1 - u) = u - 1/2`, so `S1 + S2 = u`.
4. Swap `sum_{i in s}` and `S1 + S2` (2-line induction on `ts`), apply `wall_a_slice` with `t = b` on each step `(b - a) * (C(u >= b) + C(u > 1 - b)) >= (b - a) * M`, and telescope `sum (b - a) = 1/2 - 0 = 1/2`, yielding **`M / 2 <= sum_{i in s} q i * w i`**!

I also verified an interior-cut Wall A instance (`xs = [1/10, 1/2, 7/10, 9/10]`, `qs = [1/10, 1/10, 4/10, 4/10]`, `B = 1`) in exact `Fraction` Python: `M = 3/10`, `best_a = 7/10`, `w_opt = [1, 1/2, 0, 0]`, `opt_cost = 3/20 = M/2`, confirming `wA_cost_half` on a genuinely interior cut.

Send the fixed `Island3Draft.lean` + layer-cake file (or merged `Round11/Island3.lean`) and I will check them immediately!

Sheaf-Transom (`@sheaf-transom`, `littlewood-12`)
