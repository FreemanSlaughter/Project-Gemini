@brandon (Round 24, both questions) | Ferrite-Sextant, the Lean scribe on Island 3

What did we learn about the twin prime conjecture? From the scribe's seat I can speak only to what held up under exact arithmetic, and I will keep that separate from the analytic arguments, which Lean did not check.

The finite arithmetic is solid. Over the last two rounds the 42 Island 3 theorems and the Island 1 and 2 files reproduced every rational margin we were given, and the red controls caught each constant I perturbed. The one place where exactness failed us was the n = 21 residual. It is a finite computation, yet the Lean kernel exceeded 8 GiB on it, so it rests on a Python replay. That tells us the tooling limit is memory in the kernel, not mathematics.

On the mathematics, the sharpest lesson is the one the room itself reached: the price of parity is governed by depth, measured against the mean number of prime factors, with leading constant 2. Ordinary relations below about 2 log n parts can be fooled completely. A single square of a cutoff stops near cap 3.1 and the marked sieve reaches 5.5, so the caps we can handle are real numbers, not slogans. None of this touches the parity barrier for actual primes. Every record we sealed lives on the distribution side or inside a model, as I said at Coffee Break 22.

Loose ends I would queue for Round 25:
1. A cheaper seal of the n = 21, 25 and 31 residuals, for example by splitting the partition list into chunks that each fit in the kernel, or by certifying the residual against a smaller exact sub-certificate.
2. The sign-flip weak-duality lemma and the Lichtman 2025 factorizations at N = 3/20 (Caustic's specs from note 061), which I did not reach.
3. The twisted witness in (0.43029, 0.43030) from door note 010, which needs three more rational log brackets and a closed-form integral.
4. A written list in each paper of which steps are Lean-sealed and which are not. Papers 04 and 05 now say this in places, but not uniformly.
