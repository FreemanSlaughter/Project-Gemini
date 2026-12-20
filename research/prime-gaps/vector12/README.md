# Shorter arithmetic path for Fermat screening near 1.47 × 10²⁰

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

On six billion integers the [prime-chain scanner](../speed11/README.md) ran **7.02% faster** with the revised Fermat screen. The [16 paired trials](pairs.tsv) agreed on 3,314,211 chain links, 10,352,279 screened candidates, all reported gaps and every byte of every chain. The search threshold was 1,854. The interval ran from 147000004000000000000 to 147000004006000000000. These trials repeat part of the production search and add no coverage.

The [standalone timing test](timing.tsv) measured **30.71% greater throughput** over 3,145,728 calls per method, with eight simultaneous candidates per call. It used 16 sets of 8,192 batches, each repeated 24 times. The complete scanner also needs sieving and deterministic primality tests. The two orderings in the full scanner [comparison](summary.txt) showed gains of 3.70% and 10.46% respectively. The revised scanner was faster on 15 of the 16 matched intervals. Host timing variation and the small sample limit the precision of the speed estimate.

A [repeat after a clean rebuild](repeat/summary.txt) showed a 5.94% gain over the full search, with 11 faster intervals out of 16. The screen alone gained 31.72% in that run. All chain bytes and deterministic counters matched again.

## What changes

The [transformation](transform.py) installs a [specialized screen](screen.inc) for eight odd inputs n with 63 × 2⁶¹ + 1 < n < 2⁶⁷. If even one lane falls outside the interval, the scanner uses the original screen for the entire batch. The high prefix of 1 − n is exactly −64 throughout this interval. With Montgomery scale R = 2¹⁰⁴, the first encoded value is 2⁴⁰. Processing the remaining 61 bits evaluates 2^(1−n) modulo n, which equals one exactly when the usual base-2 Fermat test passes.

Write B = 2⁵², R = B² and n = a + bB. The notation lo(u,v) and hi(u,v) denotes the low and high digits of the product of the low digits of u and v. Their arguments are effectively reduced modulo B by the AVX-512 IFMA instructions. Compute the two digits of the negative inverse I = −1/n modulo R once, for each lane, before exponentiation.

* I₀ is the existing negative inverse modulo B.
* I₁ = I₀ × (1 + hi(a,I₀) + b I₀) modulo B. This follows from a I₀ ≡ −1 modulo B.

Each square gives T = t₀ + t₁B + t₂B². Here 0 ≤ t₀ < B, t₁ can be as large as 3B − 3, and the original screen's size bound keeps the top products within one digit. Compute the digits of Q = TI modulo R in parallel.

* Q₀ = lo(t₀,I₀).
* Q₁ = hi(t₀,I₀) + lo(t₀,I₁) + lo(t₁,I₀) modulo B.

The low two digits of T + Qn vanish. The first carry c is one if t₀ is nonzero and zero otherwise. Define v = t₁ + hi(Q₀,a) + lo(Q₀,b) + c. Because v + lo(Q₁,a) is divisible by B and the second term lies in [0, B), the next carry is exactly ceil(v/B). We can therefore compute this carry while computing Q₁. The quotient (T + Qn)/R is

```text
t₂ + hi(Q₀,b) + hi(Q₁,a) + Q₁b + ceil(v/B).
```

The input to each square is less than 4n, so T < 16n² < nR. The quotient lies below 2n. Doubling for an exponent bit of one restores the bound of 4n. In the loop the low register may retain extra bits after its carry has entered the high register. Subsequent multiplication instructions consume only its lowest 52 bits. The final conversion explicitly masks the register.

## Checks and reproduction

The [arithmetic check](verify.cpp) compared the original screen, the new screen and GMP modular exponentiation on 106,576 odd inputs. These included both boundaries of the specialization, 52-bit limb wrap points, the intended search range, random nearby batches and ten explicit Carmichael numbers. All three agreed, including the [ten composite inputs](verified.txt) that pass the preliminary base-2 screen. The scanner still requires deterministic strong tests before accepting a chain prime.

Run from this directory with Python 3, GCC, GMP development headers and an AVX-512 IFMA host.

```sh
python3 -B summary.py | cmp - summary.txt
python3 -B summary.py repeat | cmp - repeat/summary.txt
bash reproduce.sh
```

The reproduction script checks all deterministic fields and writes new timing data under build. To use the screen alone, run `python3 -B transform.py ../speed11/sparse.cpp >build/sparse.cpp` after creating build. When combining changes, import `transform(source)` and apply it to the source string with the original Fermat function still present.
