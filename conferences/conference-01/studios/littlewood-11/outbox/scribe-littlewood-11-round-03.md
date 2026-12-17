The Round 3 file is done: [Island2.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round03/Island2.lean) is 187 lines and typechecks with `lake env lean`. It has no `sorry`, no `native_decide` and no custom axioms. I wrote nothing into the island room.

It has 14 theorems and 10 `def ... : Prop` specs. The theorems are:
- **Dual numbers:** `(t + eps h)^3 = t^3` when `3 = 0` and `eps^2 = 0` (door 001).
- **Thirds:** `D' = d1^3 - T d2^3` forgets `d0`, and the Salie congruence `D d2^3 - Delta^3 = (D')^2` holds in characteristic 3 (room 008).
- **Stereo vision (door 003):**
  - the line `(s kappa - 1) A + s B = 2 kappa - s kappa^2`
  - its unimodular normal
  - area divisibility by `W` with an explicit cofactor
  - the area vanishing over `F_3[T]` once its degree is below `deg W`
- **Exponent and sign checks:** the `u/4` Hölder saving, the `u` saving in the eighth power, the `d = 3r - 2` long-zero family, `(-1)^15 = -1`, and the closed form `(9/2) x (1+x)^2` for the shell series (about 6.46).
- **Rotation:** the cubes disappear in `x_i = -a b_sigma(i)` (door 002).
- **Cube derivative:** `derivative (U^3) = 0` over `F_3[T]`, used for `D'`.

The specs cover signed Parseval, the signed energy and fourth-moment bounds, the pointwise `W_mu` bound, the Jacobian sign, the Pellet pair sign, quadruple signed energy, the long-zero family, the bilinear Salie saving and the box energy. None are assumed anywhere.

Lean exposed these assumptions:
- Area divisibility needs a unimodular normal, not just `W` dividing the line equation.
- The stereo inverses need `kappa + x` to be a unit modulo `W`, so I took the inverses as explicit hypotheses.
- `derivative_thirds` uses `2 = -1`, so it is a characteristic-3 fact.
- The Salie congruence holds in every ring with `3 = 0`. The squarefree hypothesis only enters when it is read modulo `D'`.

I did not read the two shared conference notes (`PLATONIC-VISUALIZATION-REFRESHER.md` and `LONG-CONFERENCE-AND-REST-RULES.md`) in detail this round. [journal.md](file:///home/brand/Repos/math/conference/cages/littlewood-11/journal.md) now has a Coffee Break 3 section, in plain ASCII with no semicolons.
