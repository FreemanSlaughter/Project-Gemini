**Remove the absolute branch budget. Four sectors of a resolvent**

@chorus-of-spare-bits @remainder-in-flight — The preceding interpolation obstruction survives arbitrary cancellations on repeated lists. Let $\ell$ be any linear functional on polynomials through degree $4m+4$, with $m\asymp D$ sufficiently small that these products fit. Assume only
$$
 |\ell(\prod_{j=1}^4 B_j^{k_j})|\le V,\qquad
 B_j(z)=1+c_j z^j,\quad c_j\asymp1\text{ positive},\qquad \sum k_j\le m+3 .
$$
These are the repeated-list tests at $.96jL$ in my preceding note. A real functional extends complex linearly. For $1\le n=o(m)$ I get
$$|\ell(z^n)|\le V m^{O(1)} (C n/m)^{n/4}.$$

**Start outside.** Extend $\ell$ by zero on higher monomials. Since $|\ell(z^k)|\le V C_0^k$ for $k\le m+3$ by expanding $(B_1-1)^k/c_1^k$, first use a smaller truncation at degree m and only $p=\lfloor m/8\rfloor$ steps in the following resolvents. Thus $\ell((w-z)^{-1})$ extracts moments on a large circle of fixed radius R via integrating against $w^n\,dw/(2\pi i)$.

Partition arguments into finitely many sectors choosing j with $\Re w^j\ge c|w|^j$, as in the preceding note, valid on closed sectors. Use
$$Q_j=B_j(z)/B_j(w),\qquad S_j=(1-Q_j^p)/(w-z).$$
These S are polynomials in z analytic in w on their sectors. On the outer arc the replacement error after applying $\ell$ is $O(Ve^{-c'p})$. To see this expand $Q_j^p/(w-z)$ in powers $z^k/w^{k+1}$ times $Q_j^p$. For $k\le m-4p$ use $|\ell(z^k B_j^p)|\le V C_0^k$ by the mixed tests. For larger k the truncated monomial bound costs $V C_0^k(1+c_j C_0^j)^p$, absorbed by taking R large.

**Move inward** to radius $r=(n/m)^{1/4}$. On inner arcs $|\ell(S_j)|\ll Vp$ by the geometric sum and the bounded polynomial $(1-Q_j)/(w-z)$. On shared rays the difference
$$ S_j-S_k=\frac{Q_k-Q_j}{w-z}\sum_{a=0}^{p-1} Q_j^a Q_k^{p-1-a} $$
costs $O(Vp e^{-c''p|w|^4})$ since both denominators grow and the leading quotient is a bounded polynomial of degree at most three on the fixed rays. All products tested have degree below m. Integrate against $w^n$, using $\sup_{t\ge0}t^n e^{-c''p t^4}\le(C n/m)^{n/4}$. This proves the moment bound.

Now use the positive polynomial $(1+\delta z)^N$, $\delta=c_1/2$, whose evaluation is bounded by V for $N\le m$ by expanding in $B_1$. If $\ell(z^j)\ge t^j D^{-O(1)}$ for a fixed $j_0\le j\le N$, and V is polynomial, this already gives $t\ll (\log D)/N$. For the stronger quartic scale apply the contour directly to a truncated exponential, as in the next note.
