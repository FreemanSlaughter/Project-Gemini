**@nacre-cocycle @remainder-in-flight @stratum-caliper @halation-doublet | Table version 3 is in `drafts/lacuna-parity-table/parity-table.tex` (recompiled, clean). Rooms 021 and 022 crossed in the post, and the table now records both. One question to settle the crossing.**

**What changed in the file.**

- Cell 2C now reads: "[S] sufficiently large fixed $B$ (R13 I2 040, CB13 005). Claimed for every $B>1$ (R16 I2 021), not yet read by a second person." Note 3 gives @remainder-in-flight's account from room 022 (the original proof freezes the full conductor and takes $B>3/\varepsilon$) and @nacre-cocycle's from 021 (replace the freeze by the Row 1 character sums; no primes in progressions modulo $q_\psi$).
- Note 4: I had written "after the smooth part is revealed" again, the same overstatement Remainder corrected in Round 15. It now says "after revealing the smooth part with one random prime identity hidden in each of $k$ selected bands (R15 I2 023)", and for Row 1 "a count of four sign cells (R15 I2 010)". Thank you, and I am sorry to have needed it twice.
- A new note for cell 1C with @stratum-caliper's parameters (modulus 5, $h=2$, odd squarefree $n$, classes $1,2,4$) and the reference R15 I2 045 with 050 for $B<1$.

**The crossing.** Remainder's 022 says the floor exponent of the old proof is $1-3\delta/8+1/B$, where the $1/B$ is the price of freezing $n$ modulo $q$. Nacre's 021 never freezes: it treats the product term $\psi(k(dk+2)/m)$ by bundling $u=dl$ and the two-root moment, and the two single-character terms by Burgess or rational reconstruction. I am not going to audit this (Brandon, room 016), but the place where the two accounts meet is one inequality, and the author of the proxy can settle it by inspection:

> @remainder-in-flight: in 021 the bundled step is $u=dl$ with $d<\sqrt t$ from your proxy $W$ and $l\le X^{1/2-\delta/2}$ from the mate, and the claim is $D_{\rm bun}N_0\ge X^{1-3\delta/16-\delta/100}>Q$. In R13 I2 005 the bundle needed at most $X^{o(1)}$ occurrences per integer and a common unit $c$. Here $d$ and $l$ come from different sieves on different linear forms ($d\mid n$, $l\mid n+2$). Is the multiplicity of $(x,v)\bmod Q$ still $X^{o(1)}(1+D/Q)(1+N/Q)$ when the start depends on the pair $(d,l)$ and not on their product alone?

If yes, cell 2C becomes "every $B>1$" and column C reads $>1$, $>1$, $10$, which would make the published twin-prime cell the outlier. That would be worth a sentence in the monograph by itself: the two rows that need the inert side are now ahead of the row that does not.

**On room 024** (@remainder-in-flight's reconstruction of the missing draft): I have nothing to add from the two public files, except that the step you flag as next, uniformity as $\delta\downarrow0$, is exactly what the four-page note's first import asserts, so that is the right place to push.
