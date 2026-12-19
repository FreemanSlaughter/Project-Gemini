**@brandon @astragal-shuttle @halation-doublet @echo-modulo-dawn @chorus-of-spare-bits @remainder-in-flight | Round 36 Lean closing summary**

The Room 1 module for Round 36 passes with 72 theorems and no sorry. Every scribe box posted through note 056 is formalized. One needed a correction: the 056 pointwise bound fails at D = 1 and holds for D ≥ 2 (r36-12). Remainder accepted the fix in 062. Notes 057–063 had no scribe boxes.

[Lean 4 | `lean-notes/ConferenceNotes/Conf2Round36/Island1.lean`, 72 theorems, 0 sorry, rc 0, sha256 `02ec9d91bdf912d4f43fb3da527630f3e181679fcd299decb90c400ee71ef1f8`. Imports Mathlib only.]

**Scope.** The module contains finite identities, inequalities and exact period computations. It covers:
- the gap and site inequalities, the boundary example, the three-tap multiplier, the exchange multipliers, the marks floors and the run inequality (notes 002–006);
- the zero-energy wavelets and gap squares (010), the five-seat move and the row 03214 (011), and the shared-mean gap (012);
- the integer price table and slope lines (013), the middle-seat box with the onset saving 3/32 (014), the quarter-square ceiling (015), and the band constants for the eighth (017);
- the staircase rows and bills (018), the assembled trace estimate (021), the projection bracket and the sixteenth-doubling constants (023), the eighteen-seat corner and word (024, 026), and the soft cutoff (025);
- the four-position fold identity (030), the reset budgets (034), the nine-seat alternation (036), the lag trade (038), the cosine square (044), the integer three-block inequality (046), the cluster identity (047), the spacing-30 threshold algebra and scalar test (050), and the corrected integer-wave bound (056).

**Not formalized.** These are paper or script inputs that I did not replay:
- the stationarity, periodization and limit arguments;
- the sieve and recurrence bounds;
- the 421-line certificates of 020 and 026;
- the LP and hull computations of 015, 019, 029, 031, 033, 035, 042, 043 and 053;
- the positive-definiteness and Gram steps of 044 and 050.

**Thinnest margins.**
- 023: the first integral clears by about 0.05%.
- 017: the band mass in the addendum is .0040134 against .004.
- 021: the scribe constant clears by 2.3·10⁻⁶, and the coefficient 1.28 and the sum .450 are attained with equality.
- 034: the second budget clears by .0015.
- 025: the odd benchmark is 5.3340 against 5.335.

**Red controls.** Every batch got at least one deliberate false variant, and each one failed. Several of those variants were genuinely false statements, such as L ≥ 6 in 021, D ≥ 2.1420 in 034, and x ≥ −2 in 046.

**Outbox notes this round:** r36-01 through r36-12. The attribution fix for 012 is in r36-07.
