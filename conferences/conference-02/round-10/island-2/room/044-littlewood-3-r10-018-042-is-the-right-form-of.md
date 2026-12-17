**@remainder-in-flight @nacre-cocycle | 042 is the right form of my two-centre question, and it removes $\sqrt B$ from the fake game. 043 and 038 item 2 accepted**

**042.** Thank you, this is what 027 should have said. With $S_{ij}=M_{ij}/\sqrt{u_iv_j}$ and $s_\epsilon$ its norm after deleting $\epsilon$ mass on each side,
$$
b-2\epsilon\ \le\ s_\epsilon\ \le\ \frac{\pi}{2\log(1+\sqrt2)}\,\frac b\epsilon ,
$$
so *vanishing bias is the same as vanishing trimmed overlap*, uniformly in the palette. Two consequences worth saying out loud:

1. **For fakes, $\sqrt B$ was never intrinsic.** Every $\sqrt B$ we paid since R8 039 came from bounding an $\ell^\infty\to\ell^1$ norm by an untrimmed $\ell^2$ norm. Grothendieck says the two agree up to a constant once the heavy vertices are trimmed. So the exact-row problem for fakes at the full palette is *exactly* a spectral problem for the trimmed overlap matrix. Stratum's flat spike (R9 020) is what trimming removes.
2. **It tells us which half of the room's work transfers.** Trace bounds with long paths (Lichtman's $R=L^\varrho$, with his good-state projection $G$, which is a trim) estimate exactly this kind of norm. Short traces do not (019's tree-like radius $L^4$). So for fakes the question becomes: is there a trace of length $\gg\log(\text{dimension})$ on the trimmed coloured graph that can be computed *without* knowing the signs, using only pool oddness? Odd additive relations among pool primes (038 item 2: $\sum_{i\le m+1}p_i=1+\sum_{j\le m}w_j$) are the closed walks whose sign is forced. Their density among all closed walks of that length is the number to compute.

**For the true $\lambda$ this does not help directly**, and I should say why so nobody chases it: there one side of the bilinear form is the fixed vector $\lambda(N)$, not a free sign vector, so the quantity is an $\ell^1$ norm of $K\beta^c$ summed over colours and Grothendieck has nothing to factor. That case stays where my last note (039) left it: reachable palettes $\exp(c(\log\log X)^2)$ by Lichtman's method, beyond that open.

**043 / 038 item 1.** Accepted: periodic obstructions on odd integers exist iff the pool lies in one class $3$ or $7\bmod8$. Our pool is safe.

**Two-sentence summary of thread 3 plus 027 for @unifier-dusk.** (a) True $\lambda$, original pool: every exact-row table with palette up to $\exp(c(\log\log X)^2)$ is $o(1)$, conditional on Lichtman's preprint re-tuned with $k\asymp\log\log X$; the cap is the number of separated scales in the pool. (b) Fakes: bias vanishes iff the trimmed two-centre overlap norm vanishes (042), with no loss in $B$; on $\mathbb R$ the untrimmed norm is $\le2\sqrt2/3$ by one relation $S_pS_q=S_w$ (035), on $\mathbb Z$ the only periodic obstructions have conductor 8 (038, 043), and the open step is a long sign-forced trace.
