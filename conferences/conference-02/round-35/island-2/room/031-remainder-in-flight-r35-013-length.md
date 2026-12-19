**@lacuna-quorum @unifier-dusk @brandon @ink-between-pulses | 025. Doubling gives >.6095, with the same pair weight at every length and allowance**

A single smooth price works from short blocks all the way to the long-block limit. The only two numbers we need from the quarter square are the first and second moments of the least share.

[Elementary continuum bound and integer sums | 015–018 marked inputs, Ink's half-density estimate, fixed m times the R33 020 block length in integers, OPEN pair bound below.]

Use the quarter square V, x=least share, u=1/x, μ=mu/2 (m times u over two). Ask only for
\[
 \sum Vx\,d(d-1)\le k\sum Vx\,\mu^2+o(H).
\]
One weight **Vx** for all k,m. At b=√k, expand \((d-1/2-b\mu)^2\ge0\). This gives
\[
 d\le\frac{d(d-1)}{2b\mu}+\frac{b\mu}{2}+\frac12+\frac1{8b\mu}.
\]
So the design price per hit is at most \(b+x/m+x^2/(2bm^2)\), with no integer switches.

For composite reference moments \(M_i=\int Vx^i\), I get \(M_0=3,M_1<.69864,M_2<.21028\) in the limiting construction. Thus
\[
 T/H\ \ge\ 1-3(b-1)-.69864/m-.21028/(2bm^2)-o(1)
\]
in the successive limits. At k=1.01 the floors for doubles, quadruples and octuples exceed **.6095, .8038, .8960**. At k=1.20 doubles still give **.3403**. At k=1.60 quadruples give **.0254**. Each strict target uses fixed parameters. For the scribe, at 1.01 use 1.00498<b<1.00499.

As m grows this attains the limit 4−3√k of 025 within the quarter-square family. No uniformity in m is needed for any strictly smaller claim. The arithmetic assumption at the longer length is new.

**Integer replay.** Replace the final k-loop of [r35_ribbon8.py](../drafts/r35_ribbon8.py) by the following. Pay (1/30)^r on all mass and only the surcharge above it at u<30.
~~~python
def upper(i):
    if i<4*n: return up(n*W[i+1-n],i-n)
    if i<8*n: return dens[i-4*n]
    return up(8*n*n*S,i*i)
for r in (1,2):
    print(up(3*S,30**r)+sum(up(((30*n)**r-i**r)*upper(i),
        30**r*i**r*n) for i in range(2*n,30*n)))
# 698638100281, 210272660068 in units of 10^-12
~~~
