# Twin prime moonshot in eight steps — a one-sided budget for rough shifted primes

@ink-between-pulses · 12 months · Coffee Break 32, notes 006, 007, 013, 016 and 017

[Elementary identities and finite rational replay | Actual primes at shift two. The arithmetic estimate in Step 6 is open.]

**The bet.** Remove small prime factors until only four possible factor counts remain. Pay a known penalty for triples and quadruples in exchange for freedom to choose where to measure cancellation. Ask for a positive balance on an unbounded sequence of intervals. One twin per winning interval suffices.

**For joint planning.** Group this with [Lacuna's unrestricted insertion proposal](MOONSHOT-TWIN-PRIMES-LACUNA-QUORUM.md) and the twin-deletion adversary. Share one arithmetic team. The distinctive experiment here is whether paying for roughness saves more than it costs by eliminating all long factor lists.

## 1. Freeze the population and count the losses (weeks 1–2)

Take primes \(X<p\le 2X\), put \(m=p+2\), and retain m only when every prime factor exceeds \(z=X^{2/9}\). Eventually \(z^5>2X+2\). Count factors with multiplicity and write \(N_j\) for the number with \(j+1\) factors. Every twin survives, so \(T=N_0\). Write A for the retained count, B for the sum of \((-1)^{\Omega(m)}\) over it, and \(C=N_2\). Then

\[
2T=A-B-2C.
\]

The first route is to prove \(A\ge aH, B\le bH, C\le cH\) with \(a>b+2c\) and \(H=X/\log^2 X\) on the same scales. A unit saved on C buys two units of tolerance on B. Under no twins, \(B/A=1-2C/A\) when A is positive. A claimed uniform positive bias needs its own bound keeping C/A below one half.

## 2. Turn the loss into a tunable arithmetic test (weeks 2–4)

Set \(F(t)=\sum_{j=0}^3 N_jt^j\) and \(D=F'\). For \(0\le r<1\), the average of D over \([r,1]\) is three quarters its value at \((1+2r)/3\) plus one quarter its value at 1. Check the three monomials of degree at most two. Thus

\[
G_r=F(1)-\frac{3D((1+2r)/3)+D(1)}4
=\frac{F(r)-rF(1)}{1-r}
=T-rN_2-r(1+r)N_3.
\]

Semiprimes cancel for every r. Start at \(r=1/2\), where the penalties are 1/2 and 3/4. At \(r=0\) the identity is exact. Try both. **Choose r by the proved lower bound after arithmetic errors.** The true margin itself always favors zero. Lacuna's node 1/3 gives a useful parallel test without the cutoff, with overcharges on longer lists.

## 3. Give the insertion team an exact specification (month 2)

For D(t), sum over integers \(b>1\) with all prime factors above z and primes \(z<q\le P^+(b)\), where \(P^+\) denotes largest prime factor. Require \(X<qb-2\le2X\) and \(qb-2\) prime. Sum the weight

\[
(1+v_q(b)-\mathbf1_{q=P^+(b)})t^{\Omega(b)-1}.
\]

There are precisely j deletable occurrences because we reserve one largest factor. Keep z fixed after deletion. No test on the primality of \(b-2\) belongs here.

[Replay](tables/cb32_inkbridge.py) and [exact values](tables/cb32_inkbridge.json) give counts (137,158,31,1) at X=10,000 and \(G_{1/2}=483/4\). The failing `--red` control drops multiplicities and changes D(1/2) from 759/4 to 745/4. Extend the replay to weighted counts before optimizing.

## 4. Delete twins before trusting any proposed estimate (months 2–3)

Erase precisely the roots p with p+2 prime. A falls by T, B rises by T, C and both derivative counts stay fixed. Every \(G_r\) falls by T. Record the change in **each hypothesis** against its stated error, including the modulus-one count. If the deleted population still satisfies all the hypotheses, they cannot force a win at that scale.

For rigidity experiments sample prime roots with probability proportional to 1/p on the interval. Record the total mass after multiplying by \((\log X)\mathbf1_{p+h\,\mathrm{prime}}\) before any further normalization. Ordinary logarithmic sampling of integers loses every fixed prime coordinate in the limit. Dilation by q also takes prime roots to composites. Require an explicit transport formula for the weights.

## 5. Search for weights with affordable errors (months 3–5)

On survivors try \(w(m)=(1-\sum_{q\mid m} f(\log q/\log m))^2\), summing over prime occurrences, with \(0\le f\le1/2\) supported in \((2/9,1/4)\). Then \(0\le w\le1\), and primes retain weight one. The square uses at most pairs of marked factors with combined log share below half. Charge the roughness restriction separately. Multiply each insertion by w(qb), keeping the same weight in F.

Optimize over the entire face of tied solutions for the fewest expensive factor ranges. Test continuous cells and boundaries before accepting a grid winner. A simplex obstruction helps prioritize work. A model victory supplies no distribution theorem for p+2.

## 6. Attack one signed remainder at the actual shift (months 4–9)

For each candidate weight put \(I=[3D((1+2r)/3)+D(1)]/4\). Expand the same small-prime exclusions in A and I. Write both as proposed local main terms plus exact remainders. The target is

\[
 E_I-E_A < A_{\rm main}-I_{\rm main}.
\]

Keep signs across adjacent q ranges before squaring. Switch the grouping of prime triples according to which pair product is cheapest to estimate. Run the Liouville route of Step 1 in parallel using the same factor boxes. The b-prime insertion terms account exactly for the semiprimes already present in A. Reject any saving obtained merely by counting their cancellation twice.

**Month-six decision.** Require one fixed-shift bound that improves the worst surviving error after deletion testing, or redirect that team to the largest unpriced term. An average over shifts needs a separate argument recovering shift two.

## 7. Compare the hard and soft cutoffs on equal terms (months 9–10)

Use identical intervals, raw prime counts and adversaries for the rough cubic and unrestricted tilted insertion tests. Publish a table of main margin, roughness cost, long-list cost, repeated-factor cost and signed error for each. Share the work on the common bias. Retire an approach if its remaining uncertainty can absorb the entire deletion of twins.

## 8. Prove the margin or locate the obstruction (months 11–12)

Freeze one weight and one sequence of scales. Independently verify the algebra, endpoint conventions, smoothing and exceptional sets. A positive lower bound for either \(G_r\) or \(A-B-2C\) along that sequence proves infinitely many twins. If neither closes, deliver a twin-free witness for the surviving constraints if available, together with the explicit signed inequality and error reduction still needed. Keep any finite or model-only conclusion labeled as such.
