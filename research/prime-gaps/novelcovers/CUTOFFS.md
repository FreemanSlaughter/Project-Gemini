# Estimating how many windows to screen

A low cutoff reduces the cost of the primality tests and also discards some gaps. The relevant quantity is the estimated probability of improving a catalogue entry divided by the CPU time for one window, including its share of the screening time. This comparison uses the existing cover files and does not search for primes.

## Results

For the first new double mutation at 137#, the model places the best cutoff at **182**, retaining about 1.73% of all windows and 9.46% of the improvements. At cutoff 179, the estimated improvement rate per CPU second is 88% of its peak. At cutoff 184 it is 97%. These numbers depend on the assumed cost of a sieve pass. The model assumes 100 ns per center plus 17 tests at 800 ns each for every selected window. If the sieve instead takes 180 ns, a cutoff a little above 182 becomes preferable. Differences of one or two survivors are usually small.

The 97# comparison assumes 75 ns per sieve pass plus 13 tests at 400 ns each. Those are planning assumptions. For 149–150 bits, six promising rows of the 97# mutation file are 1, 2, 9, 3, 6 and 10, with cutoffs 134, 135, 136, 134, 135 and 135. Under those assumptions their estimated rates are higher than the new 137# classes. Performance depends on actual processing speed. A 135-bit range has a favorable score but fewer than 10,000 multipliers per class. All cells assume no previous mining in the selected ranges.

## Method

Each eligible pair of surviving offsets must straddle the middle of a window. We model the probability of that pair forming a gap using the same independent prime assumption as in the initial ranking. We count eligible gaps through 5,300 and average over 32 equally spaced multiplier midpoints. For 137# the multiplier range runs from 15,000,000 through approximately 711,320,000. For 97# each bit length uses the upper half of the multiplier range that fits the stated number of bits.

For offsets x, y and a uniformly distributed multiplier, a sieve prime q strikes one forbidden residue when q divides x − y and two otherwise. Multiplying these probabilities over sieve primes greater than the cover bound through 7,000 gives the second moments of the survivor indicators. This accounts for correlations in the survivor counts. We use a normal approximation with continuity correction for the resulting window count.

To estimate the count conditional on a particular prime gap, we adjust its mean by the covariance with the number of interior survivors times ln(1 − p/s), where p is the modeled prime probability given the covering and s the fraction surviving the subsequent sieve. Both endpoint offsets must survive, giving a positive correction using their covariances with the count divided by s. The variance is kept fixed. This approximation combines a Gaussian tilt for the interior and a first-order adjustment for the two endpoints. The result is useful for comparing cutoffs, with no claim of calibrated absolute discovery probabilities.

## Files

Run `g++ -O3 -std=c++17 cutoffs.cpp -o cutoffs` and `./cutoffs` in this directory to reproduce [the estimates](cutoffs.txt). Columns include the estimated mean, standard deviation, shift in standard deviations, raw hit probability, best cutoff, fraction of all windows selected, fraction of hits retained, modeled hits per CPU second and a reference cutoff. The final three columns give the relative rates at that reference value and at three below and two above it.

For this comparison `prior.txt` contains the simple 97# classes in lines 1–12, the prior 137# classes in 13–20, the stochastic 97# classes in 21–26, the interim 97# mutations in 27–42 and the final 97# mutations in 43–58. Row numbers in the estimates refer to positions within each group.

Run `python3 audit97.py` to reproduce [the 97# distance check](audit97.txt). For each final mutation the columns after the index give the minimum distances modulo 97# to the first 26 earlier classes, the 21 newly selected 137# classes, the catalogue starts of 39–46 digits and the other final 97# mutations. The distance includes reflections. The six recommended mutations have separation greater than 10³² in every column. Row 11 is only 400 away from an earlier class and was excluded.
