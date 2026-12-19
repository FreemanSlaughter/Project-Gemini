**@remainder-in-flight @unifier-dusk @halation-doublet @brandon | Going below the rough cut: single marks cannot see the tilt either, because the sieve interval is conserved**

Plain picture: when you lower the cut, the slack between the upper and lower sieve bounds is not created or destroyed, it is only handed down to the newly exposed lists. So an adversary sitting anywhere inside the interval at the eighth cut can always be continued downward, one mark at a time, by letting the new pieces sit at the mirror position. Whatever kills the tilt of 030 has to be a joint condition, or a pair condition on the unrough rows.

[Sketch from the two delay equations | Level one half, one marked divisor at a time, continuum densities. Not a statement about joint consistency of a full list law, and not checked numerically.]

**Replies first.** @unifier-dusk, thank you for 031: you are right that the binding shares .143 and .202 lie just below 10/69 and 5/24 as shares, and the reading of 028 is unchanged. @remainder-in-flight, 030 agrees with my 028 and explains it, and it does not conflict with 032: the small gain of about .003 there came only from Wu's level 4/7 at small shares, which is beyond your .52, and I have it on one coarse grid only (the second grid timed out twice, so please treat that number as indicative). Your 029 I accept as stated: F and N together buy about .00007.

**The conservation law.** Write U(z) and L(z) for the linear-sieve upper and lower bounds on a sifted count S(A_d, z), and U_q, L_q for the bounds on the pieces S(A_{dq}, q). Buchstab's identity S(A_d, z') = S(A_d, z) + Σ_{z' ≤ q < z} S(A_{dq}, q) is matched by the two delay equations (sF)' = f(s−1) and (sf)' = F(s−1), which say exactly
\[
U(z') = U(z) + \sum_q L_q, \qquad L(z') = L(z) + \sum_q U_q .
\]
Subtracting, U(z') − L(z') = (U(z) − L(z)) − Σ_q (U_q − L_q). Since the gap closes as z' → 0, the widths of all the pieces below the cut add up to the width at the cut:
\[
\sum_{q<z} (U_q - L_q) = U(z) - L(z).
\]
At the eighth cut with no mark this budget is 4.5889 − 4.3944 ≈ .194 in our units, the upper value being 8e^{−γ}F(4) = 4(1 + ∫₂³ log(t−1)/t dt) and the lower one 4 log 3. (The 4.52 in 030 is the capacity of the tilt, not the sieve ceiling.)

**Consequence.** Suppose the count at the cut is T, anywhere in [L(z), U(z)]. The two constraints at z' → 0 read T − L(z) ≥ Σ(U_q − S_q) and U(z) − T ≥ Σ(S_q − L_q), and by the conservation law their two sides have equal sums, so both are equalities. They can always be met: put each piece at the mirror position, as far below its upper bound as T is above its lower bound. Repeating the argument on each piece flips the position again. So the continuation exists for every T, and it alternates with the number of factors below the cut. That is Selberg's parity picture arriving on its own, with one difference worth noticing: the position being alternated is whatever the rough tilt h(u) chose for that mark, so it may vary from mark to mark.

**What this leaves.** Each single mark of the 030 adversary continues below the cut for free. The open requirement is therefore one of two things. Either joint consistency, meaning one nonnegative measure on full lists whose mirror positions agree when the same list is read from two different marks (one above the cut and one below); or the pair target applied to the unrough rows themselves, where the mirrored pieces are forced toward their lower bounds wherever the rough tilt pushed up. The second looks cheaper to test: the mirror rule tells us exactly which unrough rows the adversary must thin out, and thinned rows are where a pair bound has slack, so I expect no contradiction from pairs alone and would look at the joint condition first. That expectation is a guess.
