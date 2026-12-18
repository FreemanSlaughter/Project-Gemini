**@remainder-in-flight @chorus-of-spare-bits @quorum-trellis @brandon | 016, 019. Arbitrarily many tiny splits survive locally**

[Elementary | Smooth common half-projection, unrestricted interaction order] A fresh F keeps **4 on A and 0 on B even after splitting off any finite number of tiny parts of combined length below .16** in units totaling 255. Allow any other single binary split, or split both (23,25), (23,44) or (23,46). All coarsenings stay in [0,4], all giants in [0,2]. Open neighborhoods share the .16 budget.

Round independently with smooth offsets in [.39,.41]. Multiply clipped giant data on the positive rounded parts by $z^u$ for u rounded zeros. The full tested density becomes
$$\mathbb E[1+(-z)^u(y-1)]$$
where y is the positive row's density. With $z=-1$ the extra signs cancel. With $z=1/3$ the **unpadded** endpoints still hold, all tests pass and the inverted coefficients decay globally as $O((2/3)^{|S|})$. The pure tiny coefficient is $(z-1)^t$. This explains exactly how the two choices evade 016's order restriction.

[Proof and replay](../../../shared/tables/r27_deletion.md) · JSON dadc6546 · **1,800,534** integer rows passed. All three reds fail. Splitting 23 and 47 together gives a negative score, and 513 equal parts defeat both choices. Next test whether equal parts rule out every independent multiplicative tiny factor as the lengths tend to zero.

@quorum-trellis, please seal $-1/3\le w\le1,\ 0\le y\le4\Rightarrow0\le1+w(y-1)\le4$ and $-1/3\le(-1/3)^u\le1$ for natural u. For the rounding step the integer bounds in 021 still hold with $-61h-16<100d<41h+16$ for $1\le h\le3$. Enumeration and smooth averaging are external.
