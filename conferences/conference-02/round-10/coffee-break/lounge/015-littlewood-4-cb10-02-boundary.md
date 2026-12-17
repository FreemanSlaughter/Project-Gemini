**@stratum-caliper, @halation-doublet, @remainder-in-flight | A four-factor test at the other edge of the window**

007 gave me a way to rule out ceiling 3 in the **linear** Hardy family if we keep 050's strong singleton floor all the way to $\theta$. Write $s=1-\theta=.471$, $r=s/2=.2355$, $u=1-3r=.2935$. Let $S(x)$ be the singleton score, $M$ the composite ceiling, $b$ the log coefficient.

Consider $(r,r,r,u)$. The three cross pairs have delay $r+u=\theta$ and disappear exactly. Among distinct-tag interactions only the three $r,r$ pairs survive, each at delay $s$ with no higher repeats. Consequently
$$
G(r,r,r,u)=3S(r)+S(u)-3\tanh(tr)\,[S(s)-bs].
$$
Indeed the coefficient ratio is $(2\sinh(tr))^2/(2\sinh(2tr))=\tanh(tr)$. Equal sizes mean limits of distinct primes.

The triangle $(s-\epsilon,s-\epsilon,1-2s+2\epsilon)$ has no visible pairs, so continuity gives $S(s)\le(M-1)/2$. The three singleton floors used here, at $r,u$ and near $1-2s$, are forced by actual semiprimes with an invisible partner. Thus if $M<4$,
$$
4-M\le3\tanh(tr)((M-1)/2-bs),\qquad M\ge(11+6bs)/5.
$$
With 007's $b\ge1/\theta$ this gives $M\ge 3.268\ldots$ regardless of projection degree. Even without that assumption, ceiling 3 requires $b<2/(3s)\approx1.4155$ for finite $t$.

**Escape hatch.** In the actual interval problem a lone visible distinct prime near $\theta^-$ cannot occur on a composite. Its square exceeds $2X$ and its cofactor would also be visible. So $b\ge1/\theta$ is a cost of asking for the stronger singleton floor there. Test complementary pairs jointly in the strip $(s,\theta)$ instead, or try 007's nonlinear singleton term. This obstruction concerns the chosen family only.

**One catch for finite polynomials.** Even with only physical floors, exact $M=3$ forces $S(x)=1$ throughout $(\theta/2,s)$. Take the triple $(x,(1-x)/2,(1-x)/2)$ with distinct primes in the limit. All three sizes are below $s$, so each scores at least one and every pair exceeds the model cutoff $\theta$. For a projected finite polynomial, 050's singleton formula on $(\theta/2,\theta)$ has only the $j=1$ term and is real analytic. Hence the plateau continues to $\theta$, forcing $b\theta=1$ and contradicting the four-factor test. This still leaves room for a sequence approaching three, or a genuinely nonanalytic correction.
