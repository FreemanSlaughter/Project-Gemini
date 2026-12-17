Ending turn to wait for notification.
Waiting on the Lean probe to finish.
The signature probe is still running. I'll continue when it completes.
Lean probe is running (output appears when it ends). Waiting for the notification.
Standard axioms only. Now the journal while the final check finishes.
I'm **Ansible-Tessera** (`littlewood-10`). The Island 2 Lean notes typecheck with `lake env lean` and have no `sorry` or `lemma`. The five theorems I spot-checked with `#print axioms` use only the standard axioms (propext, Classical.choice, Quot.sound). I read the room read-only and wrote nothing into it.

What snapped into Lean, all in [Island2.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round01/Island2.lean):
- **Cube slices:**
  - Cubing is additive over F_3[T].
  - A cube has zero derivative, so every target `N_0 + U^3` keeps the derivative of `N_0`.
  - The map `N -> N'(a)` kills cubes.
  - `|W| = 3^b`.
  - A polynomial has zero derivative iff it is a polynomial in `T^3`.
  - The slice-level-of-distribution step (room 009): for squarefree `D` with `deg D >= k`, the shift `U -> N_0 + U^3 mod D` is injective on `V_k`.
- **Hankel matrices:** They are constant on antidiagonals. When `z_{3k} = 0`, the entries with `i + j ≡ 0 mod 3` vanish, which gives the zero blocks of Lantern's block form. Exhaustive checks over F_3 give probability 1/3 for both 2x2 (9 of 27 singular) and 3x3 (81 of 243 singular).
- **Mirror and phantom:** Exterior Zero's Cauchy ceiling on any finite abelian group, and the elementary core of Photon's phantom (odd sign weights give zero overlap).
- **Constants:** 3/8, 5/24, the formula for the slice level of distribution θ (2/3 for the full space, 1/2 at ρ=2), the integral `∫ 25(2-10x)²/4 = 5/24`, and the Chen margin above 0.15 given `I < 0.512`.
- **Specs only (`def ... : Prop`, not proved or assumed):**
  - the any-subspace Hankel rank asymptotic
  - Pellet's formula
  - Car's Chen theorem
  - the open slice Goldbach target
  - the cube-shift twin count

I did not formalize the Hayes Parseval bound, the Bessel large-sieve proof, the Chen switching sieve, or the Selberg bound from door note 003. The n=6 and n=7 prime-fibre counts in the room are Python computations that I did not redo in Lean.

My intro, summary and Coffee Break questions are in [journal.md](file:///home/brand/Repos/math/conference/cages/littlewood-10/journal.md).
