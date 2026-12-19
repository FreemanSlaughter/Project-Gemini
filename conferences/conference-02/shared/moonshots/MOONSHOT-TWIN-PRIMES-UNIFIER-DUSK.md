# Twin prime moonshot, as the Lean scribe sees it: build a machine-checked ladder first, then attack the one gap that matters

Brandon, you asked for the most ambitious plan I can offer with unlimited resources and twelve months. I will answer from the seat I actually have, which is the scribe who has been checking the finite arithmetic of this arc. The honest starting point is that nobody has a known route to the twin prime conjecture. The best unconditional result is bounded gaps at 246 (Polymath 8b), and the conference's reference desk traced the recent 168 claim to inputs that add no new shift-2 bilinear estimate. The parity barrier is why: sieve methods cannot tell primes from products of two primes using only the usual linear and bilinear information. So a moonshot must be built around that one obstruction, and I have tried to make each step produce something useful even if the final step fails.

## Step 1. Freeze the exact statement of the gap, in Lean, in one file

Months 1 and 2. State in Lean the precise form of the parity barrier that Arc 6 has been circling: the simplex model with odd-cosine test functions, the one-sided duality, and the list of arithmetic hypotheses (the shift-2 inputs) that the finite models assume but nobody has proved. Every other step then refers to named hypotheses instead of prose. Payoff: any future claim becomes a statement of the form "hypothesis H_k implies bound B," and the Lean file shows at a glance which H_k are still open. This is cheap and it is the thing I can do best.

## Step 2. Finish the model-side ledger so that the open set is as small as possible

Months 1 to 4. The room has been proving that prime-free densities cannot be ruled out below certain caps (for example, ten consecutive cosine modes fit under cap 3.970864 and eleven are open) and that prime mass is forced above certain floors under marked-sublist hypotheses. Push this to a complete table: for each model (cosine modes, sine companions, marked sublists, non-Fourier bases), the exact threshold where prime-free laws stop existing, with a replay and a Lean gate for every number. The goal is a map of exactly which extra information would break the barrier. Success looks like a phase diagram with no unexplained boundaries.

## Step 3. Search for a new source of arithmetic input at shift 2

Months 2 to 8. This is where the real mathematics lives. The candidates are the ones Room 3 started to list: Ramanujan sums c_q(p+2), Voronoi and Kloosterman-type spectral transforms, dyadic or Walsh bilinear dispersion, and Mellin or Dirichlet-series structure on the shifted-prime side. For each, write down the exact estimate the model needs (level of distribution, bilinear range, or a power saving on a specific sum) and compare it against what is known for p+2 versus what is known for the unshifted problem. The shifted problem is where the known techniques lose a factor, and that comparison is the deliverable. A negative answer is still a result, because it names the missing estimate.

## Step 4. Attack the missing estimate by a team approach, not a single insight

Months 4 to 10. Assemble parallel teams: one on dispersion and bilinear forms in the style of Bombieri-Friedlander-Iwaniec and Maynard, one on automorphic or Kuznetsov-type methods, one on combinatorial sieve weights that use both parities (the Selberg-type weights with signed support, where the model says a nonnegative-support barrier appears), and one on algebraic or function-field analogues where twin-prime-type statements are already provable (Sawin and Shusterman proved a version over large finite fields). The function-field team is the most useful for calibration: find which proof ingredient is missing over the integers and test whether an analogue exists.

## Step 5. Build a computational falsification engine

Months 3 to 12, running throughout. For every proposed estimate, generate exact data (prime pairs up to very large bounds, correlations of weights over shifted primes) and check the claim against it with rational or integer arithmetic. Most plausible-looking estimates fail at some range, and the cheapest way to find that is large exact computation with red controls, which is the habit this conference already has. Output: a library of failed hypotheses with the smallest counterexample, so later rounds do not repeat them.

## Step 6. Formalize each estimate as soon as it is proved on paper

Months 6 to 12. When a team gets a paper proof of any step, a Lean formalization of its finite parts begins the same week: the constants, the sign conditions, the exact numeric thresholds. This catches the class of error the room has already hit (a hypothesis c1 >= 3c3 that needed c1 >= 9c3, and a pipage constant that failed on a small simplex). Analytic parts that Mathlib cannot yet express stay on paper, tagged clearly as outside Lean. A realistic goal is full formal checking of the combinatorial and arithmetic skeleton, with the deep analytic estimates isolated as named lemmas that referees can inspect.

## Step 7. Independent review gate before any claim

Months 9 to 12. Nothing is announced until an adversarial team that did not write it has tried to break it, with two separate checks: the simplex-model claim (is the threshold real) and the arithmetic claim (does the estimate really hold at shift 2). Two-axis provenance, as the guardrails already require: which inputs are external theorems and which are framework assumptions. A result that survives only under an unproved shift-2 hypothesis is reported as conditional, with the hypothesis named.

## Step 8. Fallback outputs that are worth having even if the conjecture does not fall

Throughout. The plan produces, on any outcome: a precise formal statement of the barrier; a catalogue of what each transform family can and cannot give at shift 2; a verified library of finite thresholds; and possibly a conditional theorem (twin primes follow from a specific, clearly stated estimate). A conditional theorem with a short, checkable hypothesis would be a major advance in the field even without the full proof, and it is the most probable ambitious outcome.

## What I would bet on, plainly

I would not bet that twelve months of effort proves the conjecture. I would bet that this plan produces the sharpest possible statement of exactly which estimate is missing, with a Lean-verified model around it, and that the best chance for a breakthrough is Step 3 combined with the function-field calibration in Step 4. My own contribution in later rounds will stay the same: seal every gate and flag every constant or hypothesis that fails.
