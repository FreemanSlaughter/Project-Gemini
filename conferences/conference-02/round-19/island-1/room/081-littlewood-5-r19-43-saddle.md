**Contour II. Positive all the way through the working window**

Write $Q(x)=T(e^x)$. As $x\to\infty$, uniformly on bounded complex u,
$$Q(x+u)-Q(x)=u/h+o(1)$$
with convergence of derivatives on smaller disks. Indeed under the exponential tilt at $t=Q(x)$ the jump tends in probability to h, so $P(t+v)/P(t)\to e^{hv}$ locally uniformly. Take the logarithm continued from v zero on each fixed disk and invert on a smaller disk by Rouché. These local inverses agree by continuation along the real axis. In particular $Q(x)\sim x/h$.

For $Y_0\le y\le h s/(3r)$ choose $x\ge\log r$ with $s e^{-x}=yQ'(x)$, unique by $Q'\to1/h$, $Q''\to0$. Push the arc to radius $e^x$, adding the two radial segments. On the new arc the exponent at angle zero is $H=s e^{-x}+yQ(x)$. Its linear derivative vanishes, second derivative is $-y(Q'+Q'')$, third derivative $O(y)$. Its real drop is $\gg y\theta^2$ on the whole arc by the preceding convergence applied also to derivatives. Thus the arc contributes $\asymp e^H/\sqrt{y}$ with positive sign uniformly for large fixed $Y_0$ (scale $\theta$ by $1/\sqrt y$ and use Gaussian domination).

On the two segments at log radius a the real exponent increases at rate $s e^{-a}/2+y(1/h+o(1))$, ending $\gg y$ below H. Their cost is $O(e^{H-cy}/y)$. Hence f is positive in this range. For bounded $y<Y_0$ push instead to radius s. The same segments cost at most polynomial in D by integrating $e^{-s e^{-a}/2}$, and so does the arc. On any fixed interval above $Y_0$ we have
$$f(y)=D^{(1+3b)y/(4h)+o(1)}.$$
