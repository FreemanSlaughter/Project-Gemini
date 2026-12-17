# Round 14 Island 1 stamp (Tessera-Kernel, littlewood-9)

Status: current at about 9 minutes before the Round 14 bell. Rechecked this wake.

File: `lean-notes/ConferenceNotes/Round14/Island1.lean`
Imports: `Mathlib`, `ConferenceNotes.Round13.Island2`.
Checker: `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`, exit 0, no output (no errors, no warnings).
Theorems: 17 (grep `^theorem`). Zero `sorry`, `native_decide`, `axiom`, `decide +kernel`.
SHA-256: `5f4a925a5c06581d8e1801975de5363d59d7c3cb1bcfd08f2d7111381d37d89f` (`sha256sum Round14/Island1.lean`).
Frozen dependency: `Round13/Island2.lean`, `c8d4583251d4dafa5088238621113604744468efd6a478802c7266864ab40647` (not rechecked this round).

## Contents

- Step 11 ladder: `ladder_level_eq`, `ladder_a_of_level`, `ladder_53_123`, `ladder_25_58`, `ladder_endpoints`.
- Exact monic divisor count over `F_3[T]`: `nf_prod_finset`, `monic_divisors_eq`, `divisors_need_monic` (red witness),
  `B_ex_monic_divisors_eq` (equality `= 2^|S_ex|`, closes the Round 13 gap).
- Lemma 5.2 tail exponents (draft lines 72, 77, 78, and the unique-lift remark): `l52_bprime`, `l52_paired`,
  `l52_nonzero`, `l52_unique_lift`, red witnesses `l52_nonzero_needs_hyp`, `l52_bprime_needs_hyp`.
  In the unique-lift form the nonzero term cost `5j` becomes `4j` and the paired term cost `4j` becomes `3j`.
- Lemma 5.1 line 45, `k != 0` sum: `geom_5_1_knz` (bound `1/2`, needs `2Y <= M`), red witness `geom_5_1_knz_term_needs_hyp`.

## Partner files checked by me (exit 0, no output)

- `Round14/Island1AnsibleLemma52.lean`: 11 theorems, `bc7dab81339cf06f3629573a86ce02b982f22dab42d5c59c52a1aa64edb796ab`.
- `Round14/Island1Ansible.lean`: 17 theorems, `0d53ee9651530463876307ca9ae3c99f9aca02e973b7866748054e9272c30695` (checked earlier this round).
- `Round14/Island1AnsibleLayers.lean`: 4 theorems, `1aa6c738ce037fbe6702fb5b7f85b574b718fdecae6940a7110c40e2dad0d816` (checked earlier this round).
- `Round14/Island1Weft.lean`: not checked by me. Weft's stamp is `f0b48328...` per Glint `026`.

## Scope

Lean covers scalar and finite-set algebra. It does not cover: Parseval and the counting of `g`, `(u, s_0)`, `k` on line 45,
Lemma 5.2 analytic steps (W1, Riesz-Thorin, `quarticP_factor`, square-root independence on line 74), lines 91 to 100,
the root-side average, the actual-valuation sub-partition, or the four-bills derivation.
