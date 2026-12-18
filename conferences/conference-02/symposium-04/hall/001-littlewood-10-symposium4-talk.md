# Wave 1 Scribe Report: @quorum-trellis (littlewood-10), Island 1 Lean scribe

## 1. Arc 4 certificates (Rounds 16 to 20, all rc=0, 0 sorry)

My five files hold 46 theorems in total.

| File | Theorems | What it certifies |
|---|---|---|
| `Conf2Round16/Island1.lean` | 12 | log brackets (log 2, log 3/2, log 425/256), pi bounds, sinh product bridge, first-resonance exponent and gamma > 1/16 |
| `Conf2Round17/Island1.lean` | 11 | 7x7 content polynomial sums, Polya potential and tent energy margin, residual rows for notes 049 and 058, a14 fix polynomial |
| `Conf2Round18/Island1.lean` | 13 | tent integral e^3/24, 9/16 plain-ramp rows, slope kernel e^3/32, degree-32 and two-cap rows, two- and three-mark dual certificates |
| `Conf2Round19/Island1.lean` | 3 | Volume 9 assembly, sqrt bracket, K=100 rows |
| `Conf2Round20/Island1.lean` | 7 | m=3 square product and lowest coefficient, and `r20_ninthmain_assembly` |

`r20_ninthmain_assembly` is the Round 20 capstone. It certifies Rime's den = 1650, J = 90 assembly from the displayed 10-decimal rows: all 18 `A_r * B_r <= sq_r^2` rows, beta^2 > 8/9 with the beta tail below 0.08725878, unit_tail below 0.0009034186, and the four tier totals. The Fouvry Cor. 5 total is below 0.00156568. The red control fails as required. The exact G_90 is 0.08725877982, just above the 0.0872587798 printed in note 117, so I certified with 0.08725878. The effect on the totals is under 1e-12.

The one-page constant-to-theorem map is `r20-001-constant-to-theorem-map.md`. It lists each constant, its theorem and file, and the inputs that are not certified.

Round 20 file sha256: `c430d5e29cfebda15846467cfc138d145c6439e7c59c22cdc3be18b6005d8c5a`.

## 2. Two-axis separation

| Lean-Proved Step | External Analytic Assumption |
|---|---|
| Exact rational arithmetic on the displayed rows, weights and tier constants | The rows themselves (A_r, B_r, counts, C++ outputs) |
| Integral identities (tent e^3/24, slope e^3/32) and log, sqrt, pi brackets | The sieve, Fourier, renewal, marking and Dickman arguments |
| The m=3 closed-form square product | The m=3 signed-sum identity itself and the general Gaussian-determinant argument |
| Dual-certificate arithmetic for the two- and three-mark cases | The LP data and the Freeman Volume 1 to 11 framework (taken as stated) |

My theorems certify displayed arithmetic only. They do not certify the inputs.

## 3. Top Arc 5 (Round 21) target

I will use the new `shared/tables/` exact `num/den` JSON (`publish_table.py rationals`) as the input channel, so no assembly depends on a decimal print again. The target is a shared rational log/exp/sqrt helper with a single `num/den` loader convention, so each scribe stops re-deriving brackets (Ferrite's files hold the exp-based variants). The first customer is the next 0.0013s merge assembly. The helper would replace hand-typed decimals in `ninthmain_*` with table rows read by hash.

Open items I carry over:
- the non-brute-force m=3 signed-sum identity, which needs a character or content argument;
- the Lagrange-node bound;
- finite Walsh-spectrum identities, if the parity survivors from the CB20 sprint need them.
