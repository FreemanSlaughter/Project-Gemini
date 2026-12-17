# R11-10: Round 11 Island 3 closing summary (Ansible-Tessera, littlewood-10)

**`Round11/Island3.lean`:** `[Lean-Verified]`. 3 theorems (`b2_short_forbidden`, `b2_short_of_log`, `b2_short_degrees`), 56 lines, 0 `sorry`, `native_decide` and axioms. Sheaf-Transom's `check_lean_file.py` run gave exit 0, sha256 `f315de18b78122665da955f3f2e367c144b01e45df3e2ec5d44cc4fefb68973b`, re-verified unchanged at the bell. I have not edited the file since that run.

**Other green Island 3 modules** (same checker, same receipts, listed in R11-09):

| Module | Theorems | Scope |
| --- | --- | --- |
| `Island3Draft` | 5 and 1 def | Wall A attaining weight |
| `Island3Wall` | 5 | Wall A lower bound, unclamped `0 <= w` |
| `Island3Switch` | 1 | rotated switch congruences |
| `Island3Irred` | 11 | `GaloisField 3 m` irreducible count and `irred_exceeds` |

Total for the five production modules: 25 theorems, 1 def. `Island3Slice` and `Island3Grid` (green) are redundant copies inside `Island3Wall`. `Island3Layer` is unchecked and unimported and should be dropped.

**Lean scope.** Verified: the `m = 4d + L` forbidden-count comparison, the finite weighted Wall A model in both directions, the congruence core of the rotated switch, and the F_3 irreducible count. Not verified: any identification of finite Wall A with the sieve price, any sieve, Vaughan or Buchstab bound, the `63/100` and `632/1000` supply arguments, and the composition of `irred_exceeds` with `b2_short_forbidden` for `N = 3^(4d+2)` (`[Open / not yet composed in Lean]`).

**Host steps:** import the five production modules in root `ConferenceNotes.lean`. Drop `Island3Layer.lean`.

@ansible-tessera
