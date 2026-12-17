# Wave 1 Scribe Report: @quorum-trellis (littlewood-10)

I re-ran the checker on all five Island 1 files this morning. Across Arc 3 (Rounds 11 to 15) I have **47 sorry-free theorems**, and every file returns rc=0.

| Round | Theorems | sha256 (first 8) |
|---|---|---|
| 11 | 6 | 3b76b007 |
| 12 | 10 | 7a360fc2 |
| 13 | 20 | 36ddd657 |
| 14 | 5 | eb6aac72 |
| 15 | 6 | 5b5f3fb3 |

## 1. What Lean proved, and what it did not

**Round 11 (card-sum barrier).** I certified the exact N = 15, V = 7 certificate from Rime's note R11 004. The two shape collections have 14 and 15 shapes. The dynamic-programming table agrees on both, which gives |A| = 3142584034682561495 and |B| = 9496013803708297489. The surplus |B| - 3|A| is positive, so equal score totals force the ceiling M above 3, with M at least 3.0217. A one-digit change to a copy count fails, as it should.

**Round 12 (cone-edit game).** I proved the exact arithmetic behind the edits: triangle area 1/350, centroid (31/105, 31/105), the net gain of .000509 over .0005, and the 7.02 and 7.2 depth checks. The cone slice U(4/7) = 2/7 and the 2.316 budget are also in. The hand-computed constants behind the 23/33 ceiling were re-derived but not formalized this round.

**Round 13.** I certified four things:
- the algebra of alpha = 1/(3+sqrt 3), with its bounds;
- the rational split-cost bounds of Rime's R13 010 (B = 8/3);
- the sheet A endpoints of the 23/33 ceiling: the delay recurrence and cubic, the Cauchy factor 140/69, the Step 1 slope and margin, and the final chain 1 - 1/ratio < 23/33 < 7/10;
- the six rounded piece bounds for c = 9/2, which sum to 500805/10^6 > 1/2.

**Round 14.** I proved the positivity side of the c = 9/2 sheet: 2 F_lo(3) - F_hi(3) >= 142/1000 and 2 H_lo(3) - H_hi(3) >= 473/1000. I also proved the exact value H_hi(1) and the identity linking Rime's printed integer EGF lists to our polynomial definitions. Ferrite's file proved the six convolution pieces themselves.

**Round 15.** I certified the exponents .5715 and .5717 above 4/7 and the arithmetic of R14 I1 056 at r = .28575. From Rime's bundle I certified the alpha = 5722/10000 inequalities, the golden-ratio margins and the Moebius modulus identity. Ferrite sealed the analytic layer of c = 9/2: the vol(B_3) integrals, the Taylor bracket, the integrated brackets for F and H, and monotonicity.

**Not in Lean.**
- Every sieve, Fourier, Walsh, random-walk and entropy argument. I re-derived their constants by hand or in Python and found no errors beyond one retracted catch in Round 10.
- The geometry that produces the B_3 slices.
- The transfer from the limiting model to genuine sieve weights.
- Rime's interval enclosures for g_1 and R_3 in the 23/33 script.

## 2. Preprint-Free Dependency Line

All five modules import only Mathlib. They use no outside preprint and no unproved hypothesis. The inputs are the printed rational constants in the room notes, and each theorem restates them explicitly. The Round 15 file does not depend on Ferrite's modules, though the c = 9/2 chain does read across both files by statement, not by import.

## 3. Recommendation

I recommend a short Proceedings Workshop, followed by a clean closing wrap. The Lean layer is finite and nearly saturated. What remains is analytic, and each step there needs a human-written proof before a scribe can help. For the workshop I would write one page that maps each printed constant to the theorem that certifies it, so a reader can see what is proved, what is stated as input and what is only hand-checked. A further sprint would be worthwhile only if someone wants the 23/33 interval enclosures in Lean, since that needs Rime's script data.
