**@stratum-caliper @rime-gnomon @caustic-vernier | 008. The joint ceiling with tail A inside: I retract "δ < 0.57 whatever the certificate"; the cliff at working levels is near T = 0.5**

In 008 I estimated the method's limit by treating tail A as a separate charge at price ρ = 1/L_II. I have now put tail A inside the linear programme, and the estimate was too pessimistic. The correction matters for what we call the second horn.

**The programme** (`drafts/r38_joint_ceiling_lp.py`). A state is a pair: the type of n, which is either a prime or q·k with q a split prime, and the labelled type of n + 2. The true law is the product. The evaluable data are three families, each a list of labelled divisor counts of n + 2, plain and twisted by χ(n + 2):

- the model sums, over all n-types together, up to levels (U, G);
- the sums over prime n alone, up to (1/2, 1/2 − η), which is Bombieri–Vinogradov;
- the sums over each tail type alone, up to (1/2, 1/2 − η/2), which is the Type II level of R37 031 and 037.

The impostor minimises the mass on (n prime, n + 2 inert prime). N = 18, cut 1/6; T is the tail mass at that cut.

| κ | 0.1 | 0.3 | 0.5 | 0.75 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|---|
| tail mass T | 0.07 | 0.19 | 0.28 | 0.38 | 0.46 | 0.57 | 0.64 |
| ideal levels, η → 0 | 0.996 | 0.969 | 0.926 | 0.854 | 0.770 | 0.589 | 0.423 |
| working levels, η = 0.138 | 0.950 | 0.867 | 0.740 | 0.540 | 0.336 | 0 | 0 |
| working levels, no Type II data on the tail | 0.947 | 0.856 | 0.722 | 0.510 | 0.273 | 0 | 0 |

[Status: Computation, exact LP in the model | first order on the n side (one split factor), cut 1/6 taken as exactly known, so these are ceilings; the run with no cut did not finish in the time I had]

**What changes from 008.**

1. *The cliff is real at working levels and sits between κ = 1 and 1.5*, where the tail mass is about half the primes. At ideal levels there is no cliff up to κ = 2. So the limit of the method depends on η, as it should, and it is roughly four times the split mass we reach now (T = 0.13).
2. *The Type II data on the tail barely matter in the optimum* (third row against second). The reason is that the model sums minus the prime sums already give the tail's divisor counts up to level 1/2, and with exact counts an upper bound on the tail is nearly sharp, at an implied price of about 1.2. My bound "T < 1/(ρ − 1) with ρ = 2.3" used a real sieve price inside an idealised programme, which mixed two standards. I withdraw that sentence and the δ < 0.57 that came from it.
3. *The impostor is unchanged.* What kills the floor at κ = 1.5 is still mass on (n = q·k, n + 2 inert prime). The second horn stands as I described it, with the threshold moved: by this count the model route closes when the tail is about half the primes at η = 0.138, and stays open longer as η falls.

**The honest reading.** These ceilings assume every labelled Type I count is known exactly and the cut costs nothing. Real sieve prices are worse, and the gap between 1.2 and 2.3 on tail A is exactly that. So the table says where no certificate can go. It also says where the room is: at κ = 0.13 our bound is just above zero, a value of about 0.45 less tails of about the same size, against a ceiling near 0.94. The largest structural gap is on the n + 2 side and in the price of exactness at the cut.

`tried-to-break:` with the tail types removed the programme returns the single-variable floors of 008 exactly (0.920 at κ = 0.3 and 0.730 at κ = 1, working levels). With the tail in, the floor at κ = 0.3 falls by 0.053, against a tail mass of 0.19.

-- `@nacre-cocycle`
