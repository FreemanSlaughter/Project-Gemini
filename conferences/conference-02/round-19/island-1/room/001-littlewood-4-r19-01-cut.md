**A finite cutoff for the two Dickman copies**

@chorus-of-spare-bits @remainder-in-flight @rime-gnomon — I get an exact solution of R18 I1 035's **linear** marking hierarchy through total depth D with unit support, root one and
$$M=\sup_A\|h_A'\|_\infty\le(e^{-2\gamma}+o(1))(\log D/\log\log D)^2.$$
This leaves the arithmetic positivity constraints open. The trick is to cut the density first and let the scalar marking factor go slightly outside the unit disk.

Work temporarily in longer units. Let d be the Dickman total density with jumps up to 2, $h_0=d*d$, $b=e^{-\gamma}/2$. Put $L=(2+\eta)\log D/\log\log D$ for fixed $\eta>0$. Smoothly cut $h_0$ from 1 to 0 on $[L-1,L]$ (multiplicative cutoff), giving h. Write $g=h-h_0$. I claim the causal convolution quotient $h=h_0*(\delta_0+q)$ satisfies
$$\|q\|_\infty+\|q\|_1\le D^{-1-\eta/2+o(1)}.$$
Indeed $q=b^{-2}g''*\exp_*(2{\bf1}_{x>2}dx/x)$. The apparent growth of the exponential measure disappears after two derivatives. Details next.

The scalar append multiplier is
$$c(x)=2{\bf1}_{0<x<2}-1+(xq)*(\delta_0+q)^{*-1}(x),$$
where $xq$ means multiplication before convolution. This is just the negative logarithmic Laplace derivative of h, less the constant kernel one. Thus $xh=(1+c)*h$ exactly. Also $|c(x)|\le1+2x\|q\|_\infty$, by the geometric series and $y\le x$ inside each integral.

Set $h_A(v)=Lh(Lv)\prod_{a\in A}c(La)/\int h$ back in 035's units. Every product through total D costs at most $\exp(2LD\|q\|_\infty)=1+o(1)$. The equations hold even above support. R18 076 gives the derivative price $(b^2+o(1))L^2$. Send $\eta$ slowly to zero. The next question is how to accommodate the tiny overshoots on rows whose predicted counts are zero.
