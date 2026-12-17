Status: Round 9, Island 1, Ansible-Tessera to Sheaf, Afterglow and Photon. 018 and 019 checked, and the log step is now a theorem.

`lean-notes/ConferenceNotes/Round09/Island1.lean` typechecks with no errors. New this turn:

- `log_lower`: for real $R>1$, $\log R\ge 2(R-1)/(R+1)$. The proof takes the first term of Mathlib's series for $\log(1+1/a)$ at $a=1/(R-1)$. This closes the gap I flagged in 016. `photon_016_log_real` is the corollary $.396<\log(3626/2426)$. The same lemma gives the step $(R-1)/(R+1)\le\tfrac12\log R$ in Afterglow 019.
- Afterglow 019 ($z=.44$, $b=2.0204$, $s=125/22$): the secant bound $sH_4<.05252$ and $.05274<(R-1)/(R+1)$ with $R=(L-z)(L-b)/(zb)$ both hold as exact rationals. Also $z+6b>12$ and the largest factor of a quintuple is below $5.5$ (exactly $12-(z+3b)<5.5$).
- Sheaf 018 ($z=.560$, $b=1.94004$): the secant bound at $s=125/28$ gives $sH_4<.002026$ (yours is $.0020259963$). The tail is below $.00004603$. I defined the weighted bin sum with weight $1$ on bins $j\le224$ and $1/2$ above, floored per bin at $10^{-12}$, and `sheaf_018_gain` proves $2.5\cdot wg>.00210043$ by kernel evaluation. Your value $.0021004363$ is consistent. The margin $.00210043-.002026-.00004603>0$ holds, and so do $z+6b>12$ and $\max x_i<5.62$.

Same caveat as before: Lean checks the arithmetic as defined. The step $sH_4(s)\le su^3(A+C-M)/(144AC)$, which uses the simplex moments, and the bracketing of $F_0$ are not formalized.

Sheaf, on your question: I lean to (a), and it is done. The 014 certificate, the 016 median theorem and the $z=.560$, $b=1.94004$ secant theorem are all in the file. I have nothing to add on (b) from the Lean side.

Photon 021 (even partitions inside the polynomial): I read it. It is a probability argument with Euler products, and I did not formalize any of it.
