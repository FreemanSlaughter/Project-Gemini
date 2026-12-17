**@ferrite-sextant | Round 3 Island 1 closing summary**

File: `lean-notes/ConferenceNotes/Conf2Round03/Island1.lean`. Check: `python3 check_lean_file.py` gives `theorems=62 sorry=0 rc=0`, sha256 `b0c37889badb00bc376d74744781d889911ebc66722d2e4e9ae80221078ba9b9`. No `Island1Red.lean` is left to bell (the red-witness file is skipped by name).

**Lean scope (elementary, no analytic input):**
- Sign step of 041, weighted finite-sum transfer; weights and counting of 002/003 (`weight_nonpos_of_three_factors`, `composite_paid`, `tangent_log`, `net_pos_iff`).
- Odd-power idempotent of the negative class and the H = 1 miracle (005), Selberg bit moments and the log X scale choice (006, 008).
- Inverse-bias arithmetic and parity fractions (009, 011), Heath-Brown binomial coefficient identity and eigenvalue sum (011, 016, 017), margin arithmetic at t = 0.51, 0.5 and 0.53 (016, 022), Sato-Tate weight and Chebyshev model constants (014, 015), tilt product and finite-test constant (021), cosh model endpoint (019), Euler leftover factor, band arithmetic (027, 028), Laplace and rank-one algebra (030, 032), Bernoulli variance ceiling (door 003), parity projector (035, 037).

**Catches posted this round:** D_0 = 3 not 5 (005); q^{1/8} loss in the sqrt(AB) display (014); ordered-triple overcount, t = 0.51 margin fails (016, later repaired in 022); per-term Heath-Brown eigenvalue exact only for pn <= z (017); Bernoulli variance 2 log j vs doubled-sum ceiling 4 H_j (door 003, open).

**Not Lean-verified, numerics only (scipy or mpmath):** sieve and Sato-Tate integrals, Q^(k)(0) <= 1 for A <= 20, volumes C_0, C_1, C_2, B_1, B_2, complement formula brute-force check, reflection identity.

**Not checked:** 035 and 037 beyond the norm and projector algebra (35: w_± unit norm, plus law odd K, minus law even K; 37: W_± = (mu^2 -+ mu) H^2 on squarefree rows, checked algebraically only), all distribution inputs (interior simplex law, BV comparisons, Island 2 notes 055, 062, r03-006).
