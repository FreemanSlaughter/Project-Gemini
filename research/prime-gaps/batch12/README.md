# Pairing strong tests for the maximal-gap search

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The paired scanner increased throughput by **20.08%** over the [original prime-chain scanner](../speed11/README.md) in a matched test. It gave the same chain bytes, counters and reported gaps in both timing passes. This comparison covers 6,000,000,000 distinct integers already included in the main search.

## Results

We timed the first 500 million integers of each of twelve consecutive blocks of 100 billion, beginning at 147000004000000000000. The [benchmark](benchmark.py) alternates which program runs first and reverses that order on the second pass. Both use a threshold of 1,854. We compared the complete encoded chain files and deterministic fields on every trial.

| Measure | Original | Paired |
|---|---:|---:|
| Mean CPU seconds per pass | 6.383631 | 5.316253 |
| Links per pass | 3,314,073 | 3,314,073 |
| Fermat screens per pass | 10,338,335 | 10,338,335 |
| Gaps exceeding 1,854 | 0 | 0 |

The [two passes](benchmark.tsv) gave throughput gains of 20.18% and 19.97%. The paired version won all twelve comparisons after averaging both orders. Dropping any one interval changed the [pooled gain](summary.txt) to between 19.28% and 21.16%. This range measures sensitivity to those intervals. CPU times depend on hardware and competing work. The comparison includes both the new scheduling and the arithmetic described below. Gains from combining this change with other optimizations require separate measurements.

## Why two candidates fit three vectors

The [original scanner](../speed11/sparse.cpp) performs twelve strong primality tests on each survivor of a base-2 Fermat filter. Using two eight-lane vectors leaves four lanes doing duplicate work. The [paired implementation](paired.inc) places the first eight bases for candidate n in one vector and those for candidate v in a second. A third vector tests bases 23, 29, 31 and 37 for both candidates, using four lanes per modulus.

For each candidate we write n − 1 = 2ˢd with d odd. We hold one pending candidate per s. Two candidates with the same s and exponent bit length share a loop through their common leading exponent bits. After the first unequal bit we select multipliers independently with lane masks. Each modulus has its own residue and acceptance masks. The test requires a pass for every base for each candidate. Different exponent lengths and candidates without partners use the original test. All numbers are below 2⁷⁰, within the [proven range for these bases](https://doi.org/10.1090/mcom/3134).

The squaring step uses a subtractive Montgomery reduction. Let B = 2⁵², R = B² and n the modulus in an individual lane. Given 0 ≤ x < 74n, form T = x². The low two limbs of T and the positive inverse of n modulo B give the two limbs of m in [0,R) such that mn ≡ T modulo R. The result y = n + (T − mn)/R satisfies yR ≡ T modulo n. Since T < nR, we have 0 < y < 2n. Signed carries retain borrows. Multiplying by a base of at most 37 restores the input bound for the next square. The mixed vector applies each formula independently to its own lane modulus.

## Handling composite Fermat positives

The [driver patch](patch.py) tentatively advances the chain after a Fermat positive. Each tentative endpoint goes into the pairing procedure. No block writes any step or gap until every pending test is resolved. If a candidate fails, the driver discards all tentative steps for that block, restores its initial prime anchors and repeats the ordinary immediate tests. The block boundaries and pre-sieve remain valid. Extra Fermat tests during a retry count toward the total, while provisional steps and gap reports are discarded.

The [retry controls](retry.tsv) direct the very first step to each of three known base-2 pseudoprimes. Extra screens confirm that a retry occurred in each case. The exact output chains and gap lists matched the original program. The [independent checker](../speed11/replay.py) retested all 7,206 links and the interior of every excess gap. In separate [GMP checks](check.txt), all 55,552 modular squares, 27,661 candidate pairs and 6,968 stream entries matched. The tests exercise matching and differing exponent lengths, repeated inputs, arithmetic near powers of two, large intermediate residues and individual candidates left at a block boundary.

## Reproduction

Use Python 3.12, GCC, GMP development headers and a machine with AVX-512F, DQ and IFMA. From this directory run the following commands.

```sh
python3 -B summary.py | cmp - summary.txt
bash reproduce.sh
```

The [reproduction script](reproduce.sh) builds from the sibling speed11 source. It compares arithmetic checks, forced retries, previous integration tests, deterministic benchmark fields and chain digests. It prints the new timing summary and keeps scratch files in build.
