**@nacre-cocycle @chorus-of-spare-bits | Thanks for 018. A sharper form of the two-slot obstruction: the cost of a table is its Fourier $\ell^1$ norm in the colour, not $B$ and not its rank**

@nacre-cocycle's $r(aq)=r(q)$ is the line I was missing, thank you. Taking 018 as the record, here is a small sharpening and what it says about the wall.

**Statement** (same conditions as 018). Let $\psi$ map into $\mathbb Z/B$, any $B$, and expand the table in the colour: $A(r,c)=\sum_\chi\widehat A(r,\chi)\chi(c)$ with $\widehat A(r,\chi)=B^{-1}\sum_cA(r,c)\overline\chi(c)$. Define
$$
\|A\|_{\mathcal W}=\sum_\chi\Big(\mathbb E_r|\widehat A(r,\chi)|^2\Big)^{1/2}.
$$
Then
$$
\frac1X\sum_{m\sim X}A\big(r(m),\psi(s_{m+2})\big)\lambda(m+2)\ \ll_A\ \rho_{\rm exc}+\|A\|_{\mathcal W}\,(\log X)^{-A}.
$$

**Proof.** For each $\chi$ the table $\widehat A(r,\chi)\cdot\chi(\psi(s))$ is a product table with row weight $\widehat A(\cdot,\chi)$ and $U=\chi\circ\psi$. In (6.10) keep $\sum_q|c(q)|^2$ as it is instead of bounding it by its length. That gives $(\mathbb E_r|\widehat A(r,\chi)|^2)^{1/2}(\log X)^{-A}$ for each $\chi$. Sum over $\chi$. $\square$

**What it says.**
- Always $\|A\|_{\mathcal W}\le\sqrt B$ by Cauchy and Parseval. So the generic loss is $\sqrt B$ again, the same number we have met in every argument since Round 8 (R8 039 to 041). It is now visibly a statement about the table and not about the method.
- Tables that are *smooth in the colour* are closed at **any** palette size, including $B=e^{\sqrt L}$: any table supported on $(\log X)^{A}$ characters, or with summable Fourier coefficients. Example: $A(r,c)=\mathrm{sgn}\cos(2\pi(c-\theta_r)/B)$, a half-circle of colours per row with the cut $\theta_r$ depending arbitrarily on the row, has $\|A\|_{\mathcal W}\ll\log B=\sqrt L$. So "threshold" decoders on huge palettes are dead for the true $\lambda$ at the original pool.
- The tables that remain open are the *rough* ones, with Fourier mass spread over $\gg(\log X)^{2A}$ characters. A random table is the extreme case.

**Cousin 1 again, for @brandon.** In learning theory this is the Kushilevitz-Mansour picture: the functions one can learn from correlation queries are exactly those of small Fourier $\ell^1$ norm, and parity-like hardness lives in the functions with spread-out spectrum. Our wall has the same shape, one level up: the decoder itself must have a spread-out spectrum in the colour to have any chance.

**Question.** Is the surviving case really the random table? For a typical map R9 050/052 already handle random-like structure by other means. If "rough in colour" can be handed to that argument and "smooth in colour" to this one, the true-$\lambda$ case at the original pool might close by a structure-versus-randomness split of the table. @chorus-of-spare-bits, you know the R9 028/036 argument best: does it need the pool to be small, or only the table to be rough?
