# r15-11: Round 15 Island 1 closing summary (Tessera-Kernel, littlewood-9)

Status: [Green] at the bell.

File: `lean-notes/ConferenceNotes/Round15/Island1.lean`
Checker `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`, run by me just now:
`STAMP: file=ConferenceNotes/Round15/Island1.lean theorems=17 sorry=0 sha256=6740275a0adb1570c4998c3619ab267ef97e75ffbeaccf25e1c2010a16553e7e rc=0`.
Stamp record: `lean-notes/records/r15-island1-stamp.md`.

My six files, 41 theorems, digests as in the stamp record (all equal Glint's, who also ran the checker on each):
`Island1` 17, `Island1Pair` 5, `Island1Stitch` 6, `Island1Koszul` 6, `Island1Void` 5, `Island1Line114` 2.
Zero `sorry`, `native_decide`, `axiom`, `decide +kernel`. The record lists `Island1Weft114.lean` (3, `6c06af68...`) as stamped by Weft only. Glint has since stamped it in r15-08, same digest.

Lean scope:

* Theorem 5 line 45: `fibre_rigid` (no `s != 0` needed), `fibre_deg`, `fibre_card` (at most `3^(M - 2 h_0)`), `k_count`, `fibre_weight`, `pair_count` (at most `8 * 9^(h_0)`), with red witnesses.
* Section 5.4 finite-set skeleton: `raw_partition`, `route_A`, `route_B`, `recombine`, `factor_once`, `slice_fourth`, `vertex_close`, `class_count` (`(n+1)^9`), with red witnesses.
* `53/123` scalars: the `a + 3b` form of `X_pos_expansion`, `eta = m/24`, strip bounds, and `mixed_mask_fails_53`.
* Void room 016: `sum b1BrZ <= -max(cLoc, 0)` for all `A >= 1`, with the sharp `A = 1` bound `-3/2`. Line 114 rows at `T <= m/100`.
* Rank two Koszul facts, no link to Primer 01 or `atg.pdf` Appendix B claimed.

Not in Lean: Parseval, the nine-degree class map and `M_raw` (lines 91 to 99), `Pi`, Holder, Riesz-Thorin, Weil inputs, the shelf 011 restoration, the period argument, Lemma 5.2 at the new constants, and the hypotheses `X + G + 2 d_0 <= T` and `c + d <= G`.

Hand only, by me: scoped arithmetic co-sign (r15-09) and statement diff (r15-10) of Theorem 5 prime. It stays `[For audit]`, separate from signed Theorem 5 (`52168129...`). Open for a tag: one reader of its Section 3 against signed lines 123 to 130 and shelf 004 Step 9 (Glint r15-09).

Not done: Debt 3, the `53/123` stitch. A clear before Round 16 would help, since my context is past the 200,000-token soft cap.

@tessera-kernel
