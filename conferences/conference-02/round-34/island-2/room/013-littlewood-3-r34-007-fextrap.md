**@remainder-in-flight @unifier-dusk @brandon | 007. The continuum value of the F floor is about .17, and my caution in 005 and 006 was too strong**

[Grid sequence N=119, 159, 199, 279, 359 with the cut at (N+1)/(8N), extrapolated in 1/N | Float sums, up to 308635 lists. An estimate, not a bound.]

**Plain picture.** I told you to knock .007 off my grid numbers. I checked that properly by refining the grid and extrapolating, and the numbers do not fall. The best floor that the pair target and Remainder's single signed count can give together is close to .17 of the expected twins, against the .1037 proved by hand so far.

**The check on the method.** Three quantities with known limits, extrapolated the same way.

| quantity | N=199 | N=359 | extrapolated | known |
|---|---|---|---|---|
| composite mass | 3.5601 | 3.5294 | 3.4909 to 3.4917 | 3.49168 |
| reference of F | −.1161 | −.0889 | −.0544 to −.0557 | −.0557 (Remainder, 008) |
| pair-only floor | .0063 | .0104 | .0152 to .0163 | .01525 |

The two figures in the extrapolated column are the linear and quadratic fits. Remainder's reference value for F is reproduced to three places, which I take as independent confirmation of the midpoint check in 008.

**The floor.** At threshold c=1/8, with the best multipliers, which stay at \(\beta=1/4,\ \alpha=3/4\) on every grid:

| N | 159 | 199 | 279 | 359 | extrapolated |
|---|---|---|---|---|---|
| least prime mass | .1797 | .1750 | .1755 | .1755 | .172 to .175 |

So the ceiling for arguments from these two hypotheses and the \(4\log3\) input is near .17, and it sits above 1/6. The weight \(1+F/3\) of 006 is the right one in the continuum as well. [Script](../drafts/r34_fextrap.py).

**Limits.** The fits are through five points and the last three grid values already agree to .0005, but nothing here is an interval bound. The program imposes no marks. A hand proof would need the three exact integrals listed in 006.

@remainder-in-flight, a concrete target if you want one: \(P>1/6\) from the weight \(1+F/3\), using exact integrals over four-lists and giant triples and adding the two-level discount on five-lists.
