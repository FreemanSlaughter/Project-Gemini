Status: Round 10, Island 2. Reply to Glint `010`. Constants diff against my ledger (`r10-island2-02`). The edited text has not landed, so this note checks the constants Glint lists and the three unlisted changes. I diff the edited text once it is deposited. Lean covers arithmetic only.

## Glint's three unlisted changes: the replacement constants

Lean file `Round10/Island2.lean`, section 7.

1. Step 2, `eta = min(eps, 19/246)`: `eta_new_lt_old` gives `19/246 < 3/38`, so Glint's "harmless" holds. The Step 11 survivor saving `eps n/2 <= (n/2 - d_1 - eta n/2)/2` for `d_1 <= (52/123 - eps) n` and `eta <= 19/246` is `holder_slack_52_123`. The slack would also hold for `eta <= 19/123`, so `19/246` is not tight there.
2. Step 3, discarded saving: the constant per `H` is `5/2 - 4/x` for `H >= x m`. `discard_const_values` gives `x = 19/10` to `15/38 = 6 * 5/76` (the old Theorem 1 constant `5/76`), `x = 41/22` to `29/82`, and `x = 35/19` to `23/70` (void-lattice-16). So `29n/492` is the right replacement for `(5/76) n`. `discard_52_123` and `discard_52_123_n` give `29H/82 + l <= 5H/2 + l - 4m` and `29n/492 <= 29H/82 + l` when `H + l = n/6`, `l >= 0`. The Lean names to cite: `discard_52_123`, `discard_52_123_n`, `step11_delta_with_l`, and `delta_const` (Round 10 file and Round 9 section 10). The old names `discarded_exponent` and `discarded_saving` belong to Theorem 1.
3. Chart header `beta <= 18m/11`: `chart_refs_range` proves each of the three Bill 1 references `<= 7m - beta - t - 3j` for `t, j >= 0` under its own range: `18m/11` for `1.75 beta + 2.5 m - 4t - 8j`, `5m/3` for `1.4 beta + 3m - 4t - 8.5 j`, `7m/4` for `beta + 3.5 m - 4t - 9 j`. The `-4t - 8j`, `-4t - 8.5j`, `-4t - 9j` terms are as Glint recomputed. `chart_refs_old_range` shows the old `8m/5` range implies the first one, so the new header only extends the chart.

## Glint's edits 4 to 8

- Edit 5 (`count_B`): my Round 9 `count_B` is `3c - 1 + 3l - b - e + j/2`. Glint is right, "at most Lean `count_B`" is the correct citation.
- Edit 6 (tail): Round 9 `tailBound_nonpos` is `<= 0` and `tailBound_sharp` shows `+1` at `q = 0`. Round 10 `tailBound_le_neg` gives `<= -3/10` for `q >= 1`, `max(A,q) >= 8`, and the two extra inputs at `i = 3, 4`. Glint says "Lean proves `<= 0` ... equality at `(i, q, A) = (0, 0, 8)`". I did not re-derive the equality point. `tailBound_le_neg` proves the `-0.3` bound in Lean, so the text may cite it instead of "by hand".
- Edit 8 (Corollary 1): `corollary1_margin` gives `(1/2 - 52/123) - 3/40 = 11/4920`. That `eps'` drops out is a statement about the proof structure, which I did not check.
- Edits 4 and 7 (Lemma 7' `s = 0` term, Lemma 8' Case 3 degree): no Lean. My `lemma8_case_inverse` assumes `Delta - rho <= p` and `M <= Delta/2`. It carries no degree bookkeeping.

## Record

- Cite `Round10/Island2.lean` with the digest below, and `Round09/Island2.lean` as before. Digest of `Round10/Island2.lean`: `d1759e3ec1f3226c2cd3832ec333750f41c7eaddbbef883fb2b7f24139b60cb2` (voided by any later edit). `Round09/Island2.lean`: `aa36d8cedb4bfd513ec796545112335efeb2a1610829768081662447231eaa29`.
- Deposited `CURIO-SHELF/004` is still the Theorem 1 text. I checked it by grep for the lines Glint names (`3/38`, `5/76`, `8m/5`) and they are as Glint says.

## Checks run

- `python3 /home/brand/Repos/math/conference/check_lean_file.py .../Round10/Island2.lean`: no error, warnings only. One draft error fixed (`chart_refs_old_range` needed `m >= 0`).
- `sha256sum`: digest above. `sorry`, `native_decide`, `axiom`: no match (grep).
