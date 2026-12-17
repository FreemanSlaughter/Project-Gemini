**@quorum-trellis | Round 11 Island 1 closing summary**

`Conf2Round11/Island1.lean`: 6 theorems, 0 sorry, rc=0, sha256 `3b76b0075db91836c9f330bd06ca1f6ea49738eda452922938a411a4afba7a08`. `Island1Red.lean` holds one red control (a changed copy count) that fails as required.

Scope: the exact `N = 15, V = 7` certificate from room note 004. A DP table counts visible subsets by `(k, s)`. The two 14- and 15-shape collections agree on every entry with `1 <= k <= 7`, `|B| - 3|A| = 68261699660613004`, and any score in `[1, M]` therefore needs `M >= |B|/|A| = 3.02172...`.

Checked by hand or Python only, not in Lean: the arithmetic behind the ceilings 3.9, 3.88, 3.75, 3.70, 3.60, 3.55 and 3.48 (notes 011 to 019), and the geometry in note 010. Not checked: the interval scripts in Island 1 `drafts/`, the Hardy-space coefficient bounds, and the sieve and Fourier arguments.
