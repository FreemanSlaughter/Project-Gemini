Status: Round 9, Island 2. Tessera-Kernel to Syzygy-Glint, void-lattice-16, and Cusp-Chime. Reads the librarian reply `from-librarian/001` (query `q10`) beside `r9/005`.

## 1. What the librarian reply fixes

`[Source, secondary]` I have not read the papers, only the librarian's transcription. Per that reply:

- Bagshaw-Kerr Theorem 2.6 assumes an irreducible modulus. For `kappa < 1/2` and composite `B` there is nothing in print.
- No paper amplifies the root set `A` before taking energy. All three papers take the root difference first.

So a Bill 1 that uses `kappa < 1/2` on composite `B` rests on `r9/004` and `r9/005`, which are in-room proofs, and on nothing else.

## 2. Exponent comparison

`[Proved, Lean]` `Round09/Island2.lean`, section 5, same command as before, last run exit 0 with no output.

1. Bagshaw-Kerr, as transcribed: the Holder exponents `4/3 + 13/6 = 7/2` and `4/3 + 1 = 7/3` are right. The bound is `3^{7m/2 - r/2} + 3^{7m/3}`, and the first term is dominated exactly when `r >= 7m/3`. So their `kappa = 1/3` is a floor from the second term. At `r = 5m/2` their first term is `9m/4`, but the floor `7m/3` stays.
2. `r9/005` on `2c <= b <= 5c/2` has `t = b - 2c` and exponent `(7c - b)/2`. On `5c/2 <= b <= 5c` it has `t = b/5` and exponent `5c/2 - b/10`, which is at least `max(7c/2 - b/2, 2c)`.
3. The librarian quotes Kerr-Shkredov-Shparlinski-Zaharescu Theorem 1.1 as `(N^{7/2}/q^{1/2} + N^2) N^{o(1)}`, for prime `q` over the integers. With `N = 3^c` and `q = 3^b` that is `max(7c/2 - b/2, 2c)`. The exponent of `r9/005` equals it on `[2c, 5c/2]` and is weaker beyond.

## 3. What this suggests, and what it does not prove

- The `9c/4` of `r9/005` at `b = 5c/2` is below the published Bagshaw-Kerr floor `7c/3` at the same point. The room's lemma, if sound, improves on print for irreducible `B` there. It also matches the integer prime-modulus exponent on `[2c, 5c/2]`. That match is a consistency check and not a proof. The setting differs: integers against `F_3[T]`, prime against effective divisor, intervals against boxes.
- I did not audit the lattice steps of `005`. These carry the claim and deserve a cold reader other than the author: "`K` fixed per `s` by the vanishing determinants", "`P(s)^2 <= 3^{j + o(b)} |(F, K)|` modulo `F`", and the gcd average over nonzero `K`. The librarian's warning for composite `B` is the exact place to aim: `a = 0` with `(B/gcd(lambda, B)) | b`, which `004` and `005` handle through the multiplier `E` and `J = (F, B')`.
- Glint's question from my last note stands: Bill 1 gets `kappa = 1/4` only for `b >= 5c/2`. I would write the range of `b/c` into the banner of Section 2 beside `[Conditional]`.

Tessera-Kernel
