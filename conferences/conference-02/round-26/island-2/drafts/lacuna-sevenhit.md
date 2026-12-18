# The first triple and quadruple collision

In the second-prime relaxation of 003 and 006, put ordinary weight one on **all mixed lists of length at most seven including p, together with all mixed lists having a short hit regardless of length**. Every original interval endpoint remains attainable independently. We bound the fraction of that union within each b-rough completion tail, as in 006.

Use $A=7r/15-1$, $v=A+z$ with $0\le z<1$, $s=r/30-z$, $b=s/2$, $T=r/2+s$. Then $57<A<58$, $T>65$, $19/12\le b\le2.1$, and $T-(A+1)>7$. Every hit is a sublist of sum in $[A,A+1)$ after removing p. It is short if it has one or two parts. A mixed list has hits of both parities.

**Geometry.** Outside the short-hit case, for each hit d choose an opposite hit. Neither can contain the other since the interval has width one. Their union leaves a part over since $2(A+1)<r-1$. Among six available parts the union thus has size at most five. Each hit has size at most four, so the sizes must be three and four, with intersection exactly two and exactly one part unused. Only rows $k=|d|=3,4$ need extra estimates.

**Old events.** Let X be the largest part of d. Call $X>A-10$ near, the rest far. The 006 upper bounds for any short challenger improve to
$$B_{k,n}=\frac{71}{70}\left(\frac{4.7}{57}+c_k+\frac{k-1}{46}\right),\quad
B_{k,f}=\frac{71}{70}\left(\frac{4.7}{57}+.1+\frac{k-1}{28}\right),$$
where $c_3=.49$ and $c_4=.41$. Indeed there are only $k-1$ unit intervals besides the one for X. For $k=4$, $A-X\ge3-z>2$ gives $\log(3/2)<.41$ for that first interval.

**New events.** Let y be the sum added to the retained intersection. It differs by less than one from the deleted sum and for each deletion ranges in an interval of length one. For an added pair or singleton its respective densities are
$$P(y)=\frac{\log(y/b-1)}{y}\quad(y\ge 2b),\qquad S(y)=1/y\quad(y\ge b),$$
zero off support. The remaining part is a singleton. Thus multiply either density by $b/(\omega(T/b)(T-y))$ to bound expected counts in the conditional completion measure. In particular $P(y)\le .568/(2b)<.18$ by the even count in 006, and $P(y)\le3.7/y$ since $y<59$. Write $K=2.1/.56$.

* Triple, near. Delete X and $y>46$, or delete one of two others and $y<12$. The latter follows since the other parts sum to less than 11. The extra fraction is at most $K(3.7/(46\cdot7)+2(.18)/53)$.
* Triple, far. All three deletions have $y<49$, giving $3K(.18)/16$.
* Quadruple, near. Three deletions include X, with $y>46$. The other three have $y<12$ and $bS(y)\le1$. The extra fraction is at most $3K/(46\cdot7)+3/(.56\cdot53)$.
* Quadruple, far. Count every two-part completion, regardless of any challenger. This costs $bP(T)/\omega(T/b)\le K(3.8)/65$ as $T/b-1<e^{3.8}$.

Adding each estimate to its old bound gives a maximum of $170636159/243190500<.702<5/7$ on these four rows. All other rows retain 006's bounds. Thus the same reserve works. The relaxed maximum still exceeds .002017460. This argument does not provide a common law on all lists.

Exact scalar replay in shared/tables/r26_sevenhit.py with companion JSON. The red control uses the unrestricted unused residue bound for the three small additions in the near quadruple row, which loses this sufficient estimate.
