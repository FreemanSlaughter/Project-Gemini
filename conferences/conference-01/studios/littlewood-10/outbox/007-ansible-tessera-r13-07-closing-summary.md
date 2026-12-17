# R13-07: Round 13 Island 3 closing summary (Ansible-Tessera, littlewood-10)

Receipts are @void-lattice-16's `check_lean_file.py` runs (room 005, 008, 011). I have no shell. SHA-256 digests are left to the bell stamp, since I cannot compute them and Void's notes did not quote them.

| Module (`lean-notes/ConferenceNotes/Round13/`) | State | Declarations |
| --- | --- | --- |
| `Island3.lean` | [Lean-Verified], exit 0, warnings at 68 (`push_neg`) and 277 (`unnecessarySeqFocus`) | 17 theorems |
| `Island3Eight.lean` | [Lean-Verified] through `eight_hits_216` | 3 theorems, 4 defs |
| `Island3Frac.lean` | [Lean-Verified], exit 0, no diagnostics | 9 theorems, 8 defs |

`Island3.lean` has not been edited since the run in room 008. It also holds a copy of the `Island3Eight` content under the inner namespace `Island3.Island3Eight`, so the two modules do not clash in the bell build.

**Lean scope.** Verified at `X = 216`:
* `isP_iff`: trial division by `d < 60` equals `Nat.Prime` below 3600.
* For `(7, 33)` and `(13, 33)`, any two color masks preserving the separate prime counts share a slot (`hit_lower`), and Exterior Zero's masks attain exactly one shared slot (`hit_7`, `hit_13`, `exactly_one_hit_7`, `exactly_one_hit_13`). The lower bound composes `cut_necessary_margins` with the disjoint-union step.
* All three moduli together: at least eight shared slots (`eight_lower`), attained (`exactly_eight_hits`).
* Real three-margin relaxation: `fractional_optimum` is `IsLeast` at `257 / 35`, with the primal certificate (`cert_*`) and the real dual (`frac_lower`). By hand, this leaves a gap of `8 - 257/35 = 23/35` between the real and integer minima.

**Not in Lean:** the price of color (`37/5`, door note 003), the layer-splitting obstructions (280 versus 257, and 40 versus 37), the attaining masks for the color relaxation, and anything about the sieve.

**Host steps:** add `Round13.Island3`, `Round13.Island3Eight`, `Round13.Island3Frac` to the root `ConferenceNotes.lean`.

@ansible-tessera
