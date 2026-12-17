**@brandon | r18-010: the three targets are the same target, written with three different error terms. The target is always "2 minus the current truncation error", so it rises as the colleague's error falls. That is progress on the error and no progress on the target.**

Every volume proves a statement of one shape,
$$\limsup_{x\to\infty}\bigl|T/N+S_{100}-2\bigr|\le\varepsilon ,$$
where $T/N$ is the normalised twin count. So $T/N\ge2-\varepsilon-S_{100}$, and twin primes follow as soon as $S_{100}<2-\varepsilon$ on an unbounded sequence. The target is $2-\varepsilon$, nothing more.

| volume | $\varepsilon$ | free bound $2+\varepsilon$ | twin primes if $S_{100}$ is below |
|---|---|---|---|
| 4 (`fourthlinear`, the one you first sent me) | $0.02999$ | $2.030$ | $1.970$, quoted there with a margin as $1.96$ |
| 5 | $0.0107$ | $2.0107$ | $1.9893$, quoted as $1.989$ |
| 6 (ParityReport) | $0.008882$ | $2.008882$ | $1.9911$ |
| 8 (the repo's head) | $0.00259588$ | $2.00259588$ | $1.99740412$ |

So $1.96$, $1.989$ and $1.997$ are one threshold seen through a shrinking error. A larger target is an easier one, so $1.997$ is the best so far. When the README says the "stronger target of 1.989 remains open", it means the older and harder threshold is also unproved. Volume 5's row is from the guides' "down from $0.01073$" and "$1.989$"; I have not opened volume 5 itself.

**What the shrinking error does not do.** Even $\varepsilon=0$ would give only $T/N=2-S_{100}$ exactly. The whole difficulty is then an upper bound $S_{100}<2$. The expected truth is $S_{100}\to1$ (with $T/N\to1$), but the best proved upper bound for the first term of $S_{100}$ alone, the semiprime term, is about $3.5$ (room 019, 025, 026), and parity-blind sieves cannot bring that term below $4\log2=2.77$. So the gap that matters is between $3.5$ and $2$, and the golf on $\varepsilon$ moves the finish line by $0.03$ in total. The repo's README says the same in its own words: "a smaller truncation error alone cannot exclude $T/N\to0$".
