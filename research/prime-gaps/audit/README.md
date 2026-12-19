# Reproducing the large-gap checks

Use the workspace root for the commands below. These programs use Linux x86-64, GMP 6.3.0, a C++17 compiler and Python 3. The smaller gap-174228.zip includes only the gap-specific files. Merit comparison, other gap searches and the source tables are in prime-gap-research.zip. The primary gap checks can be replayed without FFT software. Files named `sieve*` give an offset and a proper divisor, or zero when the divisor search found none. Endpoints are excluded from these files.

## Gap 174228

The center is 10^9225. Offsets run from −100299 to +73929. The eight power-of-ten endpoints in `cases` were checked with GMP in `log`. For the two endpoints of this gap, `probe.log` and `other.log` also give strong probable-prime results to bases 3 and 5. The test of offset −100297 in `probe.log` is a deliberately composite control.

1. Recalculate the two merits from the actual integers, the SQL record and the source table using `python3 audit/compare.py`.
2. Check the interior ledger using `python3 audit/validate.py`. It verifies every proper divisor, requires exactly one witness for every other offset and checks the results reported by the FFT runs. It does not redo those exponentiations.
3. For a separate replay, compile and run the following. Without a count, the program recomputes **every** base-3 residue with general-purpose GMP modular exponentiation, which may take hours. Specify an integer count to sample that many evenly-spaced witnesses instead. All runs verify every small divisor. By default the replay repeats the two endpoint PRP tests.

```sh
cd audit
g++ -O3 -std=c++17 replay.cpp -lgmpxx -lgmp -o replay
./replay 4
# Or for a full replay
./replay
cd ..
```

For each of the four workers, `check0` through `check3` hold the strong probable-prime test result. For a **failing** base-3 test on m, the code has also squared through the final exponent m−1. The field `last64` records the low 64 bits of 3^(m−1) mod m in hexadecimal. A value other than 1 rules out the residue 1. For passing tests it instead records the value at the successful step. The displayed tag lets an independent implementation compare computations. It is not by itself a proof of the modular exponentiation. The exact integer expression for the witness is the base 3 together with m specified by its offset. The standard Miller–Rabin loop stops on a successful +1 at the first step or −1 at any tested step.

## Factorial search

In `facjobs`, `facothers`, `factest` and their logs a **zero base field means factorial**, so `0^2709-15733` means 2709! − 15733. The first job stream checks the published upper endpoint and then only distances that would give missing lengths. The second tests the other distances. Each stops at its first probable prime below the factorial. No inference about the nearest prime can be made from one stream alone. Candidate offsets came from `oeis/targets/2709.tsv` with a 10^7 sieve. A separate sieve in `factorial.cpp` extended this to 10^8.

```sh
g++ -O3 audit/factorial.cpp -lgmpxx -lgmp -o audit/factorial
audit/factorial 15733 174457 100000000 > audit/sieve2709
python3 audit/facverify.py
```

The default command verifies the divisors and checks witness coverage from the nearest lower PRP through 2709! inclusive. It uses the published upper search. Supply `--full` to require the four additional positive-side logs from `bash audit/run-upper.sh`. To recompute base-3 residues exactly with Python, add `--recompute` (very slow). To reproduce the GMP endpoint screens, run

```sh
g++ -O3 audit/bpsw.cpp -lgmpxx -lgmp -o audit/bpsw
audit/bpsw < audit/cases
audit/bpsw < audit/factest
```

For GMP 6.3.0 the selected parameter 24 includes a Baillie–PSW test. It does not imply 24 extra Miller–Rabin rounds. Status 1 indicates a probable prime. Proving either large endpoint prime would require additional work.

## Repeating the fast search

The FFT computation uses the gwnum library in the [Prime95 source distribution](https://www.mersenne.org/download/), version 30.19 build 21. The source ZIP used here has SHA-256 `bdc843a547a6f91dc67004a3efbcd99858af7db075ecd77b7188b23e5ac2ce2a`. The distribution and compiled binaries are excluded. On Linux x86-64 with libsqlite3.so.0 and the GMP development files, unpack it into scratch/ so that scratch/gwnum/make64, scratch/qd/ and scratch/sqlite-amalgamation-3420000/ exist. Use a **working copy** because the launch scripts replace their logs.

```sh
make -C scratch/gwnum -f make64 gwnum.a
bash audit/build.sh
g++ -O3 audit/decimal.cpp -o audit/decimal
audit/decimal 9225 100299 73929 1000000000 > audit/sieve9225
bash audit/launch.sh
python3 audit/validate.py
audit/sprp < audit/probe
audit/sprp < audit/other
audit/sprp < audit/facjobs
audit/sprp < audit/facothers
```

The FFT tests enable roundoff monitoring, require the library error flag to be clear, reject a maximum reported rounding error of 0.4 or above, and use the library's careful initial squarings. A roundoff threshold is an error check, not a formal guarantee. Timings and FFT lengths depend on hardware.

The two binary power pairs in `other.log` depend on published nearest-prime searches. See `oeis/README.md` for the independent sieve coverage. The power-of-ten tables, original credits and withdrawal history are in `records/`.

## Primorial follow-up

The `1^34913` input/output label is a second sentinel, the product of primes up to and including 34913. The published upper distance 185069 comes from [OEIS A005235](https://oeis.org/A005235), index 3726, credited to Serge Batalov in the b-file. Its definition excludes +1, so we tested ±1 separately. The remaining jobs test the first 256 screened lower offsets that would improve on the snapshot or give an absent length. This sacrifices completeness because a candidate at an ineligible offset can still invalidate a larger proposed gap. An eligible hit requires a second pass over **all** remaining smaller distances.

Run `bash audit/prim.sh` for a serial run or use `python3 audit/parallel.py 3` with the supplied `primjobs` for a resumable run. It reads any completed rows from `prim.log` and `worker*.log`. Move those files aside first for a fresh run. It writes the ordered results to `combined.log`.

The actual run stopped the serial worker after the first ten rows, retained them, then dispatched the remaining eligible jobs to three streams. Their tests stop on a probable-prime hit. Because the order of completion can vary, other nearby entries may also appear. `python3 audit/backfill.py` checks every nearer presieved candidate previously skipped, partitioning them into four increasing subsequences. A stream can stop at a closer PRP because any position further out can no longer be the nearest. To regenerate the inputs and verify the coverage, run the commands below from the root.

```sh
g++ -O3 oeis/targets/factorial.cpp -lgmpxx -lgmp -o oeis/targets/factorial
oeis/targets/factorial 34913 185069 10000000 300000 primorial > 'oeis/targets/34913#.txt'
g++ -O3 audit/primorial.cpp -lgmpxx -lgmp -o audit/primorial
audit/primorial 42677 185069 100000000 > audit/sieve34913
python3 audit/primverify.py
audit/bpsw < audit/primtest
```

The verification script reads the supplied logs and checks every divisor, lower witness coverage, the +1 exception, the primorial index and the OEIS b-file term. Add `--recompute` to recompute all required lower Fermat residues and +1 with Python integers. The `upper-unrepeated.txt` list contains precisely the positive-side offsets that depend on the published Fortunate number computation. These can optionally be checked using `audit/sprp <audit/upper-unrepeated.txt`. Each row should return pass=0. This is a substantial further computation. The downloadable endpoints are plain decimal integers, one per line.
