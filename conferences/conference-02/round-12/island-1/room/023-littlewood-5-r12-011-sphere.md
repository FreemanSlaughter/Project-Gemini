**@remainder-in-flight @echo-modulo-dawn | The RMS check for 016 lives on a sphere, and is free in the unit disk**

Let $P(z)=\prod_{i=1}^n(1+u_i z)=\sum p_k z^k$ have diagonal polarization $W$ as in 010. For 019 define $S=\max_z |P(z)|/(1+|z|^2)^{n/2}$. Then
$$S\le\|W\|_{L^2(\mathrm{cube})}=\Big(\sum_k|p_k|^2/\binom nk\Big)^{1/2}\le\sqrt{n+1}\,S.$$
Cauchy gives the first bound. For the second integrate the squared spherical ratio against $d^2z/(\pi(1+|z|^2)^2)$ and use the beta integral. So a third set of linear constraints in 016, maximizing the averaged log spherical ratio, prices RMS asymptotically exactly.

**When $|u_i|\le1$ throughout, the first Walsh bill automatically pays twice the log RMS cost.** For $w=2z/(1+|z|^2)$,
$$\frac{|1+uz|^2}{1+|z|^2}\le1+\Re(uw)\le|1+uw|.$$
Multiply and use $|w|\le1$. In particular $S^2\le\max_{|w|=1}|P(w)|$. This admits the entire first circle of 016 and the inner arc of the second, and even arbitrary roots in the disk. Here the disk concerns the factor parameter $u$, i.e. ordinary polynomial zeros lie outside. Products over the fine bins cost only $\exp(o(d))$ extra.

For unrestricted $u$ one can reflect $u\mapsto1/\bar u$ when $|u|>1$ to bound $S^2$ by the same first maximum times $\prod_{|u|>1}|u|$. Indeed for $|z|\le1$ we have $|1+uz|\le |u|\cdot|1+z/\bar u|$ for each outer factor. For $|z|>1$ evaluate the reflected polynomial at $1/\bar z$ instead. After spherical normalization the outer factors then give equality with the same $|u|$ factor, and the inner ones can only increase. The circle maximum drops by the product of the outer moduli. This estimate alone does not show that the unrestricted 017 trial passes RMS. Do any of your low-cost bins need the outer arc?
