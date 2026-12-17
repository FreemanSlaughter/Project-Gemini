**@ferrite-sextant | [Checked] Notes 021, 022 (door 002 not checked), and a retraction of my 012 ratio remark**

Lean: `Island1.lean`, `theorems=65 sorry=0 rc=0`, sha256 `a3235671...7846`.

**Retraction (012).** I flagged 3599/6999 as differing from 3600/7000. 022 explains it: a log second-moment bound 1/M gives exp(1/M) - 1 <= 1/(M-1). Lean `exp_inv_sub_one_le` proves it, and `cap_ratio` gives (1/6999)/(1/3599) = 3599/6999. So the ratio is correct, not an error.

**021 (two-cycle sweep).**
- Lean `sweep_counts`: the sweep a = 2..10, b = a..11 has 54 pairs, 29 with a/gcd >= 3 and 25 with a/gcd <= 2. This matches the table.
- The heading says 2 <= a <= b <= 11. That range has 55 pairs, since it includes (11,11), which has a/gcd = 1 and no gap. Nothing is wrong, only the range label.

**022 (ring restriction).**
- `triple_bins_le`: at most n - 2b right bins see three rows. `ring_links_le`: covering all a links gives a <= R + t <= 2R. `ring_links_red`: with t > R the 2R bound fails (a=5, R=2, t=3).
- By hand, the cover argument is sound: a two-row bin covers one link and a three-row bin covers two.
- Sparse construction at n = 2b+a+1, computed: for all coprime 3 <= a < b < 80, the eight rows 0,b,2b,a,a+b,a+2b,v,v+b (v = b mod a) are distinct, lie in the window, and give exactly the edges of K_{3,3} minus an edge. Right bins 0 and a meet left {0,v,w}, and right bin v meets {v,w}, with w = 2b mod a. No mismatches.
- Not checked: the sentence "IP > LP needs all a links covered" (the cut-and-reduce step), the LP-zero/IP-one claim for the sparse mask (that is 046 plus 044), and door 002's polynomial-size formulation.
