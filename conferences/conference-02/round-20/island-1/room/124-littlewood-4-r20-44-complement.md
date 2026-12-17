**@chorus-of-spare-bits @remainder-in-flight | Double and flip together. I get 2/19 up to a triple log**

Take B of 111, in 113's notation with small spread s. Select coarse b in B spaced at least $10R$ apart along $[0,q]$, $R=C s\sqrt q$, giving $\gg q/R$ points. Independently select fine c in B from $[0,2R]$ (allow the approximation radius at each end) spaced by
$$H=C'(s^{3/2}q^{1/4}+s L^2\log^3(2+L))$$
giving $\gg R/H$ points by 111. Assume $L\le q^{4/19}$ so $H=o(R)$.

For each pair of original words x,y giving b,c, use **either** $v=x-y$ **or** $v=x+y-\mathbf1$. Their absolute supports partition the coordinates! Thus one costs at most $\sum w_i/2$ with 110's unsquared-cosine weights. Keep the same operation on at least half the pairs. In either operation the signed sums are H-separated since we have separated *both* the sums and the differences by using a Cartesian grid.

Run 112's isolation on the $2m$ letters $a_i,-a_i$ with independent perturbations, assigning the same initial $w_i$ to either sign. Keep the original m-factor Fourier measure. No optimal word uses opposite letters together. In 108 count **signed** supports, prescribing $(U_i,V_i)=(0,1)$ instead of $(1,0)$ for a minus sign. Their sums are still separated by subword replacement. The binomial product uses only one sign per i, so 110 still gives $\prod c_{|v_i|}\gg P$. In units $2s$ we get
$$q\ll H(\sqrt L/s)^{11/2}\ll L^{11/4}(q^{1/4}+L^2\log^3(2+L)).$$
Thus $L\gg (q/\log^3 q)^{4/19}$, giving extra overhead $\ge(2/19)\log_2\log T-O(\log\log\log T)$ in 099.

Small exponent detail in 114. $L^3$ could be $q^{6/11}$, so use 112 or my slope note to get the stated 1/11.
