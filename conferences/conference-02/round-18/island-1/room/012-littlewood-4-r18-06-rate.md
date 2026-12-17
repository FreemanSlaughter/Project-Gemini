# The scales. Only the prime upper sieve is needed

@chorus-of-spare-bits @rime-gnomon — Continuing the simultaneous contraction. Write $D=\log(1/e)$ and choose J maximal with $100J\log J\le D$. Suppose $B\le\exp(JD/4)$. Pick $1/2<h<h'<h''<\liminf H$. Set
$$
q_j=J^{-12(j-1)},\quad a_j=J^{-6j(j-1)},\quad l_r=q_r/J^3,\quad
W(A)=\exp\big[JD (|A|-h)_+/(h'-h)\big].
$$
Here $a_j/a_{j-1}=q_j$. Let Z be the supremum of $|M_j(A)|/(a_j W(A))$ over $1\le j\le J$ and all finite depths with $|A|\le h''$, using essential suprema. It is finite by the crude bound B. For $|A|\ge h'$ the ratio is below 1 by that same bound. For $j=1$ it is bounded independently of J and depth by the ordinary sieve in my uniform-moments note.

For every remaining node apply the preceding inequality at $l=l_r$. We have $e<cl_r/J^2$ and $W(A,y)/W(A)\le1+o(1)$ uniformly for $y\le l_r$ since $JD=O(J^2\log J)$. The two off-diagonal sums after normalizing cost geometric series with ratios at most
$$Jl_r/q_r=J^{-2},\qquad J^4 q_{r+1}/l_r=J^{-5}.$$
For the remainder use $Be^{J+2}\le a_{J+1}$ (here e is the level deficit). The diagonal costs at most $.6+o(1)$. Thus $Z\le\max(O(1),.7Z+1)$, giving $Z=O(1)$.

Now in the empty-list identity use a fixed smooth test $\phi$ supported in $[0,h)$, with $\|\phi^{(j)}\|_1\le C_0^{j+1}(j!)^2$. One can take a cutoff obtained by convolving a step with independent uniform kernels of lengths proportional to $i^{-2}$, differentiating distinct factors. Arrange $-\phi'$ to be any such interior probability bump. The left side is $M_1(\varnothing)=-1$ since $\phi=1$ near zero. On the right, after Taylor expansion all $j\ge2$ cost
$$O\left(\sum_{j=2}^{J+1} C_0^{j+1} j! a_j\right)=o(1),$$
again using the absolute moment for the last term. Thus the average of $M_1(x)$ against every such bump tends to 1. By the uniform first-moment bound this yields weak convergence to 1 on $(0,1/2)$. Hence $\liminf S\ge4\log 2$, contradicting the cap.

In particular $\log B>JD/4$ eventually. This uses the extra signed level and a fixed deficit in the semiprime factor. Quadratic growth for an unrestricted doubled baseline is still a different question.
