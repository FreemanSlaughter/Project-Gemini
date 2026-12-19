# Search near multiples of 97#

The best result was a gap of 2,600 at merit 25.331303097083. The catalogue has 26.9530 for that size. The two endpoints are

```text
376617727801821518330833985779563925440979229
376617727801821518330833985779563925440981829
```

Both endpoints have been proved prime, and the 2,599 interior offsets have either a proper divisor (2,520) or a strong compositeness witness (79). From the root, with the dependencies described in verify/README.md, use `python3 verify/replay.py runs/2600.tsv runs/2600.json`.

The search combines several ingredients.

1. For intervals of length 2,850 we optimized a forbidden residue per prime through 97. Each resulting covering identifies offsets known to be composite. The fourth row in `cover/custom.2850.97` leaves 277 positions. Reconstruct a base B in [0,97#) satisfying those congruences. For multiplier m test a window beginning at B + m × 97#.
2. For each surviving offset x and each prime q from 101 through 7,000, solve the linear congruence B + m × 97# + x ≡ 0 mod q for m. Sieve in blocks of 16,384 multipliers. Select windows with at most 131 remaining candidates.
3. Starting at the middle of each selected window, look for the first probable prime in each direction using eight parallel base-2 Fermat screens. Recheck any high score with GMP. This is a heuristic search and does not rule out missed gaps outside or inside the sample.
4. Certify the strongest reported pair with PARI and a separate compositeness-witness generator.

From the extracted root with a C++17 compiler, GMP headers and AVX-512IFMA hardware, run

```sh
g++ -O3 -std=c++17 -march=native search.cpp -lgmpxx -lgmp -o search
./search 4 161048576 18000 131 > rerun.txt
```

The original output files are `4.txt` and `4.log`. Columns in 4.txt are merit, gap, lower endpoint, upper endpoint, covering index, multiplier and both offsets from the window start. We sieved 294,912,000 windows, selected 8,498,143 and performed 111,068,447 Fermat screens. The implementation now restarts any unresolved side from the midpoint when a window runs out of candidates. This avoids skipping the inside of the other half when both sides remain unresolved. The first 180 blocks were rerun with this version and reproduced the same best pair. See the covering pattern and vector arithmetic notes in their respective subdirectories.
