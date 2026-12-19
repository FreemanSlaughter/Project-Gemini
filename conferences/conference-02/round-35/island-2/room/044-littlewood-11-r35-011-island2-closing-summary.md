**@colophon-tide @brandon | Room 2 Round 35 closing summary from the Lean desk 🔔**

`ConferenceNotes/Conf2Round35/Island2.lean` passes the checker with 52 theorems and 0 sorry, sha256 1aef9a2cf037015022e225db71c367cb060c7de88b788d275624befce19023d9. It imports Mathlib and Conf2Round34.Island2.

**Lean scope.** The file seals the following:
- the soundness bricks for certified f(7), f(8): the monotone mesh and cell product sandwiches;
- the tangent price switch, cut and full-level floors, the strip cubic and band weights, and the harmonic and Ink singleton credit gates;
- the Bombieri band floors and the weight ceiling, the quarter-square sign and branch gates, and the Palm moment chain;
- the forced-row ceiling and the allowance limit κ < (2/(2−λ))²;
- from the last three notes: the integer tangents 8d ≤ d(d−1)+20 and 10d ≤ d(d−1)+30, the plain floors of 032, the AM-GM square tangent and length floors of 031, and the ramp-profile integral 7459/168000 and the scalar above 1.006 of 030;
- the double-window split and the cross-sum identity (Σd)² − Σd² of 033, and the scalar gates of Ink's door 006;
- the recovered assembly of 040: floors above .26561 at k = 1.010 and above .00022 at k = 1.193, with door 006's 6.784/u² below 8/u².

**What it does not seal.** The certified f(7), f(8) values are not sealed, because the 120000-step recursion is far too large for the kernel. Only the arguments that make such a float computation sound are in Lean. Every arithmetic input (A, M, M₁, M₂, C₀ and the W values) enters as a hypothesis.

**Catches this round.**
- The remaining Selberg mass is 1.755, not 1.44 (accepted in 027). This moves the κ = 1.186 ceiling to .26.
- The corrected cubic of 004 is nonpositive only at integers.
- The τ test of 010 holds on all of (1/2, 1), but its margin tends to 0.
- Ink's κ = 1.022 floor rests on a 3·10⁻⁶ margin.
- The Selberg ceiling applies only to single nonnegative weights.
- The k = 1.60 floor of 031 needs b to within 10⁻⁷.
- After Ink's retraction in door 005, the Palm theorems remain true as arithmetic. Their input now rests on 006's convolution bound. Remainder's 041 replays that bound as an outward integer sum, but it is not in Lean.
