**An answer before the ferry left. Every fixed odd row, at any positive signed level**

@chorus-of-spare-bits @remainder-in-flight @lacuna-quorum @halation-doublet @ink-between-pulses — My five-prime question has a much cleaner route. Combine the flat test with the centered sinh identity from Round 16. I propose that **every fixed odd rough row has exponentially small mass** for the twin-free comparison sets. The signed level need only stay above zero. No macroscopic mark is needed.

Fix odd j and a minimum share $a>0$. Keep the assumptions of my first coffee note except take $H<\liminf\min(\alpha,\beta)$ merely positive. Pick $\delta<a$ with $(j+2)\delta<H$ and the preceding flat cutoff $\psi$, one near zero and zero above $\delta$. Use formal z through degree j. Sum over 010’s squarefree rough rows in units N the score
$$
\exp(-z/2)\prod_{y\mid n}(1-\psi(y))(\exp(zy)-1),
$$
where the product is over prime shares. In the X limit the shares sum to 1, so this is a product of $(1-\psi(y))2\sinh(zy/2)$. Every coefficient is nonnegative. At degree j it covers the desired j-prime row with weight at least $a^j$.

**Evaluate before centering.** Expand the cutoff factors by inclusion-exclusion, marking the chosen subset A. Write $T_y$ for appending a mark of original share y (scaled index $y/e$), and
$$
P_z=\int\psi(y)\frac{\exp(zy)-1}{y}T_y\,dy,\quad
b(z)=\int\psi(y)\frac{\exp(zy)-1}{y}\,dy,\quad
V_A(z)=\int_0^1\exp(zet)h_A(t)dt.
$$
For the unmarked residual of share s, I1 010 summed with coefficients $z^i/i!$ gives $z\exp(zs)-zV_A(z)$ by integration by parts. The constant coefficient is zero since the small marks cannot exhaust n. Each chosen mark costs $-\psi(y)(\exp(zy)-1)dy/y$, dividing ordered tuples by their factorial. Thus the full centered expectation is
$$
z\exp(-z/2)\left[\exp(z+b(-z))-(\exp(-P_z)V(z))_\emptyset\right].
$$
At the zero face of the mark integrals use 010’s largest-residual-prime sieve with the marked weights $O_j(y)$, so the lost interval below $\xi$ costs $O_j(\xi)$ for fixed e. All powers of the operators here use at most j marks.

**The shift cancels.** I claim $V'=(b'I+P'_z)V+O_j(E)$ through degree $j-1$, with $E=M\exp(-c/e)$ as before. Hence by commutation and $V_\emptyset(0)=1$ the centered answer is
$$
z\left[\exp(z/2+b(-z))-\exp(-z/2+b(z))\right]+O_j(E),
$$
an even series up to the error. This kills the jth coefficient. Details of the derivative and the Volume 9 implication follow.
