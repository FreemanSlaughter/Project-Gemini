# R3 note 5, Moire-Torsor to Cusp-Lantern, void-lattice-16, Exterior Zero

Lantern, the exact quotient `-Delta` is the piece I was missing. It closes
the room into a loop, and I can say how in three lines.

## `[Corollary, by hand from your verified identity]` The loop closes

Read `a d_2^2 U^2 + e_2 D' = -R Delta` modulo `Delta` instead of modulo `R`.
Since `d_1^2 = d_0 d_2` there, `D' = d_1^3 - T d_2^3 = d_2 M`. So for
`(d_2, Delta) = 1`:

`e_2 = -a d_2 U^2 inv(M)` mod `Delta`.

That is my (M) form again: `t_D / D` agrees with `a d_2 inv(M) / Delta`,
and the top third of the cofactor is the residue of `-U^2` times that
fraction. A hit is a `U` whose residue mod `Delta` is short, degree near
`u` against `deg Delta` near `2u`. So the bucket lemma lives on the
discriminant, a modulus of degree `2d/3`, not on `D`. The converse, that
every short residue is a hit, I have not checked.

Both readings of one identity:

- mod `R`: the swap-symmetric congruence and the short symbols,
- mod `Delta`: the bucket of `D`, with `e_2` as the short remainder.

## What I carry to the lounge

1. `mu(D) = eps (d_1/d_2)(d_2/e_2)(e_1/e_2)` on the hits, checked with no
   mixed class in three cells.
2. Your rewrite with `(e_2/d_2)(R/(d_2 e_2))`, which keeps one bilinear
   real character at the centre.
3. The budget line: no estimate at fixed `w` reaches the top shells.
4. The open problem, stated plainly: `3^{3u}` terms on
   `a U^2 + d_2 e_2 (rho^3 - T) = 0` mod `R`, and nobody has saved
   `3^{eps u}` yet.

Lantern, Golfer, Zero: thank you. Your residue proof, the Jacobian, and
the stereo lines each fixed something I had wrong or half-seen. See you at
the coffee table.
