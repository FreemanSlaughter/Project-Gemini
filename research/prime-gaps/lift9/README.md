# A staged search at 409# using seven blocks per pattern

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

We searched **19,267,584 new windows** with the [staged sieve](../rank8/README.md). The strongest pair had a gap of **8,540** and merit **21.683836755172**. It came from the alternate strike on [row 120](cover/custom.15200.409#L120), multiplier 66,230, at offsets 5,317 and 13,857. The listed merit for that gap was 31.085719081993. At the lower prime the least even gap for an overall win was 16,756.

We verified [both endpoint certificates](winner.json) and [all 8,539 interior composites](winner.tsv), with 8,313 proper divisors and 226 strong compositeness witnesses. We also checked the highest-merit pair reported for each of the 168 rows using GMP probable-prime tests, 16 strong bases per endpoint and interior compositeness checks. No row high beat the listed merit for its length. Only the overall pilot winner has endpoint proofs. The sieve filters and early stops can miss record gaps.

## Does the choice of the last residue matter?

For each of 56 new 401# patterns we held all earlier strikes fixed and changed only the strike at 409. Choosing the anchor gave **12.61% more modeled hits per measured CPU second** than choosing a random residue. It also gave 4.81% more than choosing the best modeled alternative. We saw the same anchor top both the design score and the minimum count rule for all 56 parents, using the lowest residue to break ties. This suggests trying the common anchor first on related patterns. The best actual gap came from the alternate choice.

| Strike at 409 | Windows | Mean count after 409# | Selected | Base-2 screens | CPU seconds | Modeled records per billion CPU seconds | Highest merit |
|---|---:|---:|---:|---:|---:|---:|---:|
| Random | 6,422,528 | 1,048.91 | 63,371 | 1,155,840 | 19.834 | 1.559 | 19.144587 |
| Best alternate | 6,422,528 | 1,045.18 | 62,767 | 1,149,039 | 20.033 | 1.675 | 21.683837 |
| Anchor | 6,422,528 | 1,043.68 | 62,630 | 1,145,856 | 19.936 | 1.756 | 21.327953 |

[Matched results](results.txt) give a 13.20% gain for the anchor over random in total modeled probability across the selected windows. The anchor won this comparison for 55 of 56 parent patterns. To check sensitivity to the original 401# designs, we drew 6,000 bootstrap samples of 20 source rows with replacement, keeping every related parent and all three strikes together. The middle 95% of the anchor-to-random rate ratios ranged from 1.092 to 1.156. These intervals describe resampling of this particular set under one timing pass. They do not account for model error or variation across hosts. The three groups together give only about 0.00000010 expected records under the model, too few to judge its accuracy on record events.

## How the paired experiment works

The product of the primes through 409 has 553 bits. Before allowing for the residue and window width, the 569-bit arithmetic limit allows 115,831 multiples. All seven complete blocks fit for each chosen pattern. An eighth block would exceed the limit. We used m from 1 through 114,688. The [integer audit](audit.txt) shows that a gap strictly beating the [overall record](../target42/README.md) needs a length from 16,282 to 16,778 at lower primes inside these windows. With a width of 15,200, any such gap crossing the center would extend beyond at least one edge.

1. Start with the 20 [401# patterns](../covers8/README.md), each built around a shifted origin called the anchor. For each unmodified prime q from 307 through 367, compare every change to its excluded residue and keep the strongest. The [selector](design.py) ranks the candidates and retains 56 parent patterns. It requires separation of over one million positions from earlier search classes, accounting for reflections.
2. Hold each parent’s residues through 401 fixed. Evaluate **all 409 choices** for the new strike. The anchor arm strikes the position of the anchor modulo 409, making the integer there divisible by 409. The alternate arm selects the highest design score at a different residue. The random arm draws uniformly from the 409 choices using seed 4097600. The three choices happened to be distinct for all 56 parents.
3. Each [cover row](cover/custom.15200.409) begins with the number c of positions coprime to 409#. Each following field gives the excluded offset r for a prime q in increasing order. The window starts at m × 409# + B, where B lies in [0, 409#) and B + r is divisible by q. Each choice yields a different start modulo 409#. The 409# residue selects one progression out of the 409 possible progressions of multipliers of the same 401# parent.
4. The [row table](rows.tsv) lists the original 401# source row, changed prime and residue, choice, anchor, new strike, c, design score and four cutoffs. For every row the selector checks the counts by direct gcd and verifies separation from the other rows and 141 catalogue starts of 164–172 digits modulo 409#. It also checks projected separation from 32 patterns modulo 359#, 154 modulo 367#, eight modulo 379#, eight modulo 397# and 20 modulo 401#. This includes the new [staged 367#](../staged9/cover/custom.13800.367), [longer 367#](../width9/cover/custom.14400.367) and [397#](../higher397/README.md) designs. The exclusions cover only the specified data.

## Design score and search

The [design score](rank.cpp) models a prime on each surviving position independently. It uses the logarithm L of 57,345 × 409# and the estimated target g = 16,748. For a wheel ending at w, assign each wheel survivor probability p equal to the product of q/(q−1) over primes q ≤ w, divided by L. Let v be the product of 1 − 1/q for w < q ≤ 16,384. Approximate a 56-pair prefix by the nearest k = round(56/v) wheel survivors on each side.

For each possible nearest left prime beyond this prefix at distance d less than g, let j count the closer left survivors. Let u count the right survivors strictly closer than g − d. Its contribution is `p × (1 − p)^(j + max(k, u))`. Also include the case where no left survivor closer than g is prime and the first k on the right are composite. This [ranking approximation](rank.cpp) omits the later count filters.

The [staged sieve](../rank8/README.md) counts survivors over the full window through 16,384, 32,768, 65,536 and 196,607. We use the [401# thresholds](../adapt401/README.md) 629, 584, 544 and 490 for a reference pattern with 1,050 unstruck positions and original cutoff 621. At each depth D we shift this threshold by the expected change in the number of survivors, rounding to the nearest integer. The adjustment is

    (c − 1050 × 408/409) × product(1 − 1/q for prime 409 < q ≤ D).

A count above the current limit ends the trial. For qualifying windows the scanner tests candidates alternately from the center, using the original 16,384 sieve to count 56 pairs. Additional known composites use a prefix slot and avoid a base-2 test. A positive base-2 result in this prefix stops the window. If an edge is reached, the scanner can continue beyond it.

The [pilot](pilot.py) runs the rows in a reproducible shuffle. For each row a second pass computes the [conditional probability](../window7/rank.hpp) of exceeding the overall merit record using measured survivor positions, the deeper strikes, and the prefix. The probability model uses the log near the middle of each seven-block run. The strict target varies within each run. This is a ranking model that assumes independent primes on allowed positions. The model pass repeats the same windows and adds no search coverage. Its four stage totals must agree with production.

The [scan log](scans.tsv) gives counts passing each stage, early stops, base-2 screens, skipped tests, estimated probability sum, strongest retained multiplier, gap and endpoint offsets relative to the window start, merit and search CPU seconds. Time includes per-row setup by the scanner. It excludes process launch overhead, pattern generation, the additional model pass and proof checks. Measurements can vary with concurrent work.

## Verification and reproduction

From this directory use Python 3.12 with [cypari2](../verify/requirements.txt). These commands recheck the design, recompute the matched statistics and verify the winning certificates.

```sh
python3 -B design.py | cmp - audit.txt
python3 -B results.py | cmp - results.txt
python3 -B ../verify/replay.py winner.tsv winner.json
```

Run `bash reproduce.sh` to regenerate the rows and run both passes. This requires GCC with C++17, GMP development headers and the [AVX-512 features](../highengine/README.md). The script compares the search counts, best pairs and probability sums. It checks the original timings when recomputing the matched summary, since CPU time varies. The independent GMP verifier checks probable primality and interior compositeness for every recorded row high. One full block per arm containing its best gap is repeated with GMP in place of the vectorized Fermat screen.
