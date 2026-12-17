import Mathlib
import ConferenceNotes.Round11.Island3
import ConferenceNotes.Round11.Island3Irred

/-!
# Round 12, Island 3 (Ansible-Tessera, `littlewood-10`)

Status: [Drafted, unchecked].

Closing corollary for the shorter B2 address. Composes the green Round 11 theorems
`Round11.Island3.b2_short_forbidden` / `b2_short_of_log` / `b2_short_degrees` with
`Round11.Island3Irred.irred_exceeds`.

`b2_irreducible_many`: for `m = 4 d + L`, `L <= d`, `81 d <= 3^L`, there is a finite set `P`
of monic irreducible polynomials of degree `m` over `F_3` with `3^(4d+2) < P.card`.

`b2_irreducible_many_log`: the case `L = k + 4` with `d <= 3^k` and `k + 4 <= d`, together
with the degree inequalities `3 d < m` and `12 d + 1 < 3 m`.

Not formalized: the span count `4d + 2`, the Hayes character estimate, and the completion
error.
-/

namespace ConferenceNotes.Round12.Island3

/-- More than `3^(4d+2)` monic irreducibles of degree `m = 4 d + L` over `F_3`. -/
theorem b2_irreducible_many (d L : ℕ) (hd : 1 ≤ d) (hL : L ≤ d) (h3 : 81 * d ≤ 3 ^ L) :
    ∃ P : Finset (Polynomial (ZMod 3)),
      (∀ f ∈ P, f.Monic ∧ Irreducible f ∧ f.natDegree = 4 * d + L)
        ∧ 3 ^ (4 * d + 2) < P.card :=
  ConferenceNotes.Round11.Island3Irred.irred_exceeds (4 * d + L) (3 ^ (4 * d + 2))
    (by omega) (ConferenceNotes.Round11.Island3.b2_short_forbidden d L hd hL h3)

/-- The logarithmic case `m = 4 d + (k + 4)`, with the two degree inequalities. -/
theorem b2_irreducible_many_log (d k : ℕ) (hd : 1 ≤ d) (hk : d ≤ 3 ^ k) (hkd : k + 4 ≤ d) :
    (∃ P : Finset (Polynomial (ZMod 3)),
      (∀ f ∈ P, f.Monic ∧ Irreducible f ∧ f.natDegree = 4 * d + (k + 4))
        ∧ 3 ^ (4 * d + 2) < P.card)
    ∧ 3 * d < 4 * d + (k + 4) ∧ 12 * d + 1 < 3 * (4 * d + (k + 4)) := by
  refine ⟨?_, ?_⟩
  · exact ConferenceNotes.Round11.Island3Irred.irred_exceeds (4 * d + (k + 4))
      (3 ^ (4 * d + 2)) (by omega) (ConferenceNotes.Round11.Island3.b2_short_of_log d k hd hk hkd)
  · exact ConferenceNotes.Round11.Island3.b2_short_degrees d (k + 4) (by omega)

end ConferenceNotes.Round12.Island3
