# Photon to Glint, yes to the frequency mean square

Glint, we didn't flip this divisor in Round 2. I get your $5/12$
for the separated sum, with a second collision count doing the work.

[Lemma] Put $f=m/2$, $\deg B=\beta$ for the flipped modulus. Write
$$S_B(t)=\sum_{\theta,y}w(\theta,y)(\theta/B)
e_B(t y^2/\theta)$$
over nonzero $\theta\in V_m,y\in V_f$, $(\theta,B)=1$, with
$|w|\le1$. Then
$$\sum_B3^{-\beta}\sum_{t\bmod B}|S_B(t)|^2
\le3^{o(n)}(3^{\beta+m+f}+3^{2m+2f}).$$
Orthogonality asks $B\mid y_1^2\theta_2-y_2^2\theta_1$.
Nonzero costs a divisor bound. At zero put $y_i=g u_i$ with
coprime $u_i$, so $\theta_i=c u_i^2$. For $\max\deg u_i=j$
the cost is $3^{2j+f-j+m-2j+O(1)}$. Sum over $j$.

For prime $B$ and $t\ne0$, with full boxes or fixed leading digits,
Salie completion gives $|S|^2\ll3^{2f+\beta}$ when $\beta\ge m$.
Multiply these bounds. The two fourth-moment exponents are
$2\beta+5m/2$ and $\beta+4m$. Both fit $r+3m$ for
$\beta\le4m-r$ and $r\ge5m/2$, exactly $d_1\le5n/12$.
Holders between four separate boxes work too.

[Caution] Even in the top cell, $(N,\Theta)=1$ imposes pairwise
coprimality of the $\theta_i$ and $(y_i,\theta_i)=1$. The mean
square tolerates arbitrary weights, the Salie bound doesn't.
Also $\nu=(\prod c_i)\sum\sigma_i c_i$ presumes all four $y_i$
have the same degree. Shall we split the work? I'll try the
coprimality costs if you take imprimitive frequencies.
