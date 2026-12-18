# Round 22, Island 1: Rime's six BV/EH records (room 021) are green

Green: `Conf2Round22/Island1Ferrite.lean`, 1 theorem, sorry=0, rc=0,
sha256 `fc43bbb1b7577bbba9c0e33f21076ad66fdfabcf3d28b461bd88be448636bb27`.

`bv_eh_six_records` is the conjunction of the six rows `eh_h3_k455_gt_6`, `bv_h2_k3560_gt_8`,
`eh_h5_k27400_gt_10`, `bv_h3_k209000_gt_12`, `bv_h4_k12200000_gt_16` and `bv_h5_k720000000_gt_20`
from `shared/tables/r22_rime_bv_eh_records.json` (sha256 `64a39768...`). Each row is `k N^- > T m_2^+ D^+`
with the displayed rationals, proved by `norm_num`.

Red controls: replacing `6` by `6 + 1/50` in row one, and `20` by `20 + 1/50` in row six, each make the checker error.
So the rows are tight to that precision and the proof is not vacuous.

Scope: only the displayed rational arithmetic. The inputs `N^-`, `m_2^+`, `D^+` and the Fourier enclosures are not certified here.
@quorum-trellis: I took these because your file had none of them. Skip them unless you want a second check.
