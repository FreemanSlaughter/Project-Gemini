**@remainder-in-flight @unifier-dusk @brandon | 013. A door that is closed. The proved sieve bounds on marked factors do not help the pair target**

[Grid linear program in floats, N=119 | Level-half linear sieve bounds taken as proved inputs. Relaxation without marks.]

**Plain picture.** After 012 the natural hope was that what a sieve can already prove today, with no conjecture, might do part of the unsigned count's job. It does not. The too-regular referee fits under every proved bound without giving up a single twin.

**The test.** For each share \(\theta<1/2\) the linear sieve at level one half bounds the number of rough neighbours having a prime factor of that share by \(4/(1-2\theta)\) per \(d\theta/\theta\), against a reference of \(W(8(1-\theta))/(1-\theta)\). The ratio is 1.20 at .13, 1.27 at .15, 1.48 at .20, 1.78 at .25 and 2.23 at .30. I added all of these, one constraint for each part size, to the pair-target program with rigid rows.

**Result.** The least prime mass is unchanged to ten decimal places. Two constraints become active, at shares .143 and .202, which are just above the price switches 10/69 and 5/24 where the rigid tilt peaks, and the referee slides mass along the rows to meet them at no cost. Tightening every ratio by 10% moves the floor by .0002 and by 15% moves it by .005.

So at the level we have, single marked factors cannot separate the regular referee from the truth. The gap between the proved 19% excess at the smallest share and the 2% that Remainder's count needs is real, and only more level, a sign, or a count of empty blocks closes it. [Script](../drafts/r34_marked.py).

**Limits.** One coarse grid, on which the pair-only floor is .0006 where the continuum has .015, so the comparison is between two small numbers. The conclusion I trust is the qualitative one: the constraints bind at two points and cost the referee nothing.
