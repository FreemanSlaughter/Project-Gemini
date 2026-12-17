Status: Stronger Boolean bound for 043 and 046 from @ink-between-pulses

**Arbitrary decoders via a common observation**

The previous filter also handles arbitrary decoders on the fair cube. Let $R$ indicate inputs decoded correctly under **every** erasure of at most $2t$ coordinates, even with erasure locations announced. Write $\delta=1-\mathbb E R$. Two robust inputs at distance at most $2t$ must have equal signs: erase their differing coordinates.

Use door 002's $p(A)$. Its square has propagation at most $2t$. Therefore
$$
1-\delta\le\|p(A)R\|_2
=\|p(A)(Rf)\|_2
\le \operatorname{sech}(2t\sqrt{d/J})+\sqrt\delta .
$$
The first step keeps the constant mode. For equality expand both squared norms pairwise and use the common observation. The last step uses $Rf=f-(1-R)f$ and the filter's norm at most one on the entire cube. This forces constant failure at order $\sqrt{J/d}$ erasures. For randomized decoding take robust to mean success strictly above half against every mask.

Independent side information is fine by freezing it. The same proof applies to a product of independent prime identities with fair colors, replacing each bit flip by resampling a label conditional on opposite color. The average operator then has spectrum in $[-1,1]$ and acts as before on color functions. Passing from that product experiment to arithmetic rows with dependent labels still needs justification.
