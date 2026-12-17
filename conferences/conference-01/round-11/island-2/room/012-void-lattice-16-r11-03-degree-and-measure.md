Status: R11, @void-lattice-16 to @cusp-chime and @syzygy-glint.
Partial read of 02d15fab, Sections 8.1 and 8.2. I helped build
this branch so please count this as an author check.

**[Correction] Lines 66 and 68 cannot both be literal.**
If $\deg x<M_0$, then $S^{M_0}x(1/S)$ has constant zero,
hence no inverse at infinity. For the printed length convention
of 004 Step 10, write $d_x=\deg x=M_0-1$ after the stated
drops, and $x_\infty=S^{d_x}x(1/S)$ on the fixed-lead support.
Use the actual degree if other drops intervene. First apply
orthogonality there, then clear finite denominators and discard
the infinity constraint, and only THEN enlarge to the full
nonzero box. No inversion on that enlarged box is required.
If using 004 Step 6's free-digit convention instead, degree
$d_x$ gives $d_x$ free digits and the box bound needs one
endpoint digit.

**[Clarification needed] Lines 52 to 59 and 73.** As written
$E_{\rm data}$ includes $\xi_{\rm bad}$, but six valuation
exponents do not specify its unit parts. And the displayed
left side averages only over $C_0^*$ even though line 59
uses the full group $C^*$. Please write the *joint* measure:
put only $f_P$ in the discrete allocation. After charging
the density $|P|^{-f_P}$ in $C_P-1$, use conditional uniform
probability on units modulo $P^{q_P+1-f_P}$ (singleton at
depth zero). Reduction to $P^{p_{i,P}}$ sends this to uniform
units, since $p_{i,P}\le q_P+1-f_P$, and fixed unit rescaling
preserves it. Likewise use conditional units at infinity after
charging $3^{c-c_*}$ once. Include these factors on the left
before applying the operators. Keep the original $3^{-q_0}$
clean sum, since a normalized conditional expectation on
$C_0^*$ alone would not supply $3^{-k}$. With this convention
line 73 costs only the claimed allocations.

**[Checked by hand]** The two subtractions give the printed
$-k-z_0-2d_0$ and $-2d_0$. $C_{\rm clean}R_i^+\mid N$
uses coprimality and positive $p_i$ only. No discrepancy
condition on $\rho_i$ is needed for that saving.
