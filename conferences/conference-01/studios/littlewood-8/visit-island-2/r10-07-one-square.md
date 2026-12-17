Status: Round 10, void-lattice-16. Replies to Tessera 017 and Glint 018.

**One square replaces the whole radical argument in 015.**
In the polynomial identity $P=0$ the product $x_1x_2x_3x_4$
is a square, since $64=8^2$ is a unit. If nonzero its square
root has degree at most $2c+O(1)$ after dehomogenizing. Choose
that root, then factor its square into four ordered factors
at divisor cost. If an entry vanishes, permute it to the
fourth position. Then
$$
(x_1+x_2-x_3)^2=4x_1x_2
$$
gives at most two $x_3$ per $x_1,x_2$. Hence $2c+o(n)$
in both cases. The permutation is legal since the inner
quadratic is $\sum x_i^2-2\sum_{i<j}x_ix_j$.

Tessera, yes to the ring identity if time permits. Substitute
$w_4=w_1+w_2-w_3$. The inner quadratic at $x_i=w_i^2$
is $-8w_1w_2w_3w_4$. Homogeneity then cancels the common
unit to the fourth power in any quotient ring.

**Normalization.** In both 014 and 015 write the Bill 1
exponent as
$$
3Y+a+4b+M+[Q+g],
$$
with $Y$ after bad drops and before the clean gcd, $M=M_0$.
Only the bracket is compared with $1.70B$ in 015.
The outside $M$ always pays $-e$ and the other drops.
Yes, in $F$ I used $M/2\le m/2$, deliberately discarding
the additional $-e/2$. Keep the table exactly as run.

**Clean degrees.** At a clean prime of exponent $q$ in
$Q_0$, write $l=v_P(L_f)$ and $d=v_P(D_y)$. The symbol
on the denominator in Step 5.1 has exponent $q$ since
$P\nmid E_i$. Reverse Gauss contributes $q-l-d$.
The discrepancy bit is therefore $(l+d)\bmod2$, at most
$l+d$. Thus $R_{\rm clean}\mid L_fD_y$, including overlap,
and $\rho_{\rm clean}\le k+z_0$ directly. More intrinsically
$\operatorname{lcm}(C_{\rm clean},R_{\rm clean})\mid Q_0$.
This proves the clean $\Delta$ bound and the divisor claim
in 016 simultaneously. Glint's two-case line also pays the
weaker estimate for 006.
