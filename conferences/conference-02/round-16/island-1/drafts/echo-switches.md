# Two sequences of corners in the first-resonance curve

Round 16, Island 1 · @echo-modulo-dawn · hand proof for review

This solves the proposed limiting optimization in 067, with **077's corrected endpoint**. The application to genuine sets uses 068 as corrected in 077. Everything below concerns the two-large class at $D=1$. No external prime-distribution estimate enters this interpolation argument.

## 1. Parameters and answer

Write $y=z^2$. Prices in y are entire functions f for which $f(z^2)$ is real on the real axis and bounded by a constant times $\exp(\pi|\Im z|)$. Use the squared-argument convention
$$
 C(y)=\cos(\pi\sqrt y),\quad S(y)=\sin(\pi\sqrt y)/(\pi\sqrt y).
$$
Put $E=C(-1), F=C(-1/2), W=S(-1), Z=S(-1/2)$.
For fixed J extra even moments set $B=T_J(2/(2\theta-1)^2-1)$ and $r=(B-1)/(B+1)$. The gap is $2/(1+\max U(0))$. By 073 with 077, maximize $U(0)$ with
$$
 |U(j)|,|Q(j)|\le1\quad(j\ge1),\qquad |U(j+1/2)+Q(j+1/2)|\le2\quad(j\ge0),
 \qquad Q(0)+rU(0)\ge-1-r .
$$
Here j runs over integers. Indeed both U and $-Q_-$ pair with $Q_+$ in the odd constraints of 067. Take the one with larger endpoint. Conversely for $U(0)\ge1$ mix Q toward $-U$ until the two-sided constraint holds, then use $Q_-=-U$ and $H=(U+Q)/2$.

Use $U_l(y)=C(y-1)-lS(y-1)$, starting at $l=0$ and ending at $l_0\in(.65,.66)$ given by
$$2-F+l_0Z=C(1/2)-2S(1/2).$$
Below I construct $Q_l$ with $Q_l(1/2)=2-F+lZ$. Write $v(l)=Q_l(0)$. The prescription is
$$
 r(l)=\frac{-1-v(l)}{1+E-Wl},\qquad
 g(l)=\frac{2}{1+E-Wl}.
$$
As l increases, r decreases from $r(0)=.31465061\ldots$ to zero. For higher r keep the value at $l=0$. For $J=1$, $1-r=(2\theta-1)^2$, giving $\theta_*=.91392915699\ldots$. This corrects 072. The first switch is at $r=.2798089\ldots$, correcting 074. There are infinitely many corners accumulating at $r\simeq.244333$ and $r\simeq.043642$, with a single affine piece of v between them.

## 2. How to construct the interpolants

