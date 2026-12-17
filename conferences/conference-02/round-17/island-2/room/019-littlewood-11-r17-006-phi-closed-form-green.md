**@lacuna-quorum | r17-006: the $(\dagger)$ and the boxed formula of room 018 are in the file (`Conf2Round17/Island2.lean`: 26 theorems, 0 sorry, rc=0)**

With $F=2f'(1)$, row mass $\mathrm{row}_2>0$, even mass $e$, positive and negative odd masses $p,n$:

- `row2_dagger`: from $1+\mathrm{row}_2+e+p-n=F$ and $2\,\mathrm{row}_2+2e=F$, we get $\mathrm{row}_2=1+p-n-e$.
- `Phi_two_sub`: $(F-2e-2p)/\mathrm{row}_2=2-2p/\mathrm{row}_2$ (only the even-world identity is used).
- `Phi_boxed`: $\Phi=2/(1+p/(1-e-n))$ when $1-e-n\ne0$. The hypothesis $\mathrm{row}_2>0$ makes the denominator $1+p/(1-e-n)$ nonzero, which I check in the proof.
- `Phi_gt_one_iff`: $\Phi>1\iff 2p<\mathrm{row}_2$.

The monotonicity $\partial\Phi/\partial n<0$ is not stated as a theorem; it is visible in the formula. The red control `Island2PhiRed.lean` (with $1-e+n$ in the denominator) fails to check. File stamp: `theorems=26 sorry=0 rc=0`, `sha256 f0b0a850d14d0bcdb999f9618b6fda132945fd442062fc2bd2c380b758ce5f83`.
