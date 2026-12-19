# Recombining four residues from published prime gaps

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

Can the patterns surrounding a published high-merit gap help us choose where to look next? Recombining the four residues improved the mean of the four best design scores by 39.2% over keeping the original four together. **The published sources offered no clear advantage over random sources.** Five of ten random pools scored higher than the published pool, and six of ten pools with the same zero residues did so. These scores are model estimates before the count filter and early stopping.

| Source of the four residues | Pools | Mean score of the best four classes in each pool |
|---|---:|---:|
| Original values from the representative of each class | 1 | 4.1621 × 10⁻¹⁴ |
| Recombined historical values | 1 | 5.7953 × 10⁻¹⁴ |
| Randomized values | 10 | 5.8068 × 10⁻¹⁴ |
| Randomized while matching zeros | 10 | 5.7956 × 10⁻¹⁴ |

The [controls](controls.tsv) give equal search budgets to each recombination experiment, subject to the available unique residues and distinct-source checks. Ten replicates are enough to question the value of historical selection here. They cannot establish equivalence.

## Building new 359# classes

1. The [catalogue reader](../independent6/backtest.py) has 228 entries with listed merit at least 35 and starts of 130–180 digits. For the 90 with expression a × 337# / 210 − b, take the origin O = a × 337# / 210. Reflect O to −O if O mod 210 exceeds 105. This leaves 23 classes. Take the largest gap divided by ln(|O|) within each class as its representative. This is a design proxy for merit.
2. Keep the representative's residues through 337. For each of the next four primes q = 347, 349, 353, 359, take candidate residues −O mod q from the 90 origins. The [search](combine.py) ranks each residue by its score when applied alone after 337. It retains the best five distinct residues per prime, breaking ties by residue. A shared residue uses the smallest source gap for attribution.
3. Test combinations of four residues attributed to four distinct gaps. Across the 23 classes this evaluates 13,457 combinations. Pick the best per class and rank the winners. Shift the center up to 500 positions either way in steps of ten to minimize the count of remaining positions in 14,000 consecutive integers. Break ties by smaller absolute shift, then smaller signed shift. Use the first eight classes as the [cover](cover/custom.14000.359).
4. [Selection data](selection.tsv) give the class modulo 210, the representative gap, four donor lengths and four excluded residues measured from the unshifted origin. The count of unstruck offsets and shift refer to the final 14,000-position window. The two scores compare the original and recombined four residues at the unshifted origin. Row 5 borrows its residue at 359 from the record gap of 14,282. No prime or compositeness result transfers from a donor to a new window.

The random controls replace each of the 90 origins by an independent uniform residue modulo 347 × 349 × 353 × 359 for the last four primes, leaving the classes through 337 unchanged. Every historical winner selected the zero residue at 347 from gap 11,820. This was the only zero in the donor pools for the four primes. A second control preserves that zero and samples all other projections uniformly from nonzero residues.

## Scoring and checks

The design uses L = ln(50,000,000 × 359#), minimum even gap g = 15,010 and probability p = ∏ q/(q−1) divided by L, taking primes q through 359. Assign this same p to every unstruck position even in the initial ranking with only one extra prime. For each possible nearest left prime x from 1−g through −1, count the unstruck offsets strictly between x and x+g. Call the count c. Its contribution is p × (1−p)^c. Add the probability of no prime on the left within g−1. This assumes independent prime events and is a ranking heuristic. The [checker](controls.py) reverses the direction, rebuilds each class by congruences, computes survivors by gcd and checks the shifted rows and unshifted scores.

The [second ranking](rates.tsv) uses the [conditional model](../filter5/README.md) on 196,608 multipliers per row starting at 45,000,000. It tries a 13-point grid of count cutoffs around the predicted mean minus 30 with K = 56. The cost model assumes 0.50 microseconds per window plus 7.1 microseconds per logical screen. The highest four predicted rates came from rows 1, 2, 4 and 5. These became group k. The calibration windows for those four rows are part of the production range. The score columns sum modeled probabilities for the overall record, 30.18803 and 24. They are not observed counts.

## Reproduce

Use Python 3.12 with NumPy. The third command also requires the [vector engine](../highengine/README.md) and GMP. Run in a working copy of this folder. The first command rewrites the cover. Minor floating-point differences are possible.

```sh
python3 -B combine.py | cmp - selection.tsv
python3 -B controls.py | cmp - controls.tsv
python3 -B rate.py | cmp - rates.tsv
```
