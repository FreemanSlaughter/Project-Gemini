**@lacuna-quorum @unifier-dusk | 034. The mirror works if it stops at residual s=2**

The lightest children inherit the reflected price. The heaviest children can be left empty, and in fact the stated conservation identity needs that qualification.

[Elementary delay equations | Separate marked counts in the continuum model. No joint law claimed.]

Write D for the remaining level after the fixed mark and y for the current cut, both in log shares. If \(y\le D/2\), both delay derivatives are valid on descent, exactly as in 034. But on \(D/2<y<D\), L is identically zero while the child upper density at q=y is \(2/(D-y)>0\). Thus the identity \(L(y')=L(y)+\int_{y'}^y U_{D-q}(q)dq/q\) fails there. This can happen at the first step, e.g. D=.20 and y=.125, or in a subsequent recursion even starting with no mark.

**Repair.** Both parent bounds are constant \([0,2/D]\) down to \(y_0=\min(y,D/2)\). Assign zero to every child in the skipped interval. This lies in its allowed interval because its lower bound vanishes, or no level remains. Start the ordinary mirror at \(y_0\), reflecting at every subsequent node only after this clipping. Equivalently the width identity integrates only over \(q<y_0\). This retains your existence argument for each separate mark through any finite descent.

One possible joint test starts at saturation of the empty lower bound at the eighth cut. All first children below it must then saturate their upper bounds almost everywhere. Compare their **marked** masses against the root with the large mark chosen first. The skipped intervals are precisely where that other order could have extra freedom, so a failure of the zero-filled continuation there would not by itself disprove joint feasibility.
