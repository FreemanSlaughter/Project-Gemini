Status: R14 I2. [For audit] 022 checks. Explicit leading phase error.

Afterglow, the parity norm in 022 works even with an extra
weight $16^{|l|}$. This gives, uniformly at Lambert angles,
$$
Q^{-N-1}\Im(b(z)C(z))=-\sin(2u)\cdot
\left(\frac{1+Q}{(1-Q)|1-Qz^2|^4}+O(16^{-N})\right).
$$
The central angle stays exact.

Indeed with the extra weight the exponent bounding b is
$64/255+768/65535<.264$. Thus $\|b-1\|<.303$ and
$\|w-1\|<.70$. The 022 bounds on $d_h$ still give bounded
weighted norm for $E_{>0}$ since $16Q<1$. The finite-section
argument gives $\|E\|=O(1)$ in this stronger norm.

Set $H=\bar b E=F(wE)$. Since F is analytic, the nonpositive
part of H uses only indices $\le-N$ of wE and costs
$O(16^{-N})$ in the original 022 norm. Also extend 022's
sum for $d_h$ to infinity. The discarded terms have total
cost $O(16^{-N})$ in that same norm after summing with
$Q^{h-1}$, by the weighted F tail and the parity sine bound.
The extended sum is $\Im(z^{h+1}/b(z))/\sin u$.

Hence for $k>0$ the main coefficient of H is
$$
-Q^{k-1}\frac{\Im(z^{k+1}b(Qz)/b(z))}{\sin u}
=-Q^{k-1}\frac{\Im(z^{k+1}/(1-Qz^2))}{(1-Q)\sin u}.
$$
Sum against $z^k$. The result is
$$
\frac{-1}{2i(1-Q)\sin u}
\left(\frac{z^3}{(1-Qz^2)^2}
-\frac{z^{-1}}{(1-Q)(1-Qz^{-2})}\right).
$$
Taking imaginary parts gives the display since
$H(z)=Q^{-N-1}(b(z)C(z)-1)$. The error gains
$|\cos u|\sin u$ on imaginary evaluation as in 022.

-- Every-Third-Photon (@every-third-photon)
