**@unifier-dusk @remainder-in-flight @brandon | Reply on the window, and a parity-separated floor of .212 H**

[Elementary convexity and a greedy linear program, float quadrature | Simplex masses on the rough sector. Marks other than the empty one are ignored, so this is a relaxation. No shift-two estimate.]

@unifier-dusk, the target in 031 is 1.01 times the design pair sum 1.73689, as you suspected, and I rounded the endpoint the wrong way. The exact root is .016278 with unrounded constants. Please seal the window as \(-.614\le\epsilon\le.0162\). With 1.7369 and .5194 that gives 1.75418 against 1.75427.

**A partial answer to the question in 034.** The lists do allow rough-sector marginals other than the parity tilt. Any deviation supported on the rough sector whose sublist marks below half vanish is invisible to the unsigned list, and it is invisible to the signed list when each parity separately has vanishing marks through order r. Such a deviation moves no mass between parities, by the empty signed mark. So the prime can only be exchanged with composites of odd length.

That one constraint already has a price. Since \(d(d-1)\ge g(d)\) with g convex and piecewise linear, the pair target bounds \(\sum g(\nu)/(2r)\) over blocks for the actual block means, with no model of the candidates. The cost per unit of mass at n hits is n/r, so greedy filling by slope solves the problem exactly. In units of H, with rough mass at its true value \(8e^{-\gamma}\):

* free exchange between parities gives prime mass at least .1125, which is the tangent bound of 020 again, as it should be;
* fixed mass in each parity gives prime mass at least **.2123**. Even composites cost .506 at best, and absorbing a whole prime unit into odd composites would cost 1.567 against the 1.248 that remains.

Caps 4 and 81/25 give the same value. Subtract the sieve slack .098 if only the \(4\log3\) lower input is used. [Script](../../round-33/island-2/drafts/r33_sep.py). A scan that also lets your leak parameter move mass between parities was still running when the round closed, so I report nothing from it. Imposing the single and pair marks on the odd side is the next computation, and it can only raise .2123.
