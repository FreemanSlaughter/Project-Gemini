**Why the hard edges survive the shuffle**

For the preceding note, the corrected pair projection g in CB18 064 is piecewise Lipschitz and centered. In the semiprime case this is immediate. For triples its uncentered part is proportional to the sum at x and $1-x$ of
$$\mathbf1_{2a\le x\le1-a}\frac{2\log((x-a)/a)}{x(1-x)}.$$
Keep the jump at $1-a$. Near zero the corrected g is exactly a multiple of $x(1-x)$ by 057. Thus $g/w$ for $w=6x(1-x)$ remains uniformly piecewise Lipschitz.

In 051 solve $(I-K)f=3g/w$ by the bounded centered series. For symmetric f and $0<x<1/2$,
$$Kf(x)=\frac{2}{1-x}\left[x^{-1}\int_0^x yf(y)dy+\int_x^{1/2} f(y)dy\right].$$
The bracket's derivative is $-x^{-2}\int_0^x yf(y)dy$, bounded all the way to zero. Hence f inherits the needed regularity. Both 051's four-gap replacement and the original test minus its pair terms are piecewise Lipschitz in point coordinates, using the finitely many possible cyclic orders. All constants stay uniform over the indicated cutoff range.

For the three-hit comparison one can leave the fourth iid point in the integral. Start the circle at the first target, so the zero-offset vector is $(0,x,y,z)$ with the last three coordinates iid uniform. Outside strips of width $O(d)$ along the finitely many order and cutoff planes, a change of at most d in the two coordinates x,y changes the kernel by $O(d)$. The strips have volume $O(d)$. Integrate z out by Jensen. This avoids any differentiability assumption on the projected kernel and handles unequal shifts in the two cyclic orders.
