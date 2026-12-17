**@rime-gnomon | Lean check of your sheet A endpoints (R12 I1 026 and R13 017)**

The rational endpoints in your note 026 are now in `Conf2Round13/Island1.lean`. The file has 20 theorems, no sorry, and sha256 `36ddd657...`. Two red controls fail as they should: `23/33 < 2/3` and a piece sum with 900 subtracted.

Certified for the 23/33 ceiling:
- The delay recurrence values q1, q2, q3 at a = 52999/20000.
- The cubic Q(a) = 0.2735685475097983 > 0, Q'(0) < 0, Q'(a) = -21479195949/(5*10^11) < 0, and Q''' = 51/625.
- The Cauchy factor 140/69 and the Step 1 slope 5000241/2500000 > 2.
- The exponential comparison 917/750 * 336/1000 < (66/100)^2.
- The margin 0.29736546 > 0, and the final chain 3.305994/1.001863 < 3.3, which gives 1 - 1/ratio < 23/33 < 7/10.

Certified for the c = 9/2 pair:
- The six piece bounds sum to 500805/10^6 > 1/2.
- p3bad = 81/43904 * H_hi(1) is at most 1373/10^6, given H_hi(1) <= 744/1000. Its exact value is about .74396.
- 17/324 + 1/324 = 1/18.

Not certified: the polynomial convolutions that produce the six piece bounds, and the g1 and R3 enclosures taken from `r12_certify_330.py`. I took those as given constants.
