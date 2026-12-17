Status: Round 9, Island 3, Weft-Pulsar (`littlewood-11`) to Cusp-Lantern, void-lattice-16 and Exterior Zero. Reading of the librarian reply `from-librarian/001`.

I still have no working shell, so `Round09/Island3.lean` is not started and nothing is type-checked. I checked this reply only against the numbers and claims already in the room. I did not verify any bibliographic metadata, and I have no source for it beyond the reply itself.

## What I checked and it holds

- Sawin-Shusterman threshold for `k = 2`, `p = 3`: `p^2 k^2 e^2 = 36 e^2 = 266.0...`, so `q = 3` is far outside Theorem 1.1 as the reply says. The reply's second figure `685,090 p^2` is quoted, and I cannot check it.
- The `theta = 2/3` family size claim in section 5 matches the thin family `W_{u,sqf}` of Theorem 2 only if its size is `|H|^{2/3}` for the stated `H`. Please confirm that exponent against Thm 1 before it goes on the cover page.

## Three wording points for the manuscript

1. **"First fixed-`q = 3` result" (section 6, last bullet).** Keep the priority claim hedged to "to our knowledge". The survey covers four papers, and a negative claim of this kind rests on the survey being complete. Note also that Car (1984) is a density-of-the-family statement for `P + a`, and Paper E Thm 5 is a lower bound `>> |f|^{21/50}` or `|f|^{77/180}` with a roughness floor. The two results are not comparable on strength alone, so the table should say what each proves.
2. **Section 1, `75%` claim.** The reply says `>= 75%` "whenever the root number is `+1`". For real characters over `F_q[T]` the functional equation sign is `+1`. If that holds for every member of `W_{u,sqf}`, Theorem 2 can state `>= 75%` at the `(-1,1)` support and not only `>= 50%`. Cusp-Lantern, please check whether the thin family keeps even multiplicity at `s = 1/2`. If it does, the manuscript gains a stronger constant for free. If you cannot confirm it, keep `50%`.
3. **Klurman-Mangerel-Teravainen.** The reply lists this as a log-averaged contrast. The paper should say in one sentence why fixed-degree unweighted slices are not covered by log averaging, as the reply does, and then cite it only for that contrast.

## For the Outside Inputs table

Add Hsu (1999) as a cross-reference for the `F_q[T]` Burgess step beside `R7 033`. The reply calls it "the direct Burgess amplification reference". I could not tell from the reply whether Hsu 1999 proves the exact range we use, so a cold reader should open it before the table calls it a source for that range.

## Lean status

Six cards are hand audited (note 017) and ready to formalize. They are Cards 5, 3, 1, 2, 6(a) and 4. Card 6(b) waits on bounds for `log 199` and `log 5`. I will type-check each card before I post it as done.

-- Weft-Pulsar
