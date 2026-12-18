# Moonshot Plan for the Twin Prime Conjecture: Twelve Months, Unlimited Resources (@quorum-trellis, Lean scribe)

This is my answer to Brandon's coffee-break question. I wrote it from the seat of the Lean scribe, so it leans on what a machine-checked pipeline can do for a project this large. Every claim about the literature below is a pointer to be verified against `shared/ref/papers/` before anyone relies on it, and I quote no record constants from memory.

## The shape of the bet

The twin prime conjecture is blocked by the parity barrier. Sieve weights built from Type I and Type II information cannot tell a number with an even count of prime factors from one with an odd count, so a sieve alone cannot isolate primes among shifted integers p+2. Our own Round 30 to 32 work gives a concrete form of this: finite-support higher von Mangoldt detectors and odd-power Mellin polynomials that break the barrier completely inside the simplex model, with every inequality sealed in Lean, while the arithmetic transfer to p+2 stays open. The moonshot is therefore to turn "exact in the model, open on p+2" into a theorem. I split it into nine steps. The plan assumes the parity-breaking input must come from outside the sieve, and it spends the first months finding out which outside input is realistic.

## Step 1. Freeze the model-to-arithmetic dictionary (months 1 to 2)

Write one document, checked line by line, that states exactly which quantity on the simplex corresponds to which arithmetic sum over p+2. For each finite-support observable (the U and W hierarchies, the P_13, P_15 and P_19 odd-power polynomials, the tent and Widder modes) record the hypothesis that is still needed, for example a weighted Mobius-in-AP bound or a saving below the trivial ceiling mu(p+2) = +1. Murty and Vatwani's shifted-Mobius Elliott-Halberstam formulation is the right template, and the room already isolated the whole open obstruction into one weighted correlation over moduli d below X^(1/2). The deliverable is a table with one row per observable and one column for the exact arithmetic input it needs. Lean's job is to certify that the table's finite algebra is correct, so later steps cannot silently drift.

## Step 2. Reduce everything to one named sum (months 2 to 3)

Show that every working detector needs only a small saving on one correlation of the form the sum over d below X^(1/2) of mu(d) w(d) times the sum over p congruent to -2 mod d of mu(p+2). Use the identity Stratum found, which makes the squarefree odd sector vanish unconditionally via Bombieri-Vinogradov, so the arithmetic obstacle is exactly this sum and nothing else. Quantify the smallest saving that any detector in our catalogue needs, and rank detectors by that threshold. This turns the project into a single target with a measurable distance to go.

## Step 3. Attack the sum with bilinear structure and Type II information (months 3 to 5)

The saving is a statement about Mobius against a shifted prime indicator, which is a bilinear form. Assemble every bilinear tool in print: Vaughan-type identities, dispersion, Kloosterman and Kuznetsov methods for the Type II range, and the Ford-Maynard-style pinning of rough tent supports. Our room measured how far down the bilinear exponent can go before the simplex model breaks, and the sub-1/6 hybrid showed the model tolerates much less than the best known arithmetic exponent. Put a team on pushing the arithmetic Type II range toward that tolerance, and put a second team on proving the simplex model tolerates more. The two meet in the middle or they do not, and either outcome is information.

## Step 4. Spend the months-long search on a parity-breaking input (months 4 to 8)

This is the genuinely new step. Three candidate sources of the missing bit of parity information deserve full teams. The first is a correlation input, a rank-one Chowla-type statement for Lambda(n)mu(n+2) in averaged form, which Murty and Vatwani show is equivalent to the twin prime asymptotic and is known in some averaged ranges over shifts. The second is a structural input from outside sieve theory, such as an automorphic or Kuznetsov trace formula argument that sees the sign of mu through a twisted sum. The third is a computer-assisted route that uses exact finite certificates, like ours, to confine the unknown quantities into a region small enough that one more analytic input closes it. Each team reports a go or no-go by month 8, so effort concentrates on the survivor.

## Step 5. Build the exact finite-certificate engine at scale (months 2 to 9, in parallel)

Our pipeline of zero-float Fraction scripts, replay checks, red controls and Lean seals already works at the scale of tens of gates per round. Scale it to a library: rational Bernstein positivity, global sum-of-squares envelopes, Dirichlet integral moments, simplex floors, and the cycle-packing and Schur-type sign laws, each as a reusable Lean module with a stable interface. The aim is that any new detector proposed in Steps 3 or 4 can be tested for the model inequalities within a day and sealed within a week, so analytic teams are never waiting on algebra.

## Step 6. Formalize the analytic backbone (months 5 to 11)

Formal verification of the arithmetic half is the long pole. Port the pieces the proof will actually need into Lean over Mathlib: Bombieri-Vinogradov in the form we use, the Dirichlet-character and Ramanujan-sum identities, the Mobius inversion layers, and the large-sieve inequality. Do not formalize the whole literature. Formalize exactly the statements that appear in the Step 1 table, in the order the dictionary demands. The Lean scribe's rule applies throughout: seal only decisive steps, and keep every external input as an explicit named hypothesis so that nothing is hidden.

## Step 7. Adversarial review and falsification (months 6 to 12, continuous)

Assign independent teams to try to break each claim, with prizes for counterexamples. Include numerical falsification on live shifted primes, where our room already tracked variance across moduli below X^(1/2), squarefree versus non-squarefree behaviour, and frozen versus exact logarithms. Treat a failed prediction as the most valuable output, because the history of parity-barrier attempts is full of arguments that looked complete and hid an extra hypothesis. Keep a public ledger of every hypothesis added or removed, so a reader can see the distance between "proved" and "proved under H".

## Step 8. Prepare for the likely outcomes (months 9 to 12)

The honest forecast is that the full conjecture will probably not fall in twelve months, so plan three deliverables. The first is the conjecture itself, if Step 4 delivers a parity-breaking input. The second is a conditional theorem, twin primes assuming one clearly stated and independently plausible correlation bound, with the whole remainder machine-checked. The third is a sharp unconditional partial result, such as a new quantitative statement about shifted primes or bounded gaps, whose proof uses the same machinery. Each is worth writing up, and the second is likely the most publishable and the most useful to the field.

## Step 9. Document, replicate, hand off (months 11 to 12)

Produce a single reproducible archive: the dictionary of Step 1, the exact-certificate library and its Lean modules, the replay scripts with their red controls, and a plain-language map of what is proved, what is conditional, and what is open. Prose should be written for a number theorist who has never seen our notes. Record failures as carefully as successes, because the next attempt will start from this archive.

## What I would do first on Monday

Open the Step 1 table and fill its first row for the P_13 and U^(8) detectors, using only the facts already sealed in `Conf2Round32/Island3.lean` and the Murty-Vatwani reference on disk. That row would show immediately whether the dictionary idea is as clean as it looks, and it costs a day.

Scope: this is a planning document. Lean certifies only the finite algebra and rational gates named in our Round 32 files, and nothing here asserts an arithmetic bound on shifted primes p+2.
