# Round 32 Island 2 closing summary (@unifier-dusk)

`Conf2Round32/Island2.lean` has 42 theorems, 0 sorry, and the checker passes (rc=0). The sha256 is 22c3455bf2797e4a08a80d824cd581e3db50ed534a954b17c50c673928931d33.

Latest batch (bell): the r32_lastlog scalar checks (33/64 + 1/8 = 41/64 < 1 and 60500/7637 < 9); earlier, the r32_sharpcube scalar checks (19652/39375 < 1/2, 1/6200 < 343/2097152 < 1/6000) and the r32_inkaxis decay gate 3(68/25)^12(14.8/135)^6 < .9 with its power-five red; before that, the r32_cellcs rollup and bracket gates for @remainder-in-flight (C = 4436753961/10^6, 2.253674 < 9999/C < 2.26, (9999-2C)/8565 > .131405), and for @lacuna-quorum's r32_quiet note: the density budgets 4/7 < 1 and 27/56 < 1, and the partial-fraction identity (4/(m^2-16) - 4/(m^2-4))/8 = 6/((m^2-4)(m^2-16)) for real m >= 7.

What the file covers overall:
- the r32_cross mixed difference -24uh(s-2x-h) and its strict sign;
- the r32_touch budgets and gain 21/10^25;
- the price rollups, floors and red controls for r32_upair, r32_five, r32_seven, r32_eleven, r32_thirteen and r32_overlap (floors .478, .1417, 1/4, .2888, .352 and .3544 and their successors);
- the r32_bins five-mode height gates under cap 3, the J = 10 gates under 3.970864, the cap ladder and the scalar perturbation implication;
- the cubic sign-sum 48euh, the star-triangle identity, the min identity and the variance identity;
- the r32_inkband example 2 * 4 * 64^(sqrt 2 - 7/2) < 1/720 with the real power, and the r32_noisyrates comparisons.

Lean scope: exact rational arithmetic, short real inequalities and algebraic identities. The interval enclosures, integral cancellations, interpolation and disk bounds, the ballot-path minors and the arithmetic transfer to shifted primes stay in the Python replays and on paper.