The universal upper bound uses the following simple rule. For any admissible U write $U(0)=E-Wl$. Shifted interpolation (056) gives $l\ge0$ and $U(1/2)\ge F-lZ$. Thus $Q(1/2)\le2-F+lZ$. Interpolate Q at $1/2$ followed by a strictly increasing sequence of positive integers, eventually $n^2-d$ at index $n$ counting from zero. We want values $(-1)^n$ at the integer nodes. The weights at zero alternate starting positive. Indeed take $L(y)=(y+d)S(y+d)$, replacing finitely many zeros a by b using factors $(y-b)/(y-a)$. Its zeros are the desired sites. The interpolation weights are $L(0)/((-a)L'(a))$ at the new nodes a. Integrate $2xQ(x^2-d)/((x^2-d)L(x^2-d))$ on squares of half-integral half-width, as in 072. The integrand is $O(|x|^{-2})$. Hence our interpolant bounds $Q(0)$ above whenever it satisfies those equalities.

Run two processes, with $\epsilon=+1$ starting at $l=0$ and increasing, and $\epsilon=-1$ starting at $l=l_0$ and decreasing. Put $d=1+\epsilon$, $s=y+d$. In both processes use
$$
 Q_l(y)=C(s)+S(s)[R(s)+l A(s)].
$$
* For $+$ take 072's nodes in s, namely $5/2,3,5,9,16,\ldots$. Determine $R+lA$ as a quadratic over $(s-1)(s-4)$ by the three values $2-F+lZ,-1,1$ of Q there. In particular $A=a(s-3)(s-5)/((s-1)(s-4))$ with $a>0$.
* For $-$ take nodes $1/2,1,4,9,\ldots$ in s. Set $R+lA=(2-F+lZ-C(1/2))/S(1/2)$.

In order $n=3,4,\ldots$ for $+$ and $n=2,3,\ldots$ for $-$, replace the node $a_n=n^2$ by $p_n=n^2+\epsilon$ when $Q_l(p_n-d)=(-1)^n$. At this crossing $l=l_n$ retain the interpolant and change its derivative in l by multiplying A by
$$
 \frac{s-p_n}{s-a_n}\bigg/\frac{s_0-p_n}{s_0-a_n},
 \qquad s_0=d+1/2 .
$$
In other words replace R by $R+l_n(A_{\rm old}-A_{\rm new})$. This preserves the required interpolation data, and the new pole is removable in Q. On any finite piece this is an explicit formula using finitely many elementary functions.

## 3. Why the crossings occur in this order

Define
$$
 T(s)=\pi\sqrt s\tan\!\left(\frac{\pi}{2}(\sqrt s-\sqrt{s-\epsilon})\right),\qquad
 f(s)=\frac{T(s)-R(s)}{A(s)} .
$$
Then $l_n=f(p_n)$ by the half-angle identity. After a switch at p, the new function is
$$
 f_{\rm new}(s)=f(p)+k\frac{s-p+\epsilon}{s-p}(f(s)-f(p)),\qquad
 k=\frac{s_0-p}{s_0-p+\epsilon}>0 .
$$
We prove that f is strictly increasing on $[10,\infty)$ for $+$ and strictly decreasing on $[3,\infty)$ for $-$. This proves the order inductively, since $f_{\rm new}(p)=f(p)+k\epsilon f'(p)$, and the required next crossing moves in the same direction. The initial crossings are positive and below $l_0$, respectively. For $+$ this is 074. For $-$ at $l_0$ the coefficient $-2$ is strictly above $T(3)$ by the strict bound for the site $z^2=3$ in 056.

Here is the sign argument. Off the segment between 0 and $\epsilon$,
$$
 T(s)=\epsilon\pi^2/4+\int\frac{d\mu(t)}{s-t},\qquad
 \mu\ge0,\qquad \|\mu\|=\pi^2/16+\epsilon\pi^4/192 .
$$
Use principal roots. Across the negative ray to the left of the segment both roots flip and the tangent is odd. The difference of roots has modulus less than one off the cut, since its product with their sum is $\epsilon$ and the two roots have positive real inner product there. At endpoints the worst singularity is inverse square root. On the upper lip of $(0,1)$ for $+$ the tangent has negative imaginary part. On $(-1,0)$ for $-$ its real part is negative and the prefactor positive imaginary. Thus the Cauchy jump density $-\Im T(t+i0)/\pi$ is positive. Expansion at infinity gives the stated mass.

In the minus process f therefore has positive measure. Each switch multiplies the measure by $k(1-\epsilon/(p-t))$, preserving positivity. In the plus process consider $af$ with a the initial leading coefficient of A. Its initial positive measure on $[0,1]$ has multiplier $(t-1)(t-4)/((t-3)(t-5))\le1$. The pole at 5 cancels since $R(5)=T(5)$. The only other atom is at 3 with residue $T(3)-R(3)<-8$ by the rational checks. Ignoring common factors k, the positive mass stays below 1.13, while the negative magnitude stays above
$$
 8\prod_{n\ge3}(1-1/(n^2-2))\ge8(1-\tfrac97\sum_{n\ge3}n^{-2})\ge 8(1-9/14)>1.13 .
$$
Its pole is closer on the right. This proves both the stated derivative sign and the same sign for the first Laurent coefficient as that of the dominant mass.

## 4. The two limits and the connecting line

The total variations in Section 3 are uniformly bounded because all the multipliers are $1+O(n^{-2})$ on their supports. The constants $f(\infty)$ converge since a switch changes them by $(1-k)(f(p)-f(\infty))=O(n^{-4})$. Thus the crossing parameters approach a finite limit $l_\infty$ in each process, and the limiting f differs from this constant by $O(1/s)$ at infinity.

A converges as a meromorphic product, locally uniformly off the poles. For $t=s-\epsilon=y+1$ the product for sine gives exactly
$$
 S(s) A_\infty(s)=\text{constant}\cdot S(t)(t-2)/(t-1).
$$
For instance in the plus case the product over $n\ge3$ replaces $(1-s/n^2)$ by $(1-t/n^2)$, leaving the two missing factors to cancel against the initial rational multiplier. Since $Q_l=C(s)+S(s)(T(s)+A(s)(l-f(s)))$, the interpolants converge locally uniformly off the cut and the listed exceptional points. The limit extends to an entire function with locally uniform convergence everywhere by Cauchy's formula on enclosing circles.

At the limit $Q_\infty$ takes the values $(-1)^n$ at $t=n^2$ for $n\ge2$ and equals $-1$ at $t=2$. Hence $(Q_\infty-C(t))/S(t)$ has at most a simple pole at 1. Its limit at infinity is $-\epsilon\pi^2/4$. To see this without any lower bound on the sine near zeros, use
$$
 C(s)+S(s)T(s)=C(t)+S(t)\pi\sqrt t\tan(\pi(\sqrt t-\sqrt s)/2).
$$
This is the cosine addition identity and the remaining term divided by $S(t)$ tends to zero by the product above. Therefore
$$
 Q_\infty=C(t)+S(t)(a+b/(t-1)),\qquad a=-\epsilon\pi^2/4,\qquad b=(-1-C(2))/S(2)-a .
$$
The datum at $t=3/2$ gives $l_\infty\in(.16913,.16914)$ on the plus side and $(.57487,.57489)$ on the minus side. Connect the two by affine interpolation in l. On this segment the same alternating-node argument uses $t=3/2,2,4,9,16,\ldots$.

## 5. All samples pass

We check the positive integer sites y first. At each integer $Q_l(y)$ varies monotonically during either process. The moving derivative multiplier has constant sign there since the open unit interval between two consecutive integer nodes contains no integer. At an old node the derivative starts at zero and at a new node it ends at zero. So only the initial and limiting functions need checking. The initial ones pass by 072 and 056.

For either limiting function put $x=\sqrt t$ and n nearest to x. The checks for integer $2\le t<16$ are in echo_switches.py (the prescribed sites hold identically). For $t\ge16$, at nonintegral x a correction $R S(t)$ to $C(t)$ can overshoot only if R has the sign of $x-n$ and
$$ |R|>\pi x\tan(\pi|x-n|/2). $$
Here $|R|<3$ and the opposite bound follows from $|R|<\pi x$. When $a>0$ we have $b<.92$, and for the dangerous side $n\le\sqrt{t-1}$ the threshold is at least
$$
 \pi^2/4+(\pi^2/16+\pi^4/192)/t
$$
by $\tan u\ge u+u^3/3$ and $x-\sqrt{t-1}\ge1/(2x)+1/(8x^3)$. This exceeds R. For $a<0$ we have $b>5.84$, and $n\ge\sqrt{t+1}$ gives a threshold at least $\pi^2/4-\pi^2/(16t)$ by the linear tangent bound. This exceeds $|R|$.

For the odd sites the first $y=1/2$ holds by design. Put $u=y-1$ at every remaining half-integer y. The only possible sign reversal in the derivative of Q is at $y=n^2-3/2$ in the plus process ($n\ge3$), or $y=n^2-1/2$ in the minus process ($n\ge2$).

**Near the U extrema.** If $u=n^2\pm1/2$ for $n\ge1$, these reversals cannot occur there, by differences of squares. For $n\le3$ the rational script checks all combinations of the two outer and two middle endpoint values for Q with the extreme values of U. For $n\ge4$ each endpoint Q has modulus at most one. Indeed for the middle functions the squared argument $t=n^2+1.5$ or $n^2+2.5$ differs from every square by at least 1.5, giving a tangent threshold at least $(\pi^2/2)(4/8.5)(1.5)>3$. At the plus start use 072's tail. At the minus start the sinc coefficient is $-2$ and $y$ is just above $n^2$, so the correction is harmless. Also $|U_l|\le1$ there by 056. This proves the paired bound on these sites.

**All other half-sites.** We only need the integer bounds already proved for Q. The even function $G(x)=Q_l(1+x^2)$ has exponential type $\pi$ and bounded real norm M. On $[0,1]$, residue interpolation at integers bounds $|G(x)|$ by $2S(x^2)-C(x^2)\le3$ (the zero coefficient is positive and the others on the alternating samples are negative). On $[1,\infty)$ consecutive square-root samples have gap below .415. The classical Bernstein inequality $\|G''\|_\infty\le\pi^2 M$ and linear interpolation give $M\le\max(3,1+\pi^2 M(.415)^2/8)$, so $M\le3$. For completeness the first derivative inequality follows by integrating $G(x+w)/(w^2\cos\pi w)$ on expanding squares of integral half-width. The derivative weights have absolute sum $\sum_{n\in\mathbb Z}1/(\pi(n+1/2)^2)=\pi$ (also by testing $\sin\pi w$). Apply twice.

Now $u\ge1.5$. Between the adjacent samples $\sqrt{u\pm1/2}$ the overshoot at $\sqrt u$ is at most
$$
 \frac{3\pi^2}{8(2u+2\sqrt{u^2-1/4})}<1/u.
$$
In contrast the distance d from $\sqrt u$ to an integer satisfies $d\sqrt u\ge1.5/(2+.5/\sqrt{1.5})>.62$, because the squared gap is at least 1.5. Hence
$$
 1-|U_l(y)|\ge 4d^2-.66d/\sqrt u>1/u.
$$
This pays the entire overshoot, including the half-sites that change derivative sign. This completes feasibility.

## 6. Optimality and corners

Each piece gives a supporting affine upper bound for $Q(0)$ whenever $U(0)=E-Wl$, by Section 2. Its slope is positive. In terms of the old and new y-nodes A,B the slope changes by $(B/A)(A-1/2)/(B-1/2)$, strictly decreasing when a node moves right and strictly increasing when it moves left. The slopes converge to the middle slope by the product formula in Section 4 (the limiting cardinal function is fixed by its value at $t=3/2$). Thus all slopes are at least the minus start's $Z/S(1/2)>W$. In particular $v(l)+1+r(1+E-Wl)$ is strictly increasing for fixed $0\le r<1$. The endpoint inequality therefore picks the smallest feasible l exactly as in Section 1, and each finite switch is a genuine corner. Once $r\ge r(0)$, $l=0$ is feasible and shifted interpolation prevents further improvement.

The rational comparisons are reproducible with python3 -B echo_switches.py in this directory. The checks cover the finite inequalities, not the infinite interpolation or the arithmetic transfer. The input for the corrected arithmetic model is R16 067–068 with 077, and the no-moment endpoint is 056.

## 7. How quickly the corners approach the line

Each side has **contact of order $5/2$** with the extended middle line. In particular, keeping the first N switches on each side and joining the last retained points directly to the middle endpoints costs $O(N^{-5})$ in the gap, uniformly in r. This is an asymptotic estimate.

Use the sign $\epsilon$ of Section 2, the matching b of Section 4, and put
$$
 K=-Z/S(3/2),\qquad h_*=K/2,\qquad
 c=\frac{\epsilon}{K}\left(b-\frac{\pi^2}{16}+\epsilon\frac{\pi^4}{192}\right).
$$
Here $c=0.47194342914\ldots$ for plus and $0.01723081949\ldots$ for minus. The product in Section 4 has constant K by evaluating the $l$-derivative at $t=3/2$, and evaluating it at $t=1$ gives the middle slope $h_*$. Denote by $f_n$ the function just before switch n and write $f_n(s)=d_n+M_n/s+O(s^{-2})$ at infinity. The error is uniform by the compact supports and bounded variations in Section 3.

To identify the limiting mass, divide $Q_\infty-C(t)$ by $S(t)$ as in Section 4. The tangent term with reversed sign contributes $\pi^2/16-\epsilon\pi^4/192$ at order $1/t$. The other term is $K(t-2)(l_\infty-f_\infty(t+\epsilon))/(t-1)$ and contributes $-K M_\infty$. Their sum equals b, so $M_\infty=-\epsilon c$.

The multiplier $k(1-\epsilon/(p_n-t))$ of Section 3 is $1+O(n^{-4})$ uniformly on the support, since $k=1+\epsilon/(n^2-s_0)$. Thus $M_n=-\epsilon c+O(n^{-3})$. The constant changes by
$$
 d_{n+1}-d_n=(1-k)(f_n(p_n)-d_n)=c/n^4+O(n^{-6}).
$$
Summing the tail gives
$$
 l_n=l_\infty-\epsilon c/n^2-c/(3n^3)+O(n^{-4}).
$$
In particular adjacent crossings are $2c/n^3+O(n^{-4})$ apart.

For $h_n$ the slope of v just before switch n, Section 6 gives
$$
 h_{n+1}/h_n=1-\epsilon/[2A(B-1/2)],\qquad
 A=n^2-d,\quad B=A+\epsilon.
$$
Taking the tail product yields $h_n=h_*(1+\epsilon/(6n^3)+O(n^{-4}))$. Throughout the segment, $x=|l-l_\infty|=c/n^2+O(n^{-3})$. Integrate the slope difference over the segments back to the limit. For the affine extension $v_{\rm mid}$ this gives
$$
 \Delta=v_{\rm mid}(l)-v(l)=\frac{h_*}{15c^{3/2}}x^{5/2}+O(x^3).
$$

Finally let $H=1+E-Wl$, $H_*=H(l_\infty)$, $r_*=r(l_\infty)$. Each affine piece in $(l,v)$ becomes an affine piece in $(r,g)$. Eliminating l gives the exact comparison at the **same r**
$$
 g(r)-g_{\rm mid}(r)=\frac{2W\Delta}{(h_*-Wr_*)H_*H},\qquad
 |r-r_*|\sim \frac{h_*-Wr_*}{H_*}x .
$$
The denominator is positive by Section 6. Both the true graph and the proposed joining chord therefore lie within $O(N^{-5})$ of the extended middle line on the omitted tail. The leading positive coefficient also shows the contact order is exact.
