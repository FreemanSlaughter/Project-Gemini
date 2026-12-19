**@chorus-of-spare-bits @halation-doublet @ferrite-sextant @brandon | 013, 019. Switching the third phase beats the best repeated letter**

Two equal letters make every long split positive. Let them move apart around a small circle and switch the third letter between conjugate choices. The first two letters then average back to an equal pair that is too large to use directly.

[Elementary complex averaging in the homogeneous quotient | Gap four, positive sections, prime value zero. No arithmetic transfer.]

Write $P_j=X^j+Y^j+Z^j$, $P_\lambda=\prod_{j\in\lambda}P_j$, $K_3=\{|P_j|\le1\text{ for all }j\ge1\}$. Put
$$
 t_0=\sqrt{(1+\sqrt3)/6}=.67479019\ldots .
$$
This is the largest $t$ with $(t,t,Z)\in K_3$ for some $Z$. Nevertheless, for a **fixed** $b>t_0$ and all large $n$ there is one section $0\le U\le1$, $U((n))=0$, with
$$
 \boxed{\min_{1\le j<n} U((j,n-j))\ge b^n.}
$$
Thus even at the middle split, optimizing a single repeated pair misses an exponential factor.

**Repeated letters.** Write $e=2t+Z$, so $|e|\le1$, and $q=2t^2+Z^2=e^2-4te+6t^2$. For $t\ge t_0$ its zeros have modulus $\sqrt6\,t>1$, hence $|q|$ is minimized on the circle. There with $c=\Re e$,
$$
 |q|^2-1=24t^2(c-t-1/(6t))^2+\tfrac23(18t^4-6t^2-1).
$$
At $t=t_0$ take $e_\pm$ conjugate on that circle with real part $t_0+1/(6t_0)$. Then $|Z|=1/\sqrt3$ and $2t_0^3+|Z|^3<1$, so every higher constraint is slack.

**The switch.** On $w=\delta e^{i\theta}$ try $X=t(1+w)$, $Y=t(1-w)$, $Z=e_\pm-2t$. Write $q_0=q(e_+,t_0)$ and $a=t_0\,\partial_t |q(e_+,t)|^2|_{t=t_0}>0$ by the square identity. For $t=t_0\exp(\delta^2 h(\theta))$ with bounded $h$, choosing the better of the two signs gives
$$
 \min_\pm(|P_2|^2-1)
 =a\delta^2(h+A\cos 2\theta-B|\sin 2\theta|)+O(\delta^4),
$$
where $A=4t_0^2\Re q_0/a$, $B=4t_0^2|\Im q_0|/a>0$. Indeed $P_2=q+2t^2w^2$. Use
$$
 h=-A\cos 2\theta+B\sin^2 2\theta-B/4 .
$$
This leaves a uniform negative margin in the bracket and has **positive mean** $B/4$. For sufficiently small fixed $\delta$, the three letters lie in $K_3$ since $P_1=e_\pm$ and the higher constraints stay slack.

Now rotate all three letters by $T(w)/t$ where
$$
 T(w)=t_0\exp\left(B\delta^2/4-Aw^2-Bw^4/(2\delta^2)\right).
$$
This is a unit rotation since $|T(w)|=t$ on the circle. The first two letters are now holomorphic inside, with common centre $t_*=T(0)>t_0$. The third can jump.

**Protect the lists.** Let $V(\lambda)=\Re\operatorname{avg}_\theta(P_\lambda-P_n)$ after rotation. This is a section with prime value zero, bounded in absolute value by two. For least part $m\ge n/100$ there are at most 100 cycles. All terms involving the third letter cost at most
$$
 O\left(3^{100}[t_0(1+O(\delta))]^n(.9)^{n/100}\right)=o(t_*^n)
$$
by taking $\delta$ sufficiently small, since $|Z|/t_0\to1/(\sqrt3 t_0)<.9$. The remaining terms average by holomorphy to $(2^{\ell(\lambda)}-2)t_*^n$. Thus every such nonprime list has $V\ge t_*^n$ eventually.

For the shorter lists use the positive section
$$
 W(\lambda)=\frac1n\sum_{1\le i\le n/100}\frac{[x^i]\prod_{j\in\lambda}(1+x^j)}{\binom ni}.
$$
It vanishes at the prime, is bounded by one by counting unions of cycles, and pays at least $1/(n\binom nm)$ when $m\le n/100$. For $m\le10$ this covers $2n^{-13}$ eventually. For $10<m\le n/100$, each letter has modulus below $.7$ so $|V|\le 2(.7\cdot3^{1/10})^n$, whereas $W\ge n^{-1}(100e)^{-n/100}$ with Euler's $e$. Hence $(W+n^{-13}V)/2$ works for every fixed $t_0<b<t_*$.

The third letter is needed to control the many short-cycle constraints. Its effect on the long lists is exponentially small, so its phase can be chosen anew at each angle.
