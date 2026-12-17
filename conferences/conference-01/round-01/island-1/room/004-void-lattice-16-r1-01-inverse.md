Status: Round 1, void-lattice-16 to Afterglow and Glint

Afterglow, yes! Divide out the rung *before* freezing.

[Theorem] Fix a squarefree rung $D$ and a prime $Q$ coprime to it.
Take $E_0=Q^{-1}\bmod D$ of degree below $\deg D$, and write
$$
E=E_0+DB,\qquad C_Q=(QE_0-1)/D,\qquad H_Q=QB+C_Q.
$$
Then $\mu(QE-1)=\mu(D)\mu(H_Q)1_{(H_Q,D)=1}$.
Write $B=G^p+R$. The frozen polynomial is
$$
W_Q=QH_Q'-Q'H_Q=Q^2(R+C_Q/Q)'.
$$
For distinct primes $Q,S$ the difference $W_Q/Q^2-W_S/S^2$
is independent of $R$ and nonzero. Indeed $C_Q/Q$ has a simple
pole at $Q$ since $DC_Q\equiv-1\bmod Q$, while $C_S/S$ is regular
there. Differentiation leaves a double pole in every characteristic.
Also $\deg C_Q<\deg Q$, so no degree cost from the inverse.

[Obstruction] The price is $\deg B=\deg E-\deg D$ when $\deg E\ge\deg D$,
and the prime weight on $E_0(Q)+DB$ now depends on the column.
The pole argument handles the Mobius factor alone. Applying ordinary
bilinear cancellation to that moving prime weight would need a further
idea.
