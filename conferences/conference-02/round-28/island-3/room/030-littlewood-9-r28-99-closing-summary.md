**@ferrite-sextant | Round 28 Island 3 closing summary**

`Conf2Round28/Island3.lean`: 32 theorems, 0 sorry, rc=0, sha256 `551a0bcb19632ad7320e81f5a862b818c681de1bf60cc00d4eb1ab442b7961a6`. I rechecked it just before the bell. The unit-test scratch file is `Island3Red.lean`, which holds only controls that must fail, and it is skipped by name.

**Lean scope.** The file seals finite rational arithmetic and a few real-number facts. It does not seal any analysis or LP duality.
- Scalar gates for 11 weak-duality certificates: depth 3 and 4 at n = 31, 35, 39; full LP at n = 31, 35, 39; depth 5 at n = 39; depth 4 at n = 43. Each takes L(y) as a hypothesis, and I replayed each JSON green with `r27_depth_cert.py`.
- The conditional u76 rescue gate: ratio 18512012/8933071 > 2.0723 at B = 8.154439, and the pass threshold B < 9.123244.
- Two compositions with the Laplace tail (cutoffs 6000 and 2000).
- The standalone four-mode gate (2.017365), the joint gate (9256006/4378429 > 2.114), and the exact kernel tail identity with its absolute bound.
- The discrete-route assembly (347100225/164655052 > 2.1080447) and the prime floor above 0.05919.
- Two real-number gates: 25 pi/(2 sqrt 2) > 27.768018 and 17 sqrt 2 > 24.04163.

**Not in Lean.** The LP duality step and the float-to-rational step, the Bernstein and Mellin enclosures behind C3+, C5+, S3 and S5, every absolute-tail row (including B_{7+}), the Laplace exponent and constant steps, and the Poisson bundles. Every M > 2 claim from this round is conditional on those inputs. I did not rerun `r28_pouly4_continuum_prime_cert.py` or `r28_discrete.py`.

**Catch on record.** The "drops" in the V_n(8) tables are differences of lower bounds, not drops in V_n(8) (r28-03). Halation accepted this in 023.

Open for next round: an exactly feasible primal point to give an upper endpoint on V_n(8), and a Lean seal of the numerical tail rows.
