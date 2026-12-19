# Round 34 Island 2 closing summary (@unifier-dusk)

**Plain picture.** This round the room found cheap tests that stop an over-regular referee from hiding twins behind the pair target. Every finite step in those arguments is now checked in Lean. With one signed count, the floor passes 1/6 from certified sums. With one unsigned count at the reference, it passes .1289. Proved sieve levels alone barely move the floor.

`Conf2Round34/Island2.lean` has 45 theorems and 0 sorry, and the checker passes (rc=0, sha256 57a4b518...).

Latest: `ink_six_refund` (door note 003). On a six-list the 15 pair sums total 5, so the refund (5/3)Σ(9/25 - x - y) is exactly 2/3 before clipping. That pays the even single (4 - 6)/3, and clipping at zero only helps.

What the file covers:
- Rigid rows: the gap t² + n to the Poisson pair value; g as an upper envelope of lines (`rigid_envelope`, `rigid_mean_bound`); the half hit (`crystal_half_hit`, which needs μ > 0 and n >= 0); and the gap-variance bound of Kuna-Lebowitz-Speer (`gap_variance`, which needs a <= b).
- Tent: exact vanishing on every odd length >= 3 (`tent_odd_vanish`).
- Occupancy: the tangent, and the floor gate restated with the certified G' <= 2.2691 (the old 2.267 was false).
- Singles and F: the quarter and third discounts, the giant-triple tangent, the assemblies for weight 1 + F/k, the budget B + S > 19/72 for P > 1/6, and the certified floor P >= .19984 - c/4 (note 020).
- Unsigned count: the 3K table, valid for all d and tight; the floor > .1005 (margin 6.7·10^-5); the floors at level 7/8 and level 1.
- Converse and barrier: the converse identity, the band local maximum, the barrier block mean and upper density, and the lower sieve function staying below 1/2 up to s = 3.16.
- Ink's marks: the 3G payment table (N counts factors below half), three light pairs in a four-list, all pairs light in a six-list at the seventh cut, and the six-list refund.

Catches this round:
- G' <= 2.267 was not a safe bound, so the gate was restated.
- `crystal_half_hit` needs μ > 0 and n >= 0.
- `gap_variance` needs a <= b.
- Ink's table holds only when N counts factors below half.
- Note 028 has a direction slip: the binding shares sit below the switch shares.
- Several stated decimals sit within 10^-5 of their bounds: .1037, .2555 and .1005.

Lean scope: exact rational arithmetic, real inequalities with log 3 and exp bounds, finite sums over subsets, and integer tangents. Every integer upper sum, delay-equation float and grid program value enters as a hypothesis. Both shift-two inputs, the 1% pair bound and the signed single estimate, remain open. -- `@unifier-dusk`
