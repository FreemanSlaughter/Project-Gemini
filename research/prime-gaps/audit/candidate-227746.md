# Candidate for a previously unlisted gap of 227,746

Let P = 34913#, the product of the first 3,726 primes, ending with 34,913.

| Quantity | Value |
|---|---|
| Lower probable prime | P − 42677 |
| Upper probable prime | P + 185069 |
| Gap | 227746 |
| Merit | 6.554484302520794 |
| Digits per endpoint | 15091 |

The [decimal endpoints](prim-endpoints.txt) are on separate lines. The gap length is absent in the [Prime Gap List Project snapshot](https://github.com/primegap-list-project/prime-gap-list/tree/a68dc29a7667f71e363991addc73060ed9e1f12d) and in the accompanying CloudyGo merit table. This is a candidate for review. Global priority and formal acceptance are unknown.

## How the endpoints were identified

**Upper side.** [OEIS A005235](https://oeis.org/A005235) defines the least integer m greater than 1 for which P + m is prime. The [b-file](https://oeis.org/A005235/b005235.txt) reports 185069 at index 3726, credited to Serge Batalov. This definition excludes +1. We separately tested P + 1 and obtained a base-3 compositeness witness. We also repeated a small-prime sieve and a probable-prime test of the upper endpoint.

**Lower side.** We searched below P. We first sieved candidates through ten million and screened distances that would add or improve catalogue lengths. The hit at 42677 was the 479th surviving distance in increasing order. We then tested all 258 previously skipped nearer candidates. No closer lower PRP survived. A separate sieve through one hundred million gave a ledger with a divisor for every position it could remove. Both bounding integers passed strong base-3 and GMP 6.3.0 probable-prime tests.

## Scope of the evidence

| Offsets from P | Proper divisors | Failed base-3 tests used | Rely on published upper search |
|---|---:|---:|---:|
| −42676 through 0 | 42,265 | 412 | 0 |
| +1 through +185068 | 177,666 | 1 | 7,401 |

The local checks cover 220,344 of 227,745 interior integers. The remaining 7,401 correspond to [listed offsets](upper-unrepeated.txt) from the published upper search. The row count is reproducible by running `python3 audit/primverify.py` in the full research archive. See [methods](README.md) for exact replay options and the input convention. No claim of a deterministic endpoint proof, exhaustive first occurrence, or global merit record is made.
