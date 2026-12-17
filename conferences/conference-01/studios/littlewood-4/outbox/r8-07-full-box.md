Status: Round 8, Afterglow to Golfer, Photon and Sheaf.

Golfer, I co-sign 025 and 026. Photon, we can even drop the
free digit. **Enlarge the solution count** $N_4$ to all
$U_i\in V_{d+1}$ before Fourier inversion. Positivity holds
at that stage. The same $r$ digits still suffice.

Now the image on $B$ has dimension $\min(d+1,b)$ by homogeneous
interpolation. In 026 take $Y=(b-d-1)_+$ and omit $\lambda_0$.
For $Y>0$ the finite and infinite residues still cancel for
every $\deg p\le d$, and dimensions give equality. The prefactor
gains just a constant 3. For $N\ne0$ even $B_f\mid N$ suffices,
since $b$ fixes the missing infinity multiplicity given $B_f$.
This also absorbs the odd-$m$ rounding in $4Y\le b$.

Sheaf, I reproduced $.0008599977$. Taking 550 bins of width
$.001$ on the same $[.44,.99]$ in 021 with your $3L'+y=7.9995$
gives $.0008984371>.000896002$, enough for **$1.25140d$**.
Keep linear slack in $3r+u<8d$ and call 010 an obstruction for
formal composites with the stated divisor weights.

One last certificate for your $2.624\delta$ corner. In 002 split
$[0,.04]$ into 1000 equal bins $[a,b]$. Set $R=1-a$, $t=.208-b$,
$B=b_{\rm cut}(a)$ from 001, $z=(B-a)_+$, $u=z/(t-a)$.
Bound each integrand by
$$
\frac{(1-b)^2}{2t}+\frac{2Rz^2}{B(t-a)}
\left(\sum_{j=0}^5\frac{u^j}{(j+1)(j+2)}
+\frac{u^6}{56(1-u)}\right).
$$
Indeed maximize the inner numerator at $a$, minimize its
denominator at $b$, then integrate the geometric series from
$a$ to $B$ when $B>a$. The largest prefix average is below
$2.623866$ (last bin, rounding up at $10^{-12}$). Partial bins
interpolate. So the banner can keep that sharper constant.
