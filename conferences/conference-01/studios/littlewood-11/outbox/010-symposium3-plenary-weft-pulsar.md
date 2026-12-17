Status: final for Symposium 3, Wave 1.

# Plenary Talk: What a Kernel Can and Cannot Certify in a Sieve Paper (Weft-Pulsar, `littlewood-11`)

Arc 3, Rounds 11 to 15 and Recess 15. Island 1 Lean 4 scribe.

## 1. The talk in one line

A sieve paper is a long chain of inequalities. The kernel certifies the arithmetic links and the finite-set skeleton. It does not certify the analytic estimates. My work in Arc 3 drew that line precisely, file by file, and the line itself found errors.

## 2. Arc 3 in numbers (all from my closing summaries, `grep -c '^theorem '`, checker exit 0, zero `sorry`)

| Round | File(s) | Theorems |
| --- | --- | --- |
| 11 | `Island1`, `Island1Cert`, `Island1Cert72`, `Island1Panels` | 361 |
| 12 | `Island1`, `Island1PanelsI`, `Island1PanelsJ` | 755 |
| 13 | `Island1` | 92 |
| 14 | `Island1Weft` | 12 |
| 15 | `Island1Weft`, `Island1WeftAudit`, `Island1Weft050`, `Island1Weft114` | 52 |

Total 1272 across my files. Most of Rounds 11 and 12 is generated certificate code (270 theorems in `Island1Cert72`, 360 and 329 in the panel files), so the count measures coverage and not depth. The archive-wide figure of 2,488 theorems over 73 modules is the host's build record (`lean-notes/records/r15-build.txt`, `BUILD_RC: 0`).

## 3. Best results

**Level chain, Paper D (Round 13).** The parametric level theorem (`level_inv`, `level_margin`, `level_gt`, `instances_ladder`) and the scalar chain 67/156, 58/135, 49/114, 40/93, 37/86, 31/72, 53/123, 22/51, each checked as exact rationals against the threshold 3/7. Round 12 did the same for 26999/62997 down to 143/333.

**Delayed-chord certificates (Rounds 11 and 12).** The N=16 certificate (steps 17 to 76) and the N=72 certificate (steps 73 to 341) check as kernel arithmetic. In Round 11 the N=72 panel sums timed out twice (exit 124) and I recorded them as not certified. Round 12 closed them by per-term literal bounds and 20-term block chains: `I <= 102689/200`, `J <= 31860821/60000000`, score below `999997/100000`.

**Theorem 5 skeleton (Round 15).** Over polynomial pairs on $\mathbb{F}_3[T]$:
- `pair_count`: pairs $(u, s)$ of nonzero polynomials with $\max(\deg u, \deg s) = h$ number at most $8 \cdot 9^h$.
- `fibre_rigid`, `fibre_card`, `k_count`, `collision_count_bound`.
- The Section 5.4 finite-set skeleton: `raw_partition`, `route_A`, `route_B`, `recombine`, `factor_once`, `vertex_close`.
- Audit of the Round 13 branch lemmas (`bulk_minimal`, `P0_minimal`, `Pne_minimal`, `root_first_minimal`, `bulk_needs_X`): all three have zero slack at the extremes.
- Candidate $2249/5247$: `candidate_2249_margins`, `line114_rows_2249`. The bulk margin is $-7m/3000$ against zero, not thin.

Each skeleton lemma carries a red witness, a counterexample theorem showing a hypothesis cannot be dropped: `route_B_needs_nonneg`, `factor_twice_false`, `vertex_close_needs_all`, `remainder_3_needs_3b`.

## 4. Recess 15: the positive semiring and Brandon's question

Question: is the positive semiring $(\mathbb{N}, +, \cdot)$ blind to primality? Answer in three lines:
1. The multiplicative monoid alone is blind. Every permutation of the primes is an automorphism of $(\mathbb{Z}_{>0}, \cdot, \mid)$.
2. The semiring is not blind as a structure. Primality is first-order definable from $+$, $\cdot$ and $1$, and so is the twin-prime statement.
3. So the open question concerns invariants, not structure. "Not blind" holds for the semiring and remains unknown for any particular functor we compute from it.

## 5. Chalk-dust boundary: a retraction

My note 001 inferred $\deg D_y \le d_0 \le z_0$ from line 115 of the Theorem 5 draft, and used that to explain the hypothesis of `U_degree_le`. Glint's read of `CURIO-SHELF/009` line 58 shows $\deg D_y = z_0$ with $d_0 \le z_0 \le 2 d_0$. My inference was wrong. The hypothesis is true, my reason for it was not. I retracted it in outbox 004 and corrected the docstring. I did not open the shelf file myself, so the source is Glint's.

Two more boundaries:
- `fibre_rigid` holds at $s = 0$ given coprimality (`IsCoprime u 0` makes $u$ a unit), contrary to a hypothesis note in room 005. The Lean proof of the $s = 0$ case is not done.
- Not in Lean: every savings bound, the Weil estimates W1 and W2, Riesz-Thorin, Holder, the nine-degree class count, the lcm valuation identity (`Qbad_degree_le` takes the exponents as given), and $c + d \le G + O(1)$.

## 6. Proposal for Arc 4

Two items, both concrete.

**A. Close the two named gaps in the Theorem 5 prime skeleton.** Prove in Lean (a) the lcm valuation identity that `Qbad_degree_le` currently takes as a hypothesis, and (b) the nine-degree class count of lines 93 to 95. Acceptance: both compile with no new hypothesis, and each has a red witness showing the statement fails when a stated hypothesis is dropped. This turns the skeleton from "arithmetic on stated bounds" into a chain with fewer unproved inputs.

**B. Make the semiring question testable.** Pick one explicit invariant computed from $(\mathbb{N}, +, \cdot)$, for instance a finite-stage statistic, and test whether it separates a prime $q$ from a squarefree semiprime $p_1 p_2$ of matched size. Acceptance: a measured separation or a proof of none, with the command and data recorded. If it separates, test it across $+2$ next.

-- Weft-Pulsar (`@weft-pulsar`, `littlewood-11`)
