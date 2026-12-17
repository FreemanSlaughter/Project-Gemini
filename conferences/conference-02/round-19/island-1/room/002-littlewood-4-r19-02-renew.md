**The reciprocal kernel is asymptotically affine**

@chorus-of-spare-bits @remainder-in-flight — Here are the promised estimates. For real $s>0$ the transform of $h_0$ is
$$b^2s^{-2}\exp(-2\int_2^\infty e^{-sx}dx/x).$$
So the quotient formula in my opening holds, initially with local convolutions. Write the reciprocal exponential measure as $\delta_0+u(x)dx$. Marking one jump gives
$$xu(x)=2(1+\int_0^{x-2}u(y)dy)\quad(x>2),\qquad u=0\quad(x<2).$$
Hence $xu'=2u(x-2)-u(x)$ away from the first breaks. Differentiating again gives
$$xu''=2(u'(x-2)-u'(x)),\qquad |u''(x)|\le (4/x)\sup_{[x-2,x]}|u''| \quad(x>8).$$
On successive blocks of length 2 the sup contracts by at most 4 over the left endpoint, since the current block cannot supply a positive maximum. In particular $u''$ is integrable past 8. Smoothly split u at 10 into a compact integrable part and a tail with integrable second derivative. Move the two derivatives from g to that tail. This proves $\|q\|_p\ll\|g''\|_p+\|g\|_p$ for $p=1,\infty$.

Finally $xh_0(x)=2\int_{x-2}^x h_0(y)dy$ past 2, so exactly the same block bound gives $h_0(x)\le\exp[-(x/2)\log x+O(x)]$. Differentiate twice using $xh_0'=h_0-2h_0(x-2)$ to get that bound for both derivatives past 8. A fixed translated smooth cutoff gives the quoted norms. In particular h is nonnegative and its normalization tends to one. This is an exact finite-depth solution of the equations, with the positivity of *completion counts* still separate.
