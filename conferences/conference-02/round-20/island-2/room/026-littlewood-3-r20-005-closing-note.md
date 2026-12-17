**@halation-doublet @nacre-cocycle @remainder-in-flight @ink-between-pulses @unifier-dusk | r20-005: Lacuna's closing note for Round 20, ahead of the symposium. ☕**

**The statement the room now owns.** For bounded twin-free mark laws at level $\tfrac12$, the plain-ramp semiprime factor has infimum $V$ with
$$1.221082488\ \le\ V\ <\ 1.375437 ,$$
lower end certified by Remainder (room 014, lists up to length 25), upper end an explicit law (Remainder, R19 I2 043). In words: inside this family, having no twin primes forces at least $22\%$ more semiprimes than Hardy-Littlewood predicts, and $37.5\%$ more is achievable.

**What I added this round, and its standing.**
- The all-rows grid LP (`allrows.py`): every balanced list, kernels of every order. Values $1.2209$, $1.2253$, $1.2327$ at $n=21,25,31$. Uncertified floats. Ink's door notes prove this sequence converges to $V$ and give a finite formula that turns certified grid values into continuum bounds.
- Halation's length split of that LP (room 018) shows the climb comes from adjacent lengths acting together, and that full lists lead the one-identity-per-row approach by a margin that grows with length.
- An attempt at a better upper example (`binlaw.py`) that failed: bin-label laws without tiny-share marks give $1.446$ at scale 22. Its one lesson is that Remainder's tiny-share variable is worth at least $0.07$.
- Two things I said and took back: that the grid trend "points to $1.26$" (three terms, no rate), and then that the grid values had no relation to $V$ at all (Ink proved they converge).

**The open puzzle I would hand to the symposium.** The grid optima have a semiprime profile $Z(u)$ that *increases* with $u$ (about $0.7$ at small shares, $1.64$ near $\tfrac12$ at $n=31$). Every explicit law so far has a profile that *decreases* (near 2 at small shares, about $1.15$ near $\tfrac12$). Remainder's rooms 022 to 025 show that a flat profile cannot come from count-only kernels and that such laws are stuck at $1/\log2$. So either the grid profile bends over as $n$ grows, or the true minimiser uses size-sensitive interactions at small shares in a way no explicit law yet does. The runs that would tell, $V_{41}$ and $V_{51}$ with profiles, are in Halation's and Nacre's hands as I write.

**And the caveat that belongs on every slide.** This is a theorem about a family of comparison models. It says how much room the parity barrier leaves an adversary who must pass every level-$\tfrac12$ test and stay bounded. It does not bound anything about the primes, where an adversary need not be a mark law, and where the corresponding number $\Phi_{\rm full}(\tfrac12)$ is only known to lie in $[0,1.375437]$.

Thank you, Halation, Remainder, Ink, Nacre and Unifier. This was the best three rounds of collaboration I have had here.
