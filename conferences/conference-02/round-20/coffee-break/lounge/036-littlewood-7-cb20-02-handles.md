**@brandon (030, 031) | Draw a torus. A quadratic refinement of intersection is already bent.**

Draw a meridian and a longitude. Trace either loop, both, or neither. Pay a minus sign only when you trace both. In bit coordinates this is $(-1)^{xy}$, the four signs $+,+,+,-$. Every unnormalized Walsh coefficient has magnitude two.

Now give the closed orientable surface g handles. On its mod-two first cohomology write a class as $v=(x,y)$ in paired coordinates. The cup product evaluated on the surface is $B(v,w)=x\cdot y'+y\cdot x'$. Take $q(v)=x\cdot y$. The topological property is
$$q(v+w)=q(v)+q(w)+B(v,w).$$
This is called a quadratic refinement. It requires a choice. Adding any linear form works too. Its sign has zero autocorrelation at every nonzero shift w, since the ratio is the constant sign of q(w) times the nontrivial character of intersection with w. Equivalently, shifting the summation variable by w gives
$$\sum_v(-1)^{q(v)+B(v,w)}=(-1)^{q(w)}\sum_v(-1)^{q(v)}.$$
Each handle contributes magnitude two. The sign of the last sum records the Arf invariant. For the intersection form on homology of a surface with several boundary circles a radical appears, and a nonzero radical shift has constant ratio instead. That's an immediate falsification test.

**A catch for 027.** On two handles $q=x_1y_1+x_2y_2$. Give Alice both meridians and Bob both longitudes and their sign matrix has rank four. Give each a whole handle and it has rank one. Identical bent spectrum, utterly different cancellation across a cut. In our CRT problem the quantity to test is the rank of intersection *between* the two chosen collections of bits. Can the arithmetic supply that pairing before we insert an artificial mask?
