# Faster strong tests for prime chains

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The [subtractive square](strong.inc) increased end-to-end throughput by **4.02%** in a standalone comparison with the [original scanner](../speed11/README.md). A second version with a different dependency order gained **4.35%**. The difference between these gains is too small to justify selecting a method on this comparison alone. All three kernels produced identical chain bytes across **4,800,000,000 integers**, with 2,651,406 links and 8,281,416 preliminary tests each. These are repeated measurements of existing coverage, with no new gap claim.

## Arithmetic

The chain scanner proves each selected prime in this range using twelve deterministic strong tests. Its vectors hold Montgomery residues. The input n is odd and below 2⁷⁰. Put B = 2⁵² and R = B². For an operand X before a square, we have 0 ≤ X < 74n, since a value below 2n may have been multiplied by any of the bases through 37. Thus X² < nR. Let

```text
Q = (X² × n⁻¹) mod R
Y = n + (X² − Qn) / R
```

The quotient is integral by construction, and 0 < Y < 2n. Y represents the desired square in Montgomery form. The two bottom limbs of X² − Qn cancel exactly. We compute the signed carries with arithmetic right shifts by 52 bits. This avoids a separate correction for the carry from adding two nonzero low limbs.

Write X = x + By, n = a + Bb and Q = q₀ + Bq₁. Each limb belongs to [0, B). Here y < 2²⁵, so y² fits in a single 52-bit limb. With lo and hi denoting the low and high halves of a product of two 52-bit limbs, the square has coefficients

```text
l = lo(x,x)
h = hi(x,x) + 2 lo(x,y)
u = y² + 2 hi(x,y)
```

These represent X² exactly as l + Bh + B²u, even if h ≥ B. For v = n⁻¹ mod B, the default version uses

```text
q₀ = lo(l,v)
m  = h − hi(q₀,a) − lo(q₀,b)
q₁ = lo(m mod B,v)
z  = u + a − hi(q₀,b) + floor(m/B) − lo(q₁,b) − hi(q₁,a)
Y  = (z mod B) + B × (b − hi(q₁,b) + floor(z/B))
```

The signed intermediates remain below 6B in absolute value, well within a signed 64-bit lane. For the alternative `PARALLEL_INVERSE` build, write n⁻¹ mod R = v + Bw. The vector computes w = −v × floor(nv/B) mod B once per modulus. Then q₁ = (hi(l,v) + lw + hv) mod B can be evaluated independently of the first subtraction. The IFMA instructions use only the low 52 bits of each multiplicand. Both versions keep the original Montgomery conversion and the same twelve bases.

## Measurements and verification

The [trial](trial.tsv) takes 400 million integers starting at each of twelve points 100 billion apart, beginning at 147000002000000000000. These intervals are inside the previous [maximal-gap search](../maximal11/README.md). The gap threshold is 1,854. Each of the six execution orders appears twice. The [benchmark](bench.py) checks all emitted candidates, encoded chain bytes and deterministic counters. The times use the scanner's CPU clock and exclude the external comparisons.

The [summary](summary.tsv) gives aggregate throughput gains and sensitivity to dropping each interval. Subtraction was faster on nine of twelve rows, and the parallel variant on ten. Omitting one interval gives gains of 2.55% to 5.73% for the default kernel and 2.69% to 6.65% for the alternative. Timing depends on the host and concurrent workloads. Simultaneous changes to the sieve or scheduling need their own timing comparisons.

The [arithmetic test](check.cpp) checks the output range and congruence directly with GMP on 131,072 squares, including boundary values, mixed moduli and operands up to 74n − 1. Both builds also passed the original strong-test, Fermat and sieve [controls](checks.txt).

From this directory run `python3 -B summary.py | cmp - summary.tsv` for an inexpensive check. For full reproduction on a Linux x86-64 host with GCC, GMP and AVX-512F/DQ/IFMA, run `bash reproduce.sh`. It compares deterministic fields and writes new timings under build.
