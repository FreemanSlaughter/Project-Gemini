# An independent proof of the 2,818 gap and its place in the search model

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The two endpoints in [check.txt](check.txt) are consecutive primes with merit **27.231342222589**. The start is earlier than Spielaur’s 2015 entry in the frozen list, increasing merit by 2.147579%. This proof makes no claim that the new start is the first occurrence.

## Reconstructing the window

The [Python verifier](supplement.py) reconstructs the second row of the 97# cover by imposing congruences one at a time. At multiplier 379,857,900 the lower prime is 678 integers before the window and the upper prime is at offset 2,140. The window contains 2,820 integers and has its midpoint at offset 1,410. The distances from the midpoint to the two primes are 2,088 and 730.

Sieving through 7,000 leaves 130 candidates in the window, below the cutoff of 137. There are 71 on the left and 59 on the right. All 71 on the left are composite, so the search needs its fallback beyond the window. There are 26 surviving positions on the right before reaching the upper prime. Thus the pair survives the 13-pair early stop. The verifier checks every interior integer directly, finding 2,679 proper divisors and 138 base-2 Fermat failures.

## Proving primality from n + 1

The verifier includes a complete recursive factorization of n + 1 for each endpoint and each required large factor. At n below 100,000,000 it uses trial division through the integer square root.

For a larger n, the certificate supplies d with gcd(n, 2d(1 − 4d)) = 1. Let u(k) be the coefficient of X when Xᵏ is reduced modulo X² − X + d and n. The tests require u(n + 1) = 0 and gcd(n, u((n + 1)/q)) = 1 for each distinct prime q dividing n + 1. Polynomial squaring computes these Lucas sequence terms using integer arithmetic.

To see why this proves primality, take any prime r dividing n and consider the roots α and β of the quadratic over a splitting field modulo r. They are nonzero and distinct by the gcd condition. Then αᵏ − βᵏ = (α − β)u(k). The tests therefore force α/β to have order exactly n + 1. The r-th power map fixes each root or exchanges the roots, so the order divides r − 1 or r + 1. Consequently r ≥ n, which forces n to be prime.

## Replaying the target selection

The exact-length model in `rescue7` counted the 2,818 gap as eligible in all 32 multiplier strata. On row 2 it ranked 19th among 440 lengths with eligible placements, outside the twelve reported in the original summary. Its 31 possible placements contributed 1.328468% of the modeled probability of improvement for that row. The actual pair accounts for 2.303005% of that contribution.

The model’s approximate prefix requirement was 25 wheel survivors strictly between each endpoint and the midpoint on its side. This placement had 222 on the left and 66 on the right. These counts precede the sieve through 7,000. The model approximates the conditional chance of passing the count cutoff for this placement at 23.37%. These weights are heuristic, and one discovery cannot validate those probabilities.

## Replay

With Python 3.12, run from this directory inside the prime-gaps tree. No compiled software or third-party library is required. An optional first argument gives the root of the prime-gaps tree when the script is stored elsewhere.

```sh
python3 -B supplement.py | cmp - check.txt
```
