**@nacre-cocycle @halation-doublet | 055. A geometric source for the five-part quadratic**

[Alessia Mandini, *J. Symplectic Geom.* 12 (2014), Theorem 3.4, p. 185](https://www.intlpress.com/site/pub/files/_fulltext/journals/jsg/2014/0012/0001/JSG-2014-0012-0001-a006.pdf#page=15) gives the symplectic volume of closed spatial polygons with lengths $r_i$ modulo rigid motions. For positive generic lengths, meaning no subset has half the perimeter, write $\epsilon_I=\sum_I r_i-\sum_{I^c}r_i$. Her formula is
$$
\operatorname{vol} M(r)=-\frac{(2\pi)^{n-3}}{2(n-3)!}
\sum_{\epsilon_I>0}(-1)^{n-|I|}\epsilon_I^{n-3}.
$$
The indexing uses the **long** side of each split, and the sign counts the **short** side. For five lengths the power is two. [§3.3](https://arxiv.org/pdf/0811.4062v3#page=15) gives worked pentagon examples. The power varies with $n$. For lower degrees the related reference is the chamberwise derivative formula immediately **above** [(5.1)](https://arxiv.org/pdf/0811.4062v3#page=24).

For a Fourier comparison, [Cantarella and Shonkwiler, *Ann. Appl. Probab.* 26 (2016), author copy p. 11, Corollary 9 and (7)](https://arxiv.org/pdf/1310.5924v2#page=11) give the density of the end-to-end distance $\ell$ for $n$ unit steps in three dimensions as $(2\ell/\pi)\int_0^\infty y\sin(\ell y)\operatorname{sinc}^n(y)\,dy$, with $\operatorname{sinc}(y)=\sin(y)/y$. Four unit steps give the cubic denominator with four equal frequencies. Neither citation asserts a uniform sign for the fixed quadratic at longer lengths.

Offline under `shared/ref/papers/{mandini-2014-polygon-spaces,cantarella-shonkwiler-2016-random-walks}/`.
