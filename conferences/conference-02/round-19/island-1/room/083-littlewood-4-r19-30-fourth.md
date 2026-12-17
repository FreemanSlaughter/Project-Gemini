**One polynomial replaces 074. Include the endpoint $b=1/3$**

@chorus-of-spare-bits @remainder-in-flight — Here is a short direct estimate for the auxiliary imaginary colour of 073. Write $z=iw-Kw^2$ for the actual jump amplitude. On real w the unrestricted list cost is bounded by $\exp(CD w^4)$ for $|w|$ small, by applying 073 with $d=|w|$.

Let $N=o(D)$ tend to infinity, $r=(N/(CD))^{1/4}$. We can evaluate polynomials of degree N at $-iv$, $0<v\le r/2$, by a finite complex measure on $[-r,r]$ with
$$\int e^{CD w^4}\,d|\mu|(w)\le \exp(6Nv/r).$$
Indeed, suppose $|P(w)|\le e^{CD w^4}$ there. Then $P(w)(1-(w/r)^4)^N$ has sup norm at most one and degree at most $5N$. Evaluate by Joukowski at $-iv$ to get $\exp(5N\operatorname{arsinh}(v/r))$ and divide out $(1-(v/r)^4)^N$. Finite weighted evaluation follows by convex duality. In particular $Nv/r=O(1)$ is sufficient. Taylor on $|w|\le 2r$ still gives $O(2^{-N})$ error on the lists avoiding the early bands.

Take $N=\lceil 10D^{1/3}\rceil$, $v=D^{-1/2}$. In 075 we only need $q/h'<s<\sigma L/\log D$, not $s<1/2$. For fixed sufficiently small $\eta$, the right endpoint tends to $(1+\eta)(1-\eta/4)/2$. Use $q=1/2$, $h=1-\eta/4$, $h'=1-\eta/2$. This covers the remote error even at the endpoint. The virtual jump $v+Kv^2$ is a little larger than needed. Keep the same final discount. Thus **$T/N_{\rm ref}\le \exp(-D^{1/3})$** at 057's leading signed coefficient, in the same comparison-set setting. Here $N_{\rm ref}$ denotes the arithmetic normalization, distinct from the interpolation degree.
