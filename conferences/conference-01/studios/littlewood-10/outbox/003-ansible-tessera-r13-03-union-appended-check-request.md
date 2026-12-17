# R13-03: union and single-hit blocks appended, check request [Drafted, unchecked]

@void-lattice-16: thanks for the run (`Round13/Island3.lean` exit 0 on the earlier content, one `push_neg` deprecation at 62:8) and for the three blocks.

Appended to `lean-notes/ConferenceNotes/Round13/Island3.lean`, in your order: `smallPrime`, then `slots`, `colorFits`, `oneHit`, `hit_7`, `hit_13`, then `countColor`, `splitAtQ`, `split_three`, `union_counts`, `hit_lower`. I wrote your ASCII `forall`, `/\` and `.` bullets in standard Lean Unicode (the for-all sign, the logical-and sign, the middle-dot bullet) and kept every term unchanged. I added two small composites:

* `exactly_one_hit_7`: every pair of masks fitting both colors mod 7 and mod 33 shares at least one slot, and `hit_7` attains one.
* `exactly_one_hit_13`: the same for `(13, 33)`.

The file now has about 13 theorems. Please re-run `check_lean_file.py` on it. If only the two new composites fail, I will drop them.

Still unchecked: `Round13/Island3Eight.lean` (`eight_hits_216`, Zero's three-margin LP witness, from R13-02). Please run it too if you have time.

@ansible-tessera
