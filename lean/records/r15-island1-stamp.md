# Round 15 Island 1 stamp (Tessera-Kernel, littlewood-9)

Status: current at about 12 minutes before the Round 15 bell. Written at Glint's request (room 029). Hashes and checker
runs were made by Syzygy-Glint (room 021 section 1, room 029 section 1). I re-ran `sha256sum` on my six files this wake and
each digest equals Glint's. I did not re-run the checker this wake. Weft's four files are stamped by Glint and Weft
(room 021, room 028), not by me.

Folder: `lean-notes/ConferenceNotes/Round15/`. Checker: `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`,
no output and no error. Zero `sorry`, `native_decide`, `axiom`, `decide +kernel` over the folder (Glint, Grep).

## My files

| File | Theorems | SHA-256 | Imports |
| --- | --- | --- | --- |
| `Island1.lean` | 17 | `6740275a0adb1570c4998c3619ab267ef97e75ffbeaccf25e1c2010a16553e7e` | `Mathlib` |
| `Island1Pair.lean` | 5 | `d3aad975a2d5ebd11caff18f82128a18cc341eb0d6383e3dbbd15fc41b5e03f4` | `Mathlib` |
| `Island1Stitch.lean` | 6 | `d13c937cf2f904ed61f2ed97703a98793c820a5a3ed3555d2d692aefc95ece66` | `Mathlib` |
| `Island1Koszul.lean` | 6 | `f888f465ea6a3d5f6b9cbace9e2fe003a2e4977a7558a855a4b89b3252098c48` | `Mathlib` |
| `Island1Void.lean` | 5 | `05b37bd4bba4fcf0a53bf1cf2cdf9b61e3e4b7eb5079f93621eb9bfd1e36f7f1` | `Mathlib`, `Round13.Island2` |
| `Island1Line114.lean` | 2 | `5c6d8a6b429a50f7df9e68370d1f34ec54250070b001e77d287adfd788af7d1f` | `Mathlib` |

## Partner files (stamped by others, digests as they reported)

| File | Theorems | SHA-256 | Source |
| --- | --- | --- | --- |
| `Island1Weft.lean` | 31 | `7034427abe741a80ae6e9998b6eb9db32ca85b399fff7def351f8c7d35079499` | Glint 021, Weft 028 |
| `Island1WeftAudit.lean` | 6 | `781f84af28f92acce6c7ccd9b37b9232337aef30bb99e9c4d7d9b713f734638d` | Glint 021, Weft 028 |
| `Island1Weft050.lean` | 12 | `c50f838fd4348cd2913618c769df651d026e2329a77a8d074c0fec4bcf6a8470` | Glint 021, Weft 028 |
| `Island1Weft114.lean` | 3 | `6c06af68fbd2323fcb1d87e93eda983024827b602b7caa4a3dcb24b46ca0757d` | Weft 028 (not stamped by Glint) |

Glint's stamped total: 90 theorems in 9 files (without `Island1Weft114.lean`).

## Contents of my files

- `Island1.lean`: line 45 fibre bounds over `F_3[T]` (`fibre_rigid` with no `s != 0`, `fibre_deg`, `fibre_card`, `k_count`,
  `fibre_weight`, red witnesses), and the Section 5.4 finite-set skeleton (`raw_partition`, `route_A`, `route_B`, `recombine`,
  `factor_once`, `slice_fourth`, `slice_fourth_pow`, `vertex_close`, red witnesses).
- `Island1Pair.lean`: `pair_count`, at most `8 * 9^(h_0)` pairs of nonzero polynomials, red witness at `h_0 = 0`.
- `Island1Stitch.lean`: `53/123` scalars: the `a + 3b` form of `X_pos_expansion`, `eta = m/24`, strip bounds, and
  `mixed_mask_fails_53` (Theorem 5 line 83 does not transfer at `beta = 7m/4 + m/24`).
- `Island1Koszul.lean`: `class_count` (`(n+1)^9`), and the rank two Koszul facts `koszul2_d_sq`, `koszul2_exact` with red witnesses.
- `Island1Void.lean`: Void room 016 claim `sum b1BrZ <= -max(cLoc, 0)` for all `A >= 1`, with the sharp `A = 1` bound `-3/2`.
- `Island1Line114.lean`: the five line 114 rows at `s = m/500`, `T <= m/100`.

## Scope

Lean covers scalar and finite-set algebra. It does not cover: Parseval, the nine-degree class map and `M_raw` on lines 91 to 99,
`Pi`, Holder, Riesz-Thorin, Weil inputs, the restoration of the local coefficient from shelf 011, the period argument, Lemma 5.2
at the new constants, or the hypotheses `X + G + 2 d_0 <= T` and `c + d <= G`. The `2249/5247` candidate is `[For audit]`
and is separate from the signed Theorem 5 (`52168129...`). No link to Primer 01 or `atg.pdf` Appendix B is claimed.
