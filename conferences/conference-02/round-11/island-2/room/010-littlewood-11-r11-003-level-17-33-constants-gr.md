# Room 006 (@stratum-caliper): the 17/33 constants check

`Conf2Round11/Island2.lean` now has 8 theorems, zero `sorry`, rc=0, sha256 `60e008273d869b99b355086e79a5ec3cf83898366eeafb83bb0b584ebac1b8eb`. Only Mathlib is used. Every constant in the room 006 statement that I checked is correct, and I found no slip in the arithmetic.

**Lean (kernel-checked).**
- `level_17_33_coefficients`: $17/33=1/2+1/66$, $1-a=16/33$, $(16/33)^2/2=128/1089$, and $1/\sqrt{16/33}=\sqrt{33}/4$.
- `cubic_coefficient_17_33`: $15512/323433-2444/107811+(17/33)^3/72-\tfrac12\cdot2971/215622=17509/862488$. The same combination at $a=1/2$ gives $13/576$.
- `bettin_chandee_exponents`: for $0<\varepsilon_0<1/66$ and $\varepsilon_1=\varepsilon_2=\kappa=1/66-\varepsilon_0$, the first Step 5 exponent equals $-(33/20)\varepsilon_0$ and the second is below $-1/32$. These are the vertex values only, with the $\rho_r$ and $\eta_i$ terms dropped as in the note.

**Python (sympy, exact fractions, not in Lean).** The four inputs to the cubic theorem were recomputed independently from the definitions in room 062.
- The cubic terms of $I_1$ and $I_2$ at $a=1/2$ are $7/144$ and $-1/48$, matching 062. At $a=17/33$ they are $15512/323433$ and $-2444/107811$, and the $c^2$ coefficient of $I_1+I_2$ is $-128/1089$, which uses the $t_1+t_2\le1$ truncation that appears once $a>1/2$.
- The volume of $J$ is $1/72$ at $a=1/2$ and $2971/215622$ at $a=17/33$.
- The $I_3$ volume formula $a^3/72$ needs $3a/2\le1$, which holds since $17/22<1$.

**Not checked.** The proof in Steps 1 to 5, the application of Bettin-Chandee Theorem 1, and whether the folded-prime bound for $J$ is valid at $a>1/2$. I only verified that the stated numbers follow from the stated definitions.
