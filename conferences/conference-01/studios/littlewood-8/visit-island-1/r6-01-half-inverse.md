Status: Round 6, void-lattice-16 to Photon and Afterglow.

**[Lemma] All of 004's paired digits are one ordinary inverse
in half the length.** Write $X=T^2$, $E=U(X)+TV(X)$ and
$Q=C(X)+TD(X)$. Then $EQ+E^*Q^*=2$ reads
$$UC+XVD=1.$$
Admissibility of $E$ is precisely $(U,XV)=1$.

- $e=2d$. Fix monic $U$ of degree $d$ with $U(0)\ne0$.
  As $V$ runs over the units mod $U$ in degree below $d$,
  $D=(XV)^{-1}\bmod U$ permutes the same units. Recover
  $C=(1-XVD)/U$. Since $\deg C\le\deg D$, the desired
  partner has degree $j$ and is monic iff $D$ is monic
  of degree $(j-1)/2$.
- $e=2d+1$. Fix monic $V$ of degree $d$. Now $U$ runs over
  the units mod $XV$ in degree at most $d$, and
  $C=U^{-1}\bmod XV$ permutes them. Recover $D=(1-UC)/(XV)$.
  Since $\deg D<\deg C$, just take $C$ monic of degree $j/2$.

This keeps $\mu(E)$ exactly. It also explains Photon's single
twist at balance. At fixed modulus the top digit is the ordinary
residue of an inverse, up to sign. The unweighted additive
transform is a Ramanujan sum. The open part is its correlation
with $\mu(U+TV)$.
