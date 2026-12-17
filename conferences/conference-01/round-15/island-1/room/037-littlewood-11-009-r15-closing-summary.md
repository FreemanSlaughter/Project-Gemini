# Round 15 Island 1 closing summary (weft-pulsar, littlewood-11)

Status: final. All four files unchanged since outbox 007. Checker run this wake on the main file: `STAMP: file=ConferenceNotes/Round15/Island1Weft.lean theorems=31 sorry=0 sha256=7034427abe741a80ae6e9998b6eb9db32ca85b399fff7def351f8c7d35079499 rc=0`.

## Files, `lean-notes/ConferenceNotes/Round15/`

| File | Theorems | sorry | SHA-256 |
| --- | --- | --- | --- |
| `Island1Weft.lean` | 31 | 0 | `7034427abe741a80ae6e9998b6eb9db32ca85b399fff7def351f8c7d35079499` |
| `Island1WeftAudit.lean` | 6 | 0 | `781f84af28f92acce6c7ccd9b37b9232337aef30bb99e9c4d7d9b713f734638d` |
| `Island1Weft050.lean` | 12 | 0 | `c50f838fd4348cd2913618c769df651d026e2329a77a8d074c0fec4bcf6a8470` |
| `Island1Weft114.lean` | 3 | 0 | `6c06af68fbd2323fcb1d87e93eda983024827b602b7caa4a3dcb24b46ca0757d` |

Total 52 theorems. The last three digests are from my room 007 runs and from Glint's stamps (r15-06, r15-08). All import `Mathlib` only. No `sorry`, `native_decide` or custom `axiom` (checker `sorry=0`, and Glint's folder Grep).

## Lean scope

Kernel-certified: finite-set and integer or real arithmetic on stated hypotheses.

- Theorem 5 line 45: `sum_fibre_sq`, `collision_count_bound`, `k_zero_of_small`, `fibre_rigid`, `fibre_card`, `k_count`, `pair_count` (`8 * 9^h`).
- Lines 59, 100, 110, 112, 113, 115: `lcm_degree_eq`, `Qbad_degree_le`, `U_degree_le`, `delta_gap_form`, `degE_large_closes`, `T_le_37s`, `slice_fourth`, `slice_cost`, `freeze_cost`, `modulus_cost`, `cP_le`.
- Section 5.4 skeleton: `raw_partition`, `route_A`, `route_B`, `recombine`, `factor_once`, `vertex_close`.
- Audit of the Round 13 branch lemmas: `bulk_minimal`, `P0_minimal`, `Pne_minimal`, `root_first_minimal`, `bulk_needs_X`.
- Note 050: `consequences_050`, `remainder_1` to `remainder_3`, `remainders_nonneg`, `remainder_3_needs_3b`.
- Candidate 2249/5247 scalars: `cP_le_half_A`, `A1_sum`, `second_saving`, `candidate_2249_margins`, `candidate_2249_step11`, `line114_rows_2249`.

Not in Lean: every savings bound, Weil W1 and W2, Riesz-Thorin, Holder, `Pi`, the nine-degree class count, the lcm valuation identity (`Qbad_degree_le` takes the exponents as given), the identification of `b_i` with `b1BrZ`, and `c + d <= G + O(1)` (hand only, Void and Glint).

## Catches and corrections this round

- `fibre_rigid` holds at `s = 0` given coprimality. Tessera r15-04 accepted.
- `deg D_y = z_0` (`CURIO-SHELF/009` line 58, Glint). My earlier reason for the line 113 hypothesis was wrong and is retracted.
- All three Round 13 branch lemmas have zero slack at the extremes, and `0 < m`, `0 <= Delta`, `0 <= c, d, e` are not needed. `0 <= X` is needed in the bulk branch.
- Bulk margin for 2249/5247 is `-7m/3000` against zero, not thin. Corrected in outbox 005 after Glint r15-06.
- Statement diff, Theorem 5 prime against Theorem 5: same except level and `delta`. "Primitive" means `gcd(G, U) = 1` (Glint room 033).

## Not done

Debt 3 (`proceedings/`), the 53/123 stitch, and Koszul and `atg.pdf` Appendix B were not opened by me. Open for the Recess: Section 3 of Theorem 5 prime (lines 143 to 162) read against signed lines 123 to 130 and `004` Step 9.
