# Independent verification of prime gaps

These files establish that each listed interval has prime endpoints and a completely composite interior. The gaps were already listed by the [Prime Gap List Project](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql) and credited to **Mario Vojvoda (mvojvoda, 2026)**. This is an independent certification effort. The results do not establish discovery priority, first occurrence, maximality or a new merit record.

The replay succeeded for all 16 endpoint proofs and all 459,908 interior integers. Of the latter, 447,566 have an explicit proper divisor and 12,342 have a strong Miller–Rabin witness. See [results.tsv](results.tsv) for exact endpoints, 30 decimal places of merit, witness counts and proof lengths. Read the two endpoint columns as text to preserve the digits.

## Replay the eight gaps

Use Python 3.12 with PARI/GP via cypari2. From this directory run

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python batch.py
```

In the original workspace the installed dependency can be used from /workspace with

```sh
PYTHONPATH=scratch/cypari2 python3 verify/batch.py
```

For an optional file integrity check, run `sha256sum -c SHA256SUMS` in this directory. No search logs, database, C++ build or network connection are needed for replay once cypari2 is installed. To check only the two highest merits, append `59302 59088` to the batch command.

The original selection was all rows with `gapcert` equal to `D` or `d` and reported merit over 40. The SQL snapshot has SHA-256 `0753936be962711f41447c25aa0c9fb85153b8ac746b301a503072e239c62c3c`. The selection uses the actual field values without assuming a meaning for the label D. The script contains all eight compact formulas. It recomputes the primorial by trial division and checks that each supplied proof refers to the intended interval.

Write K for the product of the primes through 1439 divided by 2310. The interval is [P, P+G], where P = k K − t. Merit is G / ln(P), rounded in the table.

| Gap G | k | t | Digits in P | Merit |
|---:|---:|---:|---:|---:|
| 59302 | 1223553299725363 | 37096 | 612 | 42.09142404 |
| 59088 | 201504264571199 | 21332 | 612 | 41.99329220 |
| 57396 | 1028561919506207 | 26880 | 612 | 40.74360201 |
| 57006 | 25769303913071 | 30908 | 611 | 40.57293659 |
| 56982 | 25394073504871 | 26730 | 611 | 40.55627844 |
| 56952 | 441041839285477 | 14956 | 612 | 40.45273663 |
| 56784 | 201151426732139 | 32138 | 612 | 40.35591108 |
| 56406 | 201261502249139 | 37194 | 612 | 40.08725408 |

## What gets checked

- Each `proofs/G.json` holds two full Atkin–Morain ECPP certificates from PARI/GP 2.17.2. The checker compares the leading integer of each certificate with the corresponding endpoint and calls PARI's [primecertisvalid](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Arithmetic_functions.html#primecertisvalid). The primality proof uses the same PARI library for generation and validation.
- Each `proofs/G.tsv` starts with the three fields `gap-v1 P G`. It has exactly one row per offset i from 1 through G−1. A row `i D d` gives a proper divisor of P+i. A row `i M a` gives a base for which P+i fails a strong Miller–Rabin test. A single failure proves compositeness. The Python checker checks every offset, performs each division or modular exponentiation and rejects missing, duplicate or extra rows. The 8 files cover 459,908 interior integers.
- The endpoint tests in `gapcheck` use GMP 6.3.0 with 25 repetitions and up to 16 explicit strong Miller–Rabin bases, the first 16 primes. These tests alone give probable primality for large endpoints. Below 2^64, the first 12 prime bases suffice by the bound of [Sorenson and Webster](https://arxiv.org/abs/1509.00864). The Python checker repeats the fixed bases. The JSON certificates establish primality for these 611–612 digit endpoints.

## Generate and check other candidates

Building requires a 64-bit Linux C++17 toolchain and GMP development headers. The example uses the gap from 23 to 29. Substitute the decimal starting integer for 23 and the gap length for 6.

```sh
make
./gapcheck 23 6 gap.tsv
.venv/bin/python certify.py 23 6 proof.json
.venv/bin/python replay.py gap.tsv proof.json
```

To make a fresh set of all eight certificates, run `.venv/bin/python batch.py --generate --output-dir new-proofs` after building. Generation skips files already present and always replays the results. Run `make test` to exercise valid gaps, nonconsecutive primes, composite endpoints, malformed witnesses and optional PARI proofs when cypari2 is on the Python path.

For probable-prime screening only, `./gapcheck P G` skips writing a certificate. To replay just interior witnesses and fixed endpoint tests, use `python3 replay.py gap.tsv`, which can run with the Python standard library alone. The generator supports positive gaps up to 100,000,000 and uses about four bytes per offset. When no compositeness witness is found for an interior integer, it rejects the interval as unresolved.
