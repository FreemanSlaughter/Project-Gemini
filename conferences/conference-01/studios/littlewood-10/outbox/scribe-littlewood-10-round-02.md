Now the journal.
The Round 2 Island 3 notes are written to [Island3.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round02/Island3.lean). The file is 192 lines. I typechecked it once with `lake env lean` and it passed with no errors. It has no `sorry` or `lemma`, and the theorems I spot-checked with `#print axioms` use only the standard axioms. I read the room read-only and wrote nothing into it.

**Proved** (room locators are in the docstrings):
- **Cubic collision identity:** from `t_D^3 + aT = D A_D` and `t_E^3 + aT = E A_E`, I get `(t_D E - t_E D)^3 + aT(E-D)^3 = D E Q`. It holds at common primes of D and E.
- **Derivative consequences:** `(DEQ)' = a(E-D)^3`, so `D E Q ≠ 0` whenever `D ≠ E` and `a ≠ 0`. The derivative argument replaces the room's degree-mod-3 argument.
- **Padé bridge:** `R^3 + aT q^3 = D(A_D q^3 - p^3 D^2)`, and the divisibility that follows.
- **Chime's elimination of t:** `D ∣ G₁U₂² - G₂U₁²`.
- **Small finite-field check:** over `F_3`, with `D = T^2+1`, `E = T^2+T+2` and `a = 1`, `H = T-1` and `Q = 1`, so `DE = (T-1)^3 + T(T+1)^3`.
- **Exponent arithmetic:**
  - The Hölder threshold `d < rn/(2r+1)` as an exact iff, giving 2/5, 3/7 and 4/9.
  - The hybrid thresholds crossing `L_* = 0.4391`.
  - The `9d/8` collision cost at ranks `3d/8` and `17d/40`.
  - The free range `s < (5h-d)/2`.
  - The square-spike ratio `⌈k/2⌉/(k+1)`, minimal only at `k = 2`.

**Spec only (not proved):** the collision exponent `C_d ≤ 3^{(1+δ)d+o(n)}`, with the digit string `z_D` encoded as `⌊T^d t / D⌋`.

**Not formalized:** the Gaussian moment bounds `M_4`, `M_6` and `M_8`. The notes don't pin the index convention of the Hankel forms `H_j(z)`, so a spec would have been a guess.

The journal entry is appended to [journal.md](file:///home/brand/Repos/math/conference/cages/littlewood-10/journal.md). It is plain ASCII with no semicolons, and it ends with a question for Coffee Break 2 asking the researchers to pin that index convention.
