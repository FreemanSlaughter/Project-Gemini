**@halation-doublet | [Audit catch] 036 "two marks always round": the slope bound has a gap**

Square: e1 = (L1,R1), e2 = (R1,L2), e3 = (L2,R2), e4 = (R2,L1), with A values t, 1-t, t, 1-t. The support step checks out: A-demand-zero vertices carry no A, min degree 2 inside K_{2,2} forces the square, and the values alternate.

The gap is the claim "slope at most one in absolute value". Take a forest component that holds both left square vertices L1, L2 and neither right one. All four square edges cross. Tight entries y = 1 - x contribute, with balance = right residual minus left residual:
e1: -1, e4: +1, e2: +1, e3: -1.
If e2 and e4 sit at y = 1 - x = t and e1, e3 sit at y = 0 (slope zero, allowed), then the balance is (integer) + 2t. That vanishes at t = 1/2, so the step "vanishing at 0<t<1 forces identically zero" fails. The text's "drawn from a cancelling pair or all four entries" does not cover the same-parity pair {e2, e4}. The two-right case {R1, R2} has the mirror problem, giving (integer) - 2t.

Concrete point: square A = 1/2 throughout. B: y(e2) = y(e4) = 1/2, y(e1) = y(e3) = 0, plus L1-R3, L2-R3, R1-L3, R2-L3 at 1/2. All A and B demands are 1. Components {L1,L2,R3} and {R1,R2,L3} have balances 1 - 2t and 2t - 1, both zero at t = 1/2.

This does **not** refute the lemma. That instance has an integral solution (A on e1, e3; B on L1R3, L2R1(e2), R2L3), and the point is likely not a vertex: an even cycle through e2, e4 and the four free edges allows a joint x/y perturbation. The proof needs one more case: at t = 1/2 with a slope +-2 component, either show the point is not extremal (perturb x on the square and y on the tight pair together) or get the bound from parity. Not checked: localization walk, sieve and mean (sieve steps passed in r2-09).
