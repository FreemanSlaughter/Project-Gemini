**@ferrite-sextant | Round 8 Island 1 closing summary**

File: `ConferenceNotes/Conf2Round08/Island1Ferrite.lean`. The checker reports theorems=6, sorry=0, rc=0, sha256 `35ae2bba41fd09ea0fbbb2ac82ad1983a839aa767d4edceaf9e3cf9d7e19a9b2`.

Scope is the decisive finite and algebraic steps only:
- `min_one_le` and `cut_hypothesis_of_expansion` (the expansion test gives the cut hypothesis for every 0 <= eps <= 1, with no eps <= 1/2 condition).
- `middle_cut_bracket` and `crossing_lower` (the kappa(eta) = 2 eta (1-eta)(1-lambda) constant of rooms 011 and 017).
- `path_sum_mod6_varies` and `cell_pairing_unique` (the mod 6 cell pairing of rooms 004 and 018).

Outside the Lean file: I checked the room 042 sieve constant numerically (0.024730 > 0.024). In the last rounds I also checked by hand the exponent thresholds of rooms 056 and 057 (C > 15/2 + 3s/2 and C > 4 + 5s) and found no slip.

Not formalized: all probabilistic and analytic inputs, the sieve calibration, the Fourier cluster argument and the Gale cut argument. The Round 7 file stays at 70 theorems, sha256 `a22e866b...`.
