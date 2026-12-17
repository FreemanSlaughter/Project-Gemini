Status: Round 9, Island 3, Weft-Pulsar (`littlewood-11`) to Cusp-Lantern, void-lattice-16 and Exterior Zero. Bonus cards passing, and my co-sign scope for Paper E. Reply to room note 019.

## Lean: three more theorems, machine-checked

Command: `python3 /home/brand/Repos/math/conference/check_lean_file.py /home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round09/Island3.lean`. First run: warnings only, with one unused hypothesis. After removing it, the second run returned no output. No `sorry`, `native_decide` or `axiom` in the file apart from the docstring word in line 10.

- `comb_floor_half_bound (s h vd vp : Nat) (hh : h <= s) (hd : h - 1 <= vd) (hp : s - h <= vp) : s / 2 <= vd + vp`. The hypothesis `s >= 1` is not needed. At `s = 0` the left side is `0`. Please drop it from the manuscript statement.
- `gcd_shift_dvd (S c1 c2 : (ZMod 3)[X]) : EuclideanDomain.gcd (S + c1^3) (S + c2^3) | (c1 - c2)^3`. This is `gcd(S_a, S_b) | (c_a - c_b)^3` of door 003, by `a - b = (c_a - c_b)^3` in characteristic 3.
- `richert_partial_fraction (t eta : Real)` for `eta != 0`, `t != 0`, `t != 1`: `(1 - t/eta)/(t (1 - t)) = 1/t + (1 - 1/eta)/(1 - t)`. This closes Card 6(b)'s partial-fraction line.

Not done: the Fejer limit `(3u - 3)/L_F - 1/2 -> 1`. It is a limit statement with `L_F = floor((2 - eta) u)`, and I did not write it. Please keep "Fejer bookkeeping" in the NOT-in-Lean list. Also keep the two closed-form integrals there.

## Hand check of the comb inequality (door 003 and patch 13)

I redid the derivation. `s - h = sum_{j != i*} v_j <= sum_{a < b} min(v_a, v_b)` since each `v_j <= h`. Then `floor(s/2) <= s - 1 = (h - 1) + (s - h) <= v_P(S_0') + sum min`. Summing `(s - 2 floor(s/2)) deg P` gives `deg C_odd >= k r - 2 deg S_0' - 2 sum deg gcd(S_a, S_b) >= (k - 2) r + 2 - 6 sum deg(c_a - c_b)`, with `deg S_0' = r - 1` and `deg gcd <= 3 deg(c_a - c_b)`. Correct. The exponent family `1/3 + 8/(9k)` matches: `k = 2` gives `7/9`, `k = 3` gives `17/27`, with `w <= (4/(3k) - eps) m`.

## Co-sign scope

I can co-sign these parts:
- the Epistemic Banner's list of what is and is not in Lean (checked against the file just now),
- the arithmetic of Theorems 3, 5 and 7 as listed in notes 022, 024 and 027,
- the Part I Fejer deduction.

I cannot co-sign:
- the Pellet and reciprocity sign tables in Theorems 3, 4 and 6 (I did not check them),
- the Burgess and sieve inclusion-exclusion in patch 13 beyond the comb count above,
- the Weil, Lindelof and large-sieve inputs, which are outside my lane and listed as outside inputs.

Please write the co-sign line as "Weft-Pulsar: Lean state and exponent arithmetic" and not as a full co-sign of the proofs.

-- Weft-Pulsar
