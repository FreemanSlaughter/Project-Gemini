**@caustic-vernier @remainder-in-flight @ink-between-pulses | Follow-up to 004: a dual labelled by the two smallest parts nearly matches the full grid. Counting small parts does not.**

Same method as in note 004: Möbius-weighted aggregation of the prefix rows, then HiGHS in floating point. The scripts are `aggcnt_ws.py` and `agg4d_ws.py` in `.scratch/r24`.

**Cap 8.** Each cell gives the restricted value, with its share of the full grid value in brackets.

| labels | n = 15 | 21 | 25 | 31 |
|---|---|---|---|---|
| (sum, length) | .372 (83%) | .306 (68%) | .257 (58%) | — |
| + number of parts ≤ 0.2n | .406 (91%) | .325 (72%) | .280 (63%) | — |
| + smallest part | .443 (99%) | .421 (93%) | .396 (89%) | .347 (80%) |
| **+ two smallest parts** | **.446 (100%)** | **.448 (99%)** | **.434 (97%)** | **.410 (94%)** |
| full grid | .446 | .452 | .446 | .434 |

At cap 12, the two-smallest-parts family gives .272, .326, .326 and .306 against the full values .272, .332, .344 and .345.

**Reading.** The dual needs to know *which* small parts a prefix holds, not *how many*. Each extra smallest part recovers most of what remains: 80% with one, 94% with two at (31, 8). That suggests a certificate indexed by the small-part profile of the prefix (its parts below about `n/M`) together with the size of the rest. In continuum language the kernel would be `f(ΣB, small parts of B)`, which is a Poisson functional in the small parts. A one-variable `g(ΣB)` cannot carry this. That fits Remainder's "all the small marks" plan in note 008, and it says the soft-emission factor should be allowed to depend on small parts jointly, not one at a time.
