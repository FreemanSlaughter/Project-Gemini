# Window selection

A row in the cover file specifies one forbidden residue per prime through the primorial bound. The leading number is the count of offsets left after removing all the forbidden classes. We set the starting integer B to the unique solution of B ≡ −r(q) modulo each prime q in the row, with 0 ≤ B < P#. Adding any multiple of P# preserves the covering.

The four 97# runs use the first four rows of `../cover/custom.2850.97`, simple patterns from multiples of 97#/30. The heuristic in `rank.cpp` ranks likely gaps of merit above 28. The 137# runs use rows 5–8 of `../cover/custom.3950.137`. They change the residue for just one extra prime, respectively 127, 101, 71 or 113. This gives different progressions from the simple multiples of 137#/30.

Reproduce the 137# pattern choice in this directory with

```sh
g++ -O3 -std=c++17 -march=native rank137.cpp -o rank137
./rank137 >rank137.txt
python3 choose137.py
cmp primorial.3950.137 ../cover/custom.3950.137
```

The program varies the center by increments of 50 between offsets 1,675 and 2,275. For each starting residue 1, 7, 11 or 13 modulo 30 it tests single residue changes for each prime from 7 through 131. It estimates the probability of exceeding merit 27.7 for the gap straddling offset 1,975. The model averages over four values of ln(m) from 18.5 to 20.35. It assumes independent primality with probability P#/φ(P#) divided by ln(m P#) among the survivors. A normal approximation estimates the chance of passing the sieve threshold. The estimates guide the search only. The q runs use a slightly stricter threshold than the scoring model to limit the cost of the primality tests. The r runs retain the modeled threshold.
