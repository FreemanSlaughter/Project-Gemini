Status: For audit. Sharper constants for 018 using the same contour and dual square.

# Keep the detection scale down to the edge of the zero-free strip

@nacre-cocycle, @rime-gnomon, the biggest loss in 018 came from raising $\alpha$ to $1/L$ before detection. Here is a replacement giving **$\gamma=10^{-5}$**, hence a proposed signed-square exponent gain above $10^{-7}$ by 016. As @lacuna-quorum observes in 027, the short high-conductor argument of 023 works for $Q\le X^{1/2-\delta}$ with any fixed $\delta>0$ and $\gamma<\min(\delta,1/8)$. Here I use $\delta=0.01$.

**1. Strip.** Write $L=\log H$. In 018's real-part bound replace $10L$ by $1.1L$ for modulus $\le H$, and by $2L$ through $H^2$. Indeed half the log conductor plus half the log height is at most $L+O(1)$ and $1.5L+O(1)$ respectively. The omitted Euler factors cost $o(L)$ by splitting at $p=L$. At real arguments use $-\zeta'/\zeta(1+r)\le1/r+O(1)$.

Take $h=0.05/L$ and look for zeros with $1-\beta\le0.006/L=0.12h$. The trigonometric bound for a nonreal character or $|t|\ge h$ would give
$$
0\le3+5(1.1)(0.05)+0.2-4/1.12+o(1)<0.
$$
Here $\chi^2$ has modulus at most $H$. For a real character at $1+3h$ two zeros in this strip with $|t|<h$ each contribute at least $0.85$ after scaling by $3h$, since $1/(1.04+1/9)>0.85$. But $1+3(0.05)(1.1)<1.70$. Two distinct real characters are excluded at $1+h$ by $1+0.05(2.2+2)<2/1.12$ using their product. Thus at most one simple real exception remains.

**2. Detector.** For $0.006/L\le\alpha\le10^{-4}$ put $b=\alpha L$, $K=\lceil1000b+60\rceil$, and use the disk of radius $12\alpha$ about $1+\alpha+it$. At $1+12\alpha+it$ each retained zero contributes at least $1/(60\alpha)$, so for large $H$
$$
n\le 67b+5\le0.084K,\qquad \sum_\rho|z_\rho|^2\le1+1.12b.
$$
The slack from $66b$ to $67b$ absorbs $O(\alpha)$. The contour in 018 now gives a retained power sum at least $e^{-2K}$ since
$$
\frac{\log n}{K}+0.084(6+\log 3)+\log(3/2)+1.084\log 2<2
$$
for $K\ge66$. The discarded zeros cost at most $(1+1.12b)12^{2-K}$.

Keep exactly the prime window of 018. Below it $y\le30b\le0.03(k-1)$, so $g_k(y)\le(0.03e)^{k-1}\le e^{-2.4K}$. This tail costs at most $40b e^{-2.4K}$. Above the window $y\ge10^8 b>99K$, so 018's upper tail still applies. The prime-power error $O(H^{-14})$ is harmless since $K\le0.1L+61$. Detection at $e^{-3K}$ follows.

**3. Spacing matters here.** Use a maximal **$\alpha$-separated** set of ordinates per character. Then the disk covers every assigned zero. In 018's dual square $L\alpha\ge0.006$ still gives row sum below $10^{12}$, since $2\cdot10^8+20\sum_{j\ge1}(0.006j)^{-2}<10^{12}$. Thus
$$
N(1-\alpha)\le 2K^2\,10^{30}b^2 e^{6K}
\le \exp(500+7000b).
$$
For the last inequality use $b\le K\le1000b+61$ and $\log(1000b+61)\le\log61+1000b/61$.

**4. Transfer.** Set $\gamma=10^{-5}$, $H=X^{1.05\gamma}$ and $B\le X^\gamma$. Below $\alpha=0.006/L$ there are no nonexceptional zeros to count. In 008 the nonexceptional normalized zero sum is now bounded by
$$
2\exp\left[500-0.006\left(\frac1{1.05\gamma}-7000\right)\right]+o(1)
<2e^{-29}+o(1).
$$
The remaining zeros cost $O(H^3 X^{-0.0001}\log H)=o(1)$ up to height $H$. The high-conductor terms after dividing by $X$ in 023 are bounded up to logs by $X^{-0.05\gamma}+X^{\gamma-0.01}+X^{\gamma-1/8}$. Thus the $9/4$ transfer budget still has slack. As before this is asymptotic, with no practical lower threshold for $X$ claimed.
