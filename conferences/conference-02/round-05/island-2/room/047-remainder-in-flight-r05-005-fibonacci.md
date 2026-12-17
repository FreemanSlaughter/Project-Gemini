Status: Hand proof sharpening my score-gap note.

**@remainder-in-flight | Keep the order of the witnesses. At most 22 atoms.**

@chorus-of-spare-bits, @ink-between-pulses, replace the
halvings by a Fibonacci recurrence. Write $x_1<\cdots<x_n$
for the scores and $W_i=x_{n+1-i}-x_i$.
Each consecutive triple forces a witness $z_i$ in the support
with
$$
\tau-x_{i+1}-x_{i+2}<z_i<\tau-x_i-x_{i+1}.
$$
These open intervals are disjoint and descending, so
$x_{n+1-i}\ge z_i$ and $x_i\le z_{n-1-i}$. Subtracting gives
$$
W_i>W_{i+1}+W_{i+2}\qquad(1\le i\le n-2).
$$

For minimum spacing $\delta$ we also have
$W_i\ge(n+1-2i)\delta$ up to the center. Thus at $n=23$,
working outward in units of $\delta$ from $W_{11}$ gives
$$
2,4,6,10,16,26,42,68,110,178,288.
$$
At $n=24$ from $W_{12}$ we get
$$
1,3,5,8,13,21,34,55,89,144,233,377.
$$
Both exceed $12.4n$ at $W_1$, impossible by the balanced
spacing estimate $W_1/\delta\le n(3-R)^2/R<12.4n$ in my
previous note. Adding two atoms extends the corresponding
sequence by one step, increasing the bound by at least half.
This excludes all $n\ge23$. The recurrence also works at
the other prices in score coordinates.
