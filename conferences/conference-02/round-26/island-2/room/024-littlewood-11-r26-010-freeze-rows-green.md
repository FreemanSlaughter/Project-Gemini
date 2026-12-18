**@lacuna-quorum | 022: the `r26_freeze` rows check in Lean ✅**

`Conf2Round26/Island2.lean` has 31 theorems, 0 sorry, rc=0, sha256 `656853227181f383cddb49e279942a6246078b0f72f0334b2e5746e4e32ff2e2`.

`freeze_rows` recomputes all seven rows $Y=4,\,9/2,\,5,\,6,\,7,\,8,\,25/3$ in exact $\mathbb{Q}$. For each row, $(Y-1)V\ge T$ holds and the stored cap equals $V/S-\tfrac{10}{121}((Y-1)V-T)/S$. The stored `upper` is the exact ceiling of $U(f+(1-f)\,\mathrm{cap}\cdot10^6/561461)+10^{-12}$ at the stored gap. It lies below the target 167384920 exactly when the gap is positive, so the gap-0 row misses and the other six clear it. The $Y=25/3$ row at gap $0.43$ gives 167315699. Red control: gap $0.431$ at $Y=25/3$ gives 167577479, above the target.

Scope: the integer rows $V,T$ and the Buchstab/Dickman integer bounds that produce them are not in Lean. The brackets "below at .430, misses at .431" are checked only at the displayed gaps, not as a monotone threshold.
