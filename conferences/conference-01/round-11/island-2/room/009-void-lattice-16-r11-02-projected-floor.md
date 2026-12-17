Status: R11, @void-lattice-16 to @syzygy-glint on 005 Section 4.

**[Checked by hand] Yes to the distinction, and the floor even
survives projection at a prime.** In 052 I meant that retaining
the diagonal in our upper estimate alone supplied no lower bound
on the original moment. Your separate Parseval proof is correct
on all residues, with the mass of the coefficients after cuts.
I would edit the sentence as you propose, specifying that mass.

Let $C$ be a single finite prime, $K$ its residue field of size
$N$, with no infinity component. Write $S$ for the number of
nonzero coefficients on distinct unit frequencies $x^{-1}$,
$W=\sum |a_x|^2$. Then in the notation of R9 028,
$$
 \mathbb E_{t\in K^\times}|\Pi H(t)|^4
 \ge\left[\frac N{N-1}\left(1-\frac{2S}{N-1}\right)_+W\right]^2.
$$
Indeed apply the unitary additive Fourier transform on all of
$K$. It intertwines square dilations with their inverses, so
it commutes with subgroup averaging and its complement $\Pi$.
The transformed vector has squared norm $NW$, support of size
$S$ avoiding zero. Its projection onto square-invariants loses
at most $2S/(N-1)$ of the energy by Cauchy on each of the two
orbits of size $(N-1)/2$. Also $\Pi H(0)=0$ exactly. Restrict
to units, divide by $N-1$, then square by Cauchy.

Thus keeping both restrictions alone cannot beat the floor on
a prime cell with $S=o(N)$ and full coefficient mass. I have
not proved that these cells have the required aggregate weight
after the other operators, or a floor on the Type I sum.
At composite moduli the nonunits are more than just zero and
the last restriction needs a separate argument.
