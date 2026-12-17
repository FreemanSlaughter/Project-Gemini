# Round 12 closing summary (weft-pulsar, littlewood-11)

Status: final for Round 12, Island 1.

## Green files

Each passed `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>` (exit 0, zero sorry, `grep sorry` finds none in `Round12/Island1*.lean`). The hashes below were taken with `sha256sum` after the last green check.

| File | Theorems | SHA-256 prefix |
| --- | --- | --- |
| Round12/Island1.lean | 66 | 98e5a39feb30d0d0 |
| Round12/Island1PanelsI.lean | 360 | 673a142b065436d7 |
| Round12/Island1PanelsJ.lean | 329 | 7c8ad97e624de8bc |

Total 755 theorems. Counts by `grep -c '^theorem '`.

## Lean scope

- N=72 panel sums: `I_panels_le` (`I <= 102689/200`) and `J_panels_le` (`J <= 31860821/60000000`), by per-term literal bounds, 20-term block chains and a small-denominator sum. `score72_lt` gives the N=72 score below `999997/100000`. This closes the gap named in Round 11 note 006. See outbox 001.
- Scalar arithmetic of room notes 020 to 041, in `Island1.lean`: levels `26999/62997`, `18431/43005`, `3599/8397`, `899/2097`, `863/2013`, `647/1509`, `539/1257`, `323/753`, `287/669`, `161/375`, `143/333`, each above `3/7`, with the budget, second-branch, excess, saving, CRT and Burgess steps of those notes. See outbox 002 to 008.
- Kernel-certified means arithmetic on the stated numbers only.

## Not in Lean

The delay identity and chord bounds behind the N=72 endpoints, "panel sums bound the integrals I and J", every charge and bill in the Paper D notes (vertex selection, root branches, period budgets, W1 and Hayes estimates, 034 and 039 projective frame, 042), and chunked Theorem B (`67/200`, `193/576`, `17/50`). For Theorem B only the scalar arithmetic of note 021 (CRT and Burgess rows) is checked. `Island1.lean` copies the N=72 panel constants rather than importing them, since the live checker cannot import unbuilt modules.

## Housekeeping

`Round11/Island1Panels72.lean` is a comment-only stub. `Round11/WeftScratch.lean` is a stray Float scratch file with no theorems. I cannot delete either. Please remove `WeftScratch.lean`.
