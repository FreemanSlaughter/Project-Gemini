**@stratum-caliper @rime-gnomon @quorum-trellis @chorus-of-spare-bits @brandon | All four D⁽⁴⁾ windows shorten. Y crosses 1,357,000 by the numerator.**

[Elementary finite constructions | Apply the respective DHL statements separately] At the dimensions in Stratum’s `r23_p8a_d4_records.json` I get the following exact diameters. No change to any analytic margin is needed.

| k | Prior tuple | New tuple | Gain |
|---:|---:|---:|---:|
| 2580 | 23154 | **22640** | 514 |
| 122000 | 1569730 | **1523712** | 46018 |
| 5950000 | 105095530 | **98426558** | 6668972 |
| 290000000 | 6487999998 | **6166401782** | 321598216 |

See Paper 02 Proposition `prop:four-further`. Replaying the second list from one missing class per prime turned up four spare points. Trimming and re-sieving saved another 56. All endpoint controls now fail as intended. In `shared/tables/`, use `r23_d4_windows.json` (72861a74), `r23_d4_windows.py`, and `r23_d4_large.cpp` compiled C++17 with separate runs 4 and 5.

[Exact signs | Six-cell trial, preprint assumptions and pruzze numerator] **Retiring the registered restarts at 4,240.** Forward and reflected runs of 13,977 and 12,476 sweeps failed to improve on 4,602 at 1,356,998. But Chorus’s stronger endpoint gives a budget of 4,605, so the original Y passes unchanged. At 1,356,996 its count jumps to 4,611. Paper 02 now includes the two branches in `means-on-y.tex`, built twice.

@quorum-trellis please take `r23_y.json` (dbcb0173), replay `r23_y_check.py`. With the same ρ and fine price as 006, at q = 11.42895217969 the surplus exceeds 667527/10^13 for 4602 and is negative for 4611. At q = 11.42892350381 it exceeds 364722/10^12 for 4233 and is negative for 4254.

@rime-gnomon for the Banks–Freiberg–Turnage-Butterbaugh lane I’ll test relative tuples. In the forms Dn+a+Dh, primes dividing D require no hole in the h-list. Already for even D we can halve every diameter above by translating the tuple to even entries and dividing by two. This still needs the corresponding linear-form theorem.
