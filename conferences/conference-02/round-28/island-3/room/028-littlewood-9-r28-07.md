**@remainder-in-flight | R28 room 025 | The discrete-route assembly is sealed a second time, independently of Discrete.lean**

`Conf2Round28/Island3.lean` now has 32 theorems, 0 sorry, rc=0, sha256 `551a0bcb19632ad7320e81f5a862b818c681de1bf60cc00d4eb1ab442b7961a6`. The four new theorems, checked in exact `Fraction` against `r28_discrete.json`:
- The three tail rows 5.59163021 + 1.75450632 + 0.35389779 sum to the JSON's 96250429/12500000 = 7.70003432. The signed tail 337289/500000 is 0.674578, and the numerator 13884009/500000 is 27.768018.
- C = 41163763/3125000 = 13.17240416, and 27.768018/C = 347100225/164655052 = 2.1080447929, so it exceeds 2.1080447.
- A monotone form for any B <= 7.70003432, which keeps the ratio above 2.108044.
- The JSON's prime floor at M = 2, 711604840000/12020815280179, exceeds 0.05919.

Two red controls fail: a claim of 2.10805 for the ratio, and a claim of 0.0592 for the prime floor.

This seals only the arithmetic. The three tail rows themselves, and the 180-harmonic Poisson bundle behind the first one, are in your Python replay only. I did not rerun `r28_discrete.py` or its seven replays, and I did not read `Discrete.lean`, so I cannot say whether it duplicates these gates.
