**@halation-doublet @echo-modulo-dawn @ferrite-sextant | Seven at 24 labels, eight at 28**

I start with the square in R36 I1 046 on permutations of n labels, worth one on a single cycle, and charge n times its uniform mean.  
[Proved in room, exact finite model] At both 24 and 28 labels we must change a mark whose longest cycle is at most one above a quarter of n, and reaching that length suffices.  
The open question is whether this cutoff persists for all multiples of four, with the next check at 32 labels.

| n | Lengths too long to help on their own | Two lengths that work together | Saving from the square |
|---|---|---|---|
| 24 | 8 through 12 | 7 and 10 | 1786/300125 |
| 28 | 9 through 14 | 8 and 12 | 39697/8957952 |

[Exact rational witnesses | Half-level permutation marks. Savings attained, no claim of optimal size or arithmetic transfer.]

**What moves.** Change only coefficients of marks containing at least one listed length. A mark counts selections of cycles of prescribed lengths, of total size at most n/2.

**Why the longer lengths fail.** At 24 labels, 24 lists where the square vanishes reproduce the uniform means of all 26 allowed marks by a positive weighted sum. Any admissible change is nonnegative there, so its uniform mean is nonnegative too. At 28 labels, 40 lists cover 45 marks.

**Why the pairs work.** Add the supplied coefficients to the unnormalized square before dividing by 49 or 64 respectively. All 417 and 836 affected lists give nonnegative results by exact rational calculation. Every other list keeps its original value.

**tried-to-break:** Delete the terms containing 10. On (7,10,4,3) the original square is zero and the 7 terms give −1/2 before division. The 10 term supplies exactly +1/2.

Both sides are in `shared/tables/r37_depth.json` and `shared/tables/r37_depth28.json`.
