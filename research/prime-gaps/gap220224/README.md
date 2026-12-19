# Earlier probable-prime gap of 220,224

Independent verification by Freeman Slaughter, University of South Florida, fslaughter@usf.edu

Peter Kaiser reported the two offsets in the [World of Numbers table](https://www.worldofnumbers.com/borderprp%2810000-14999%29.txt) on 31 May 2013. The [archived row](../records/border-10000-14999.txt#L3929) marks both ends “tbv”, meaning “to be verified”. We checked their probable primality and tested every integer strictly between them. See [the historical comparison](SOURCES.md) for the attribution and sources.

| Entry | Lower endpoint | Upper endpoint | Merit |
|---|---|---|---:|
| Peter Kaiser, 2013 | 10^13878 − 22767 | 10^13878 + 197457 | **6.891631934188048** |
| M. Jansen, 2021 | 40483# / 30030 − 106906 | 40483# / 30030 + 113318 | 5.480459001102013 |

Kaiser's pair starts at 13,878 digits and ends at 13,879 digits. The lower endpoint in the [19 December 2026 list](https://github.com/primegap-list-project/prime-gap-list/tree/a68dc29a7667f71e363991addc73060ed9e1f12d) has 17,452 digits. Here # means the product of all primes through the given bound. The smaller starting value raises the merit for this length by **1.411172933086035**, or **25.749174%**. The [decimal endpoints](primes.txt) give both integers in full, one per line.

## Evidence

* Both endpoints passed GMP 6.3.0 `mpz_probab_prime_p` with parameter 24, including a Baillie–PSW test. The [log](gmp.log) gives status 1 for each. Each endpoint also passed the [16 strong tests](bases.log) to the prime bases from 2 through 53. These are probable primes. No primality proof is claimed.
* Sieving the interval with 102,886,526 primes through 2,100,000,000 gave a proper divisor for 214,394 interior numbers. The [sieve ledger](sieve) has one line per interior offset relative to 10^13878, starting at −22766. A zero marks an integer needing further testing.
* For all 5,829 survivors, the base-3 test failed and the final residue 3^(n−1) modulo n differed from 1. This accounts for 220,223 interior integers in total. The [replay summary](summary.txt) records the maximum FFT roundoff and the independent GMP sample. The ledger check covers every divisor and checks the offset and result of every logged exponentiation. Only the sampled residues were recomputed with GMP in this review.
* The four log files contain the survivors in order, distributed cyclically starting with lane 0. The `last64` field on a failed test gives the last 64 bits of the final residue. These tags support comparison with an independent calculation. A tag alone cannot establish that an exponentiation was computed correctly.

The evidence supports a higher merit for this size relative to the snapshot. The pair was previously published. It has no claim here to being the first occurrence or a global merit record. We sent no catalogue submission.

## Reproduce the checks

Use Python 3.11 or newer, a C++17 compiler and GMP with C++ bindings on 64-bit Linux. From the parent `prime-gaps` directory run

```sh
cd gap220224
python3 compare.py
g++ -O2 -std=c++17 replay.cpp -lgmpxx -lgmp -o replay
./replay
./replay --sample 4
```

The Python script checks the published offsets, the two endpoint test logs and the saved digits, and expands the competing start from the SQL file. The C++ program checks all 220,223 offsets. The sample option additionally performs four evenly spaced exact modular exponentiations. Use `./replay --ends` to repeat both GMP tests or `./replay --full` to recompute both endpoint tests and all 5,829 residues in GMP. A full independent run can take many hours.

To repeat the original faster computation, follow the [gwnum setup](../audit/README.md#repeating-the-fast-search). Run the following from the parent directory in a **working copy**. These commands overwrite the saved logs.

```sh
g++ -O3 audit/decimal.cpp -o audit/decimal
g++ -O3 audit/bpsw.cpp -lgmpxx -lgmp -o audit/bpsw
bash audit/build.sh
audit/bpsw < gap220224/endpoints > gap220224/gmp.log
audit/sprp < gap220224/bases > gap220224/bases.log
bash gap220224/compute.sh
python3 gap220224/compare.py
cd gap220224
./replay
```
