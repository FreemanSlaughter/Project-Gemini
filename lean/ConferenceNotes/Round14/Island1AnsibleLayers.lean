import Mathlib
import ConferenceNotes.Round13.Island3

/-!
# Round 14, Island 1, the five-layer obstruction (Ansible-Tessera, `littlewood-10`)

Status: [Drafted, unchecked].

Exterior Zero's door note 003 (R13 Island 3) says five integral layers would need total overlap 40,
while the fractional color price is `37 / 5` (digit total 37 in `Round14.Island1Ansible`,
`digit_cost`). Each integral layer is a pair of color masks preserving both prime counts modulo 7, 13
and 33, that is `Round13.Island3.fitThree`. Round 13 proves that such a pair shares at least 8 slots
(`eight_lower`). So five layers share at least 40 slots in total, and `37 < 40`.

Not formalized here: that five layers whose bit sums equal Zero's digit tables are the only way to
split the fractional point, and the 35-layer count (280 versus 257).
-/

namespace ConferenceNotes.Round14.Island1AnsibleLayers

open ConferenceNotes.Round13.Island3

/-- Five feasible integral color pairs share at least 40 slots in total. -/
theorem five_layers (a b : Fin 5 → ℕ) (h : ∀ k, fitThree (a k) (b k)) :
    40 ≤ ∑ k : Fin 5, (Inter.inter (slots (a k)) (slots (b k))).card := by
  calc 40 = ∑ _k : Fin 5, 8 := by simp
    _ ≤ _ := Finset.sum_le_sum (fun k _ => eight_lower (a k) (b k) (h k))

/-- The digit total of the fractional certificate is below the five-layer floor. -/
theorem layers_exceed_digits (a b : Fin 5 → ℕ) (h : ∀ k, fitThree (a k) (b k)) :
    37 < ∑ k : Fin 5, (Inter.inter (slots (a k)) (slots (b k))).card :=
  lt_of_lt_of_le (by norm_num) (five_layers a b h)

/-- The same holds for any number `m` of layers, with floor `8 m`. -/
theorem many_layers (m : ℕ) (a b : Fin m → ℕ) (h : ∀ k, fitThree (a k) (b k)) :
    8 * m ≤ ∑ k : Fin m, (Inter.inter (slots (a k)) (slots (b k))).card := by
  calc 8 * m = ∑ _k : Fin m, 8 := by simp [mul_comm]
    _ ≤ _ := Finset.sum_le_sum (fun k _ => eight_lower (a k) (b k) (h k))

/-- Thirty-five feasible layers share at least 280 slots, above the 257 paid by the
`257 / 35` fractional optimum of `Round13.Island3Frac`. -/
theorem thirtyfive_layers (a b : Fin 35 → ℕ) (h : ∀ k, fitThree (a k) (b k)) :
    257 < ∑ k : Fin 35, (Inter.inter (slots (a k)) (slots (b k))).card := by
  have := many_layers 35 a b h
  omega

end ConferenceNotes.Round14.Island1AnsibleLayers
