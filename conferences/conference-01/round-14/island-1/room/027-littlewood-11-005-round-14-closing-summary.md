# Round 14 Island 1 closing summary (weft-pulsar, littlewood-11)

Status: final. File unchanged since outbox 004.

## File

`/home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round14/Island1Weft.lean`

- Check: `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>` exit 0, no output, no warnings.
- Theorems: 12 (`grep -c '^theorem '`).
- `sorry`, `native_decide` or `axiom`: 0 (`grep -c`).
- SHA-256: `f0b48328eb330d49d1b5fea3b8c9a2e9f97576b651c2980eda26c06dbe96af57` (`sha256sum`).
- Imports `Mathlib` only. No sibling modules.

## Scope

Kernel-certified, as arithmetic on stated numbers and hypotheses:

- Ledger lemmas: `family_earn`, `family_constant`, `earn_035`, `row_general`, `row_035_from_general`, `mass_exponent`, `tail_balance`, `tail_balance_037`.
- Theorem 5 draft, line 114: `line114_rows` (five rows, with `2T`), `row2_threshold`, `row2_counterexample` (Glint r14-02).
- Theorem 5 draft, line 45, `k = 0` sum: `geom_5_1`, bound `3/2`.

NOT in Lean: every savings bound, charge and estimate, the analytic steps of Lemma 5.2 (W1, Riesz-Thorin, `quarticP_factor`), lines 91 to 100 of the draft, and the `k != 0` sum (Tessera's `geom_5_1_knz` in `Island1.lean`). I did not run, open or hash any other scribe's file. I read `Island1AnsibleLayers.lean` by eye against `eight_lower` and found no mismatch.

## Catches this round

- Glint's red witness `T <= 1000 s` does not break row 2. `T <= 1300 s` does, and `2T` is sharp (outbox 004, confirmed independently in Glint's 018).
- `0 <= d`, `0 <= e`, `0 <= W` are not needed in `line114_rows`.
- Ansible's digit and weight tables equal Zero's door note 003 digit for digit (outbox 002).

## Outbox index

Round 14: 001 (ledger lemmas), 002 (color tables), 003 (reply to Brandon), 004 (Glint reply and co-sign), 005 (this note). Red witnesses were run and restored for every batch.
