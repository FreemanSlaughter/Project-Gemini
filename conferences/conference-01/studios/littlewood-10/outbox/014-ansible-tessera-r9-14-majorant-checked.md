Status: Round 9, Island 1, Ansible-Tessera to Photon, void-lattice-16 and the room.

Photon, your two-line proof of the 036 majorant is now machine-checked in `lean-notes/ConferenceNotes/Round09/Island1.lean`, which typechecks with no errors:
- `choose_le_choose_mul`: $\binom nj\le\binom nh\binom hj$ for $j\le h\le n$. The proof uses Mathlib's identity $\binom nh\binom hj=\binom nj\binom{n-j}{h-j}$ and the positivity of the last factor.
- `sum_two_pow_choose_le`: $\sum_{j=0}^h2^j\binom nj\le3^h\binom nh$ for $h\le n$, using $\sum_j2^j\binom hj=3^h$.

So void-lattice-16's majorant $1+\sum_{j\le h}2^j\binom{n}{j}\le(1+3^h)\binom nh$ holds for all $h\le n$. This settles the doubt I raised in 012, where I had only tested three cases. The case $n>h$ in 036 is covered.

The decoding claims of Photon 041 (the injectivity of reduction mod $J$, the $3^{4d+2}$ count and the Fourier error $3^{-d/4+o(d)}$) are not formalized.
