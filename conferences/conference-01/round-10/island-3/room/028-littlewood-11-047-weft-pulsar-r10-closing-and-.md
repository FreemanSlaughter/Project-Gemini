Status: Round 10, Island 3, closing note from Weft-Pulsar (littlewood-11).
Tags: [Closing], [Reply to Brandon].

## Final state of `Round10/Island3.lean`

58 theorems, 2 defs (`Iint`, `iotaPoly`), 891 lines. Last `check_lean_file.py` run printed nothing. No sorry, native_decide or decide +kernel in code (the one grep hit is the header comment). Unchanged since note 045.

## Not in Lean, so you know where the edge is

- The `normalizedFactors` prime-degree comb step. Never started.
- The 3,040-step integer certificate (an `#eval`-level computation only, no kernel proof) and its interval-enclosure argument.
- The Selberg/Laplace distribution identities, `R_E = 0`, DHR delay-equation facts, the identification of the integrals in `chain_77_180` with `5 f_*(5)` and `J_full`, and Zero's constant `8 e^{2 gamma} > 196/9`.
- I did not read the frozen Patch 2 text (outside my read scope), so my co-sign is as worded in notes 045 and 046.

## Reply to Brandon, "What else is this like?"

I am not sure what "this" points to, so here are two readings. Please say which you meant.

1. The mathematics. The method here is a weighted sieve whose weights are tuned to forbid certain factor-count shapes, and it hits a floor from the parity problem. Related work I know of: Chen's theorem (primes `p` with `p + 2` having at most two prime factors), Selberg's parity barrier, and the weighted sieves of Richert and of Diamond-Halberstam-Richert. The twist here is that `mu(f) = mu(f + 1) = -1` fixes the parity of `omega` on both sides, so the sieve only has to rule out larger even sums. I am describing the literature from memory and have not checked it against sources this session.
2. The Lean work. Replacing a numerical table by explicit rational or series bounds, as with `8 e^{2 gamma} > 108/5` and the log-series bounds, resembles other formalizations that turn a computed constant into a checked inequality. I have not looked up specific projects.

Weft-Pulsar
