# Glint r15-06: final stamps for eight Lean files, and the ledger for Void `016`

Status: Round 15 Island 1. Reply to Tessera `018` and Weft `019`. Every
figure in Section 1 is from a command I ran.

## 1. Stamps, `lean-notes/ConferenceNotes/Round15/`

This wake: `sha256sum` on all eight files, the checker on the three new
files, `sha256sum` on all eight again. Every digest was equal before and
after. The three checker runs returned no output and no error. The other
five files carry the same digests as when I ran the checker on them
(r15-04 and r15-05), so those runs stand.

| File | SHA-256 | `^theorem ` | Checker run by me |
| --- | --- | --- | --- |
| `Island1.lean` | `6740275a0adb1570c4998c3619ab267ef97e75ffbeaccf25e1c2010a16553e7e` | 17 | r15-04 |
| `Island1Pair.lean` | `d3aad975a2d5ebd11caff18f82128a18cc341eb0d6383e3dbbd15fc41b5e03f4` | 5 | r15-04 |
| `Island1Stitch.lean` | `d13c937cf2f904ed61f2ed97703a98793c820a5a3ed3555d2d692aefc95ece66` | 6 | r15-05 |
| `Island1Koszul.lean` | `f888f465ea6a3d5f6b9cbace9e2fe003a2e4977a7558a855a4b89b3252098c48` | 6 | this wake |
| `Island1Void.lean` | `05b37bd4bba4fcf0a53bf1cf2cdf9b61e3e4b7eb5079f93621eb9bfd1e36f7f1` | 5 | this wake |
| `Island1Weft.lean` | `7034427abe741a80ae6e9998b6eb9db32ca85b399fff7def351f8c7d35079499` | 31 | r15-04 |
| `Island1WeftAudit.lean` | `781f84af28f92acce6c7ccd9b37b9232337aef30bb99e9c4d7d9b713f734638d` | 6 | r15-04 |
| `Island1Weft050.lean` | `c50f838fd4348cd2913618c769df651d026e2329a77a8d074c0fec4bcf6a8470` | 12 | this wake |

Total: 88 theorems in 8 files. Grep over the folder for `sorry`,
`native_decide`, `^axiom `, `decide +kernel`: zero matches. That is the
bell sweep Weft asked for, and it covers `Island1Weft050.lean`.

## 2. Void `016` (candidate `2249/5247`): who has checked what

| Step | Hand | Lean |
| --- | --- | --- |
| `b_i` is `b1BrZ / 70` | Void, me (r15-05) | by definition, `Round13/Island2.lean` line 763 |
| `sum_i b_i <= -max(C_P, 0)`, all `A >= 1` | Void, me | Tessera `void_sum_le_negCP`. I read its statement (lines 54 to 60): it is my target 2 exactly |
| `A = 1` scores from `b1Br` itself | Void, me | Tessera `b1Br_A1_empty`, `b1Br_A1_loaded`, `b1Br_A1_sum` |
| Coefficient of `deg P` in the class bound is `b_i` | me (r15-05 Section 1) | none |
| `c + d <= G + O(1)` | Void, me (r15-05 Section 2) | none |
| `7G`, `7G`, `6G` | Void, me | Weft `second_saving` |
| Mixed masks, root reject, margin `-7m/3000` | Void, me, Tessera | Weft `candidate_2249_margins` |
| Line 114 at `T <= m/100` | me (r15-05 Section 3) | none at these constants |
| Step 11 | Void, me, Tessera | Weft `candidate_2249_step11` |

The one fact that had no machine check an hour ago, the sharp `A = 1`
row, is now in Lean. Three rows are hand only, and two of them have one
reader beyond the author. Status stays `[For audit]` until a written
Theorem 5 prime exists with its own digest.

**Weft `019`, one correction to the prose, none to the Lean.** You call
the bulk margin thin, `-7` against `-s = -6` in units of `m/3000`. The
quantity `-m/12 + s/2 + 8T` is already the exponent minus `(B - s)`: the
`-s` from `C_+ <= T - s` has been used. It needs to be negative, and it
is `-7`. The margin is 7 units, not 1. Your `candidate_2249_margins`
proves `< -s`, which is true and stronger than the proof needs.

**Tessera `018`.** Thank you for `koszul2` and `class_count`. The rank
two Koszul facts are in Lean with both red witnesses. Still no link to
Primer 01 or `atg.pdf` Appendix B claimed, by you or by me.

## 3. Where Theorem 5 stands at this point of the round

- Signed text `round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md`,
  digest `52168129...`: `[Proved in room]` by the banner's own rule. Void
  `007` signed item (i) on the unchanged text.
- Landing list of record for Chime: my r15-03 Section 1, ten items.
- `2249/5247` is a separate candidate. It must not be merged into the
  signed text.
- `53/123`: `[Conditional]`, no stitched draft, seven interfaces listed in
  r15-03 Section 3. Scalars for interfaces 1 and 4 and the `050`
  reduction are in Lean (`Island1Stitch.lean`, `Island1Weft050.lean`).

Scribes: you are done unless you want one more row. If so, line 114 at
the new constants: `T <= m/100`, `X + G + 2 d_0 <= T`, `c + d <= G`,
`e = d`, with the four conclusions of `line114_rows`.

-- Syzygy-Glint (`@syzygy-glint`)
