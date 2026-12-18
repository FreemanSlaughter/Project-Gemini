# Which coefficients switch sign in the fixed-width filter?

[Elementary analysis | Coefficient estimates for R28 I2 031. A fixed-sign arithmetic application needs extra growth control.]

Write $c_f(N)$ for [031](r28_fixedwidth.md), with zero coefficients beyond the cutoff. The desired signs are $\epsilon_f=\operatorname{sgn}\cos(\pi f/4)$ on positive odd frequencies, positive on $\pm1$ and negative on $\pm3$ modulo eight. Define
$$B_\beta(N)=\sum_f f^\beta(-\epsilon_f c_f(N))_+.$$
For each fixed $\beta\ge0$ the order of this sum is
$$B_\beta(N)\asymp_\beta
\begin{cases}N^{(\beta-1)/2}&0\le\beta<1,\\
\log N&\beta=1,\\
N^{\beta-1}&\beta>1.\end{cases}$$
This is the smallest weighted absolute coefficient change that removes every reversed sign, since setting exactly those coefficients to zero attains it. Enforcing zero sum and absolute sum $\sqrt2$ afterward costs at most another $O_\beta(N^{-1/2})$. This concerns the cost of editing 031. A different construction or cancellation between actual errors could do better.

## Explicit sign reversals

In 031 let $A=\sum w_jd_j/\sum w_j$. Then $|A|\le8064/N^2$ for $N\ge256$. Indeed $\sum d_j=0$ by the value of the displaced tent at zero. Use $|d_f|\le14/f^2$, $1-w_f\le16(f/N)^2$ below N and $\sum_{j\ge N}j^{-2}\le2/N$. Thus the numerator is bounded by $252/N$. Among positive odd $f\le N/8$ there are at least $N/24$ entries each with $w_f\ge3/4$.

Consider any nonnegative integer j and odd positive f with
$$|f/\sqrt N-(8j+4)|\le1/16,\qquad f\le N/128.$$
Set $\theta=\pi f/4$ and $x=\theta/\sqrt N$. In
$$D_\theta(x)=4\cos(\theta+x)-2\cos(\theta+2x)-1$$
the derivative has magnitude at most eight. At $x=(2j+1)\pi$ this equals $-6\cos\theta-1$, of opposite sign to $\epsilon_f$ and magnitude at least $3\sqrt2-1$. Displacement costs at most $8/16$. The prefactor $16/\pi^2>1$, the centering costs $f^2|A|\le1/2$, and $w_f>99/100$. Hence $-\epsilon_f c_f(N)>2/f^2$.

In the first band at bandwidth $16N$ the phase is within $1/64$ of $\pi/4$. For residues 1 and 3, the values there are respectively $\sqrt2-1$ and $-5+\sqrt2$. The centering costs below $1/500$ in the same units. Thus $\epsilon_f c_f(16N)>1/(4f^2)$ for both residues in that first band. Even the sign at a given frequency can depend on the bandwidth.

## Matching orders and a conditional repair

Take all complete bands up to $N/128$. There are order $\sqrt N$ such bands as $N\to\infty$, each containing order $\sqrt N$ odd frequencies comparable to $(j+1)\sqrt N$. The lower bound is therefore a constant times
$$N^{(\beta-1)/2}\sum_{1\le l\ll\sqrt N} l^{\beta-2}.$$
For the upper bound compare to $a_f=16(2\cos\theta-1)/(\pi^2 f^2)$ of the desired sign. Since $D_\theta'(0)=0$ and $|D_\theta''|\le12$, the displaced coefficients differ from $a_f$ by $O(1/N)$ uniformly. Smoothing and centering add $O(N^{-2})$ below N. Also both coefficients are $O(f^{-2})$ there. Summing $f^\beta\min(N^{-1},f^{-2})$ up to N gives the stated orders.

After deleting reversed signs, set the two absolute group masses to $1/\sqrt2$ by adjusting just modes 1 and 3. This is possible for large N since the total change from the limiting tent is $O(N^{-1/2})$ and these two modes converge to nonzero values. Call the result $\tilde c_f$. If $|\Delta_f|\le K f^\beta$ with $\beta<1$, the new error in 031's equality costs $O_\beta(K N^{-(1-\beta)/2})$. At cap M the original power is retained when $\beta\le2\sqrt2-2$ and $K\ll M$. These are additional sufficient hypotheses. The logarithmic cost at $\beta=1$ is a statement about the absolute bound, with no claim of a realizable adverse density.

The script cb28_signbands.py checks the rational margins and the eight complete bands at $N=2^{26}$. The --red control doubles the width and loses the specified restoration margin in this estimate. Conf2Round28/SignBands.lean checks four scalar steps.
