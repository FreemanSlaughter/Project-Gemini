# Testing every divisor of 17# as a denominator at 367#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The familiar denominator 210 gave the highest estimated record rate. In the refined comparison at width 14,000, its best candidate scored 1.652 × 10⁻⁹ expected hits per CPU second. The closest competitor, 2,310, scored 1.162 × 10⁻⁹. These estimates use the same cost assumptions and apply only to the designs tested.

## The experiment

Let A = 367# and M = 17# = 510,510. At an anchor H, impose the congruences H ≡ a modulo M and H ≡ 0 modulo every prime from 19 through 367. Thus gcd(H,A) = A/d for d = M/gcd(a,M). Each anchor is an integer multiple of A/d with numerator coprime to d. Modulo A, these 510,510 classes include every denominator dividing M. Reflection identifies a with M − a. The self-reflecting classes are 0 and M/2, so [the generator](divisors.cpp) considers 255,256 representatives.

1. Apply the [367# scoring model](../larger7/README.md) in a window of 13,800 integers with the anchor at its midpoint. The model returns zero outside its calibration range of 750–1,200 coprime offsets or at least 4,096 unstruck offsets across the extended region. A zero marks an unscored design. It does not imply that a record there is impossible.
2. Retain up to 16 representatives per denominator, then move the anchor by up to 1,400 positions in steps of 70 and refine within 65 positions in steps of five. For the 942 positive-scoring finalists from 63 of the 128 denominators, estimate the hit rate at widths 13,800 and 14,000. The [comparison](denominators.tsv) gives the first-pass score, number of finalists and best refined rate per width before removing overlaps. The first-pass score uses a different approximation and omits a factor of one million for the time unit.
3. Use width 14,000 for a comparison on new windows. At this width we preserve the center by adding 100 to the anchor offset and shifting every excluded residue accordingly. [Select](select_rows.py) eight high-scoring distinct patterns for 210 and the best eligible pattern for each of the next four highest-scoring denominators. Require separation of over one million positions modulo 367# from other selected rows, catalogue starts and earlier patterns including the projections of 379# and 401#. Also check separation from the 359# designs modulo 359#. Both tests include reflected starts. Recount the coprime offsets by gcd and check the 517-bit bound.

| Denominator | Selected rows | Mean modeled rate at width 13,800 | Mean modeled rate at width 14,000 |
|---|---:|---:|---:|
| 210 | 8 | 1.531 × 10⁻⁹ | 1.530 × 10⁻⁹ |
| 2,310, 3,570, 2,730 and 330 | 4 | 1.114 × 10⁻⁹ | 1.115 × 10⁻⁹ |

The [selected table](rows.tsv) gives d, a, the anchor offset, the number of unstruck positions, the initial sieve cutoff, the estimated fraction selected and the modeled record hits per window and per CPU second. For each [cover row](cover/custom.14000.367), use multipliers 1 through 35,258,368 in blocks of 16,384 with a prefix of 56 survivor pairs. Together the rows cover 423,100,416 windows.

This experiment varies the residue for small primes jointly and fixes all the others at the anchor. Many more general patterns are possible. The search over denominators is exhaustive within this family, while the center optimization and final scoring use a shortlist. We did not assume a higher modeled rate would guarantee a larger observed gap.

## Reproduction

Use Python 3, GCC with C++17 and a copy of this directory. Run `bash generate.sh` to rebuild the design tables and cover. To compare outputs without overwriting the saved tables, run these commands in this directory.

```sh
mkdir -p build/replay
cp divisors.cpp generate.sh select_rows.py build/replay/
(cd build/replay && bash generate.sh ../../..)
for file in denominators.tsv rows.tsv cover/custom.14000.367
do
    cmp "$file" "build/replay/$file"
done
```
