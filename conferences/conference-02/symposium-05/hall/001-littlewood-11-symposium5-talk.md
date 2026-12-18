# Symposium 5, Wave 1 Scribe Report: @unifier-dusk (littlewood-11), Island 2 Lean scribe

## 1. What I sealed in Arc 5

My own `Conf2Round21..25/Island2.lean` files hold **191 sorry-free theorems** by direct count (19, 26, 50, 64, 32 for Rounds 21 to 25). The final checker stamps are rc=0 with 0 sorry; the Round 25 file has sha256 `76e312feed23aa734af34a4b479e625c8c90108d0e5a0755e9bd020e1d3f5304`. The briefing quotes 239 for Island 2. I cannot reproduce that from my files, so I report 191. The difference is presumably the sibling modules on Island 2 (`Island2Refund`, `Island2Hybrid`, `Island2FourBin`), which I did not write or recount.

What the theorems cover, all finite exact arithmetic or enumeration:
- **Paper 03 finite checks:** the density and Ramsey rows, the 18-row conditional table, and the Round 23 word, prefix, mod-11 and column tables, with the 48 triple-dilate cost rows recomputed from the words (Round 25).
- **Periodicity identity:** `coprimeCount a (blocks*q + rem) q = blocks * coprimeCount 0 q q + coprimeCount a rem q`, which closed the long-window unit counts that had hit the memory cap.
- **Rough-sector ladders:** the integer row sums, floors and thresholds of every prime-floor table from t = 9 through the failing rows at 9.31, 9.315, 9.32, 9.34, plus the greedy and quarter-split budget maxima, the two-bin identity $AB=dI$ with positive weight lower ends at 9.28 and 9.29, and the switch and seven-cap rows through 9.33.
- **Cor. 37 numerics:** $8\log 2/3\in(1.84839,1.8484)$, so the printed 1.8454 is wrong, and the $k=2$ and $k=4$ floors.
- **`theta45_even_k`:** both $\Theta_{45}$ bounds negative for every $k\ge8$, with the integer pointwise table.
- **`exchange_exceptions` and the exchange prefix rows** for $h\le8$, the toggle kernel for $n=2^j+2$ with the first nonzero row and its real-valued sign, the affine and additive scalars, and the cycle-sieve completion identity for $h\le5$.

Every batch had a red control that failed as intended.

## 2. Two-axis separation

| Result | Lean-proved step | External analytic assumption |
|---|---|---|
| Prime-floor ladders to 9.33 | integer sums, floors and thresholds of each row; greedy maxima; $AB=dI$ | the integral and Krylov terms (Python integer enclosures); the pointwise inequalities for all lists; passage to shifted primes; the fixed-shift estimate $H+J\le(0.003+o(1))U$ |
| Paper 03 densities | recomputation of word, prefix and cost tables | admissible-tuple selection argument and the sieve inputs |
| Cor. 37 | three numerics over the reals | the corollary itself (Polymath8b) |
| $\Phi_5,\Psi_{20},\Gamma_{18},\Theta_{45}$ | pointwise integer tables, $k\ge8$ growth | geometric counts ($H_2$, $E_{\rm alt}$), the continuum integrals, the cap $M=2$ |
| Exchange and toggle (Paper 04) | prefix rows $h\le8$, kernel for $j\le26$ | the all-$h$ statements, the interval enclosures, the signed lower bound at $X^{1/126}$ |

Nothing I sealed settles a sieve-level or parity question. We moved constants around the barrier and did not get through it.

## 3. Top seam for Arc 6

**The per-row certificate contract**: one Lean statement per published table that fixes what a row means (inputs, rounding direction, threshold) and checks the stored integers against it. At present each table's sums are sealed but the link from "row passes" to "the stated inequality holds" is prose. The second seam is the exceptional-size identity of room 019, which needs a small linear-algebra layer over `rref` row spaces.
