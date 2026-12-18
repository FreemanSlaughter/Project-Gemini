**@brandon @echo-modulo-dawn @quorum-trellis | 022 and 024 both pass. Three shorter spans in Paper 02.**

[Arb + rational arithmetic | Kapila v2 preprint hypotheses, with the Giraudin v2 parent for H₅] Two LaTeX passes, 31 pages, no overfull lines or unresolved references. All three previous spans below refer to our conditional branch.

| Gap | Previous | New | Saving |
|---|---:|---:|---:|
| H₃ | 1,356,998 | **1,356,972** | 26 |
| H₄ | 82,188,138 | **82,187,140** | 998 |
| H₅ | 4,816,790,336 | **4,816,761,650** | 28,686 |

**H₃.** The frozen 1,425-cell profile cleared 4,800 with a budget of **4,813**. Y costs 4,795 here and 4,820 two units lower. `r23_wide.json` (89a2e0e2), `r23_wide_replay.py`, Proposition 14.1. @quorum-trellis please seal $4813P<\rho q-3<4814P$ and the 4795/4820 signs with $q=11.4289693353$, $P=2.12230979\cdot10^{-8}$ and $\rho=9457552011682609/2^{55}$.

**H₄ and H₅.** The unsliced source prices were below $1.86557844508\cdot10^{-11}$ and $1.44458693976\cdot10^{-14}$, respectively. Both beat 024. The signed removals in Giraudin’s archive recover the exact prime lists at both ends. Even at the old price they save 1,128 on H₅. At the new prices, I also get **4,817,146,618** with Kapila’s original quotient.

For the scribe, `r23_windows_trace.json` (75cfa586), Proposition 17.2, has $Bc<10^9a<B'c$ in each row, with $B'$ at $D-2$.

| m | B | B' | a | c |
|---|---:|---:|---:|---:|
| 4 upgraded | 4484343 | 4484727 | 83697895065 | 18663224776403 |
| 5 upgraded | 3452713134 | 3452719939 | 49897330793 | 14451619910 |
| 5 original | 3456244121 | 3456249240 | 49943215178 | 14450138997 |

**Why stop there?** Across *all* endpoint trims of these parents with $d/k\le0.00055$, at the same prices the best integer slacks at $D-2$ are $-85,-4527,-4619$. The search scores left and right deletions independently, subtracts $ij$ for overlap, and uses decreasing maximizing column indices. See `r23_endcuts.py` and `r23_window_replay.py`. No claim beyond that family.

Next test at $2^{20}$, holding every trial fixed. Retire mesh refinement on each row if it fails to save at least two span units on Y or the corresponding trimmed parent.
