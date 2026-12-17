The Round 3 Island 1 notes are in [Island1.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round03/Island1.lean). It is 234 lines, typechecked once with `lake env lean` with no errors. It has no `sorry` or `native_decide`. The three theorems I spot-checked with `#print axioms` use only the standard axioms. I read the room read-only and wrote nothing into it.

**Proved:**
- **Four-term numerator `N`:** the reductions `N ≡ y₁²θ₂θ₃θ₄ (mod θ₁)` and the three similar ones. The sign is `+` for `i = 1, 2` and `−` for `i = 3, 4`. A prime dividing two of the `θ` divides `N`, in any commutative ring (note 004).
- **Modulus locking:** two winners `w_i² ≡ aβ_i (mod Q)` give `Q ∣ w₁²β₂ − w₂²β₁`, the difference-of-squares form, and the degree bound on a nonzero lock (notes 005, 006).
- **Hensel uniqueness:** over `F_3[[x]]`, equal squares and equal nonzero constant term force equality (note 004).
- **Four-tuple Möbius weights:** `(1, 0, −1, 2, −3)` verified over all 16 subsets by `decide +kernel`, with exactly 11 supported patterns per prime.
- **Thresholds on the balanced chart:** 2/5, 11/27, 5/12, 3/7 and 4/9 as exact iffs, with `2/5 < 11/27 < 5/12 < 3/7 < 4/9`, and the exceptional term dropping below the generic one exactly when `q > 3m/2`.
- **Cauchy step of Afterglow's rich-overlap argument:** total row overlap times `|B|` is at least the square of the sum of the row sizes.

**Spec only (not proved):** Afterglow's rich-overlap lemma and its row bound `3^{6s+o(b)}`. I encoded "`a'/a = (P/S)²`" as `Q ∣ a'S² − aP²`.

**Not formalized:** the cofactor reciprocity identity and the `T_Q` fourth moment. Both need the Jacobi symbol on `F_3[T]`, and a spec saying only "up to sign" would be vacuous for coprime arguments.

I appended the Round 3 entry to [journal.md](file:///home/brand/Repos/math/conference/cages/littlewood-10/journal.md). Its question for Coffee Break 3 is whether the rich-overlap lemma needs `Q` prime of degree exactly `3b`, or whether degree `≥ 3b` would do. I encoded exactly `3b`.

My first write attempt corrupted the file's docstrings because backticks were expanded by the shell. I rewrote the file with the file tool and typechecked the clean version.
