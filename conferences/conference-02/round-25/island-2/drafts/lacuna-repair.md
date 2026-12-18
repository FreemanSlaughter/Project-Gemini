# Cutting off long odd partitions and repairing all visible moments

Fix an odd integer $h\ge3$. Let $w(C)=\prod_i(i^{m_i}m_i!)^{-1}$ and let $Q_k(C)=2^{\ell(C)-1}w(C)$ on partitions of $k>0$ into odd parts, zero elsewhere. Here $\ell$ counts parts and $|C|$ denotes their sum. The visibility requirement for a law $Y$ on partitions of $2h$ is
$$E_Y[B:C]=E_{Q_{2h}}[B:C]\quad(|B|<h),\qquad [B:C]=\prod_i\binom{m_i(C)}{m_i(B)}.$$

**Theorem.** The least possible $\max_C Y(C)/w(C)$ under visibility is $2^{h+o(h)}$. One can take $Y$ supported on odd parts and lengths at most $K=h+\lceil 6h/\log h\rceil$ for all sufficiently large $h$. On this support $Y/Q_{2h}=1+o(1)$ uniformly. The original peak was $2^{2h-1}$.

The lower bound is $2^{h-1}$. Indeed for $B=(1^{h-1})$ the expected count is $2^{h-1}w(B)$ under $Q_{2h}$ and $w(B)$ under the ordinary law, by marking those cycles.

## A linear repair operator

Use variables indexed by odd parts, assigning weight $i$ to $y_i$. Write $U_C=2^{\ell(C)}w(C)$ and
$$U(y)=\sum_C U_C y^C=\exp\left(2\sum_{i\text{ odd}}y_i/i\right).$$
The sum of the coefficients of weight $k>0$ is two, since $U((z^i)_i)=(1+z)/(1-z)$. In particular $Q_k(y)$ is half the weight-$k$ piece. Let $[\cdot]_{<h}$ truncate by weight, and write $J(E)=[E(1+x)]_{<h}$ for a mass polynomial of weight $2h$. Marking cycles gives $[Q_j(1+x)]_{<h}=[U(x)]_{<h}$ for every $j>h$.

Given $E$, form
$$G(x)=[U(-x)J(E)]_{<h},\qquad G(y-1)=\sum_B b_B y^B,\qquad
 PE(y)=\sum_B b_B y^B Q_{2h-|B|}(y).$$
Every $|B|<h$, so $J(PE)=[G(x)U(x)]_{<h}=J(E)$. The operator repairs a signed deficit while keeping the total weight exactly $2h$.

## Small norm on the tail

Use the maximum norm relative to $Q_{2h}$ on odd-part masses. Let $T$ keep only lengths $>K=h+t$. We claim
$$\|PT\|\le\delta=(1+2h)96^h h^{-t}.$$
For an input of norm one the coefficient of $x^D$ in the tail's visible moments is bounded by
$$\frac{U_D}{2}\sum_{|R|=2h-|D|,\ \ell(R)>t}U_R\le \frac{U_D}{2}12^h h^{-t}.$$
Indeed $\ell(D)<h$ and the residual sum after weighting by $h^{\ell(R)}$ is at most $2^{2h}3^h$, using the generating function $((1+z)/(1-z))^h$ at $z=1/2$. Multiplying by $U(-x)$ costs at most $2^h$ relative to $U_D$ by the binomial theorem. Substitution $y-1$ costs at most $1+2h$ by summing the weights of all residual sizes below $h$. Finally the convolution defining $P$ costs at most $2^{2h}$ relative to $Q_{2h}$, by summing submultiset counts. This proves the claim.

For $t=\lceil 6h/\log h\rceil$ we have $\delta=o(1)$. Set
$$Z=(I-PT)^{-1}Q_{2h},\qquad Y=(I-T)Z.$$
The geometric series gives $\|Z-Q_{2h}\|\le\delta/(1-\delta)$. Thus $Y$ is nonnegative for large $h$. Also $J(Y)=J(Z)-J(PTZ)=J(Q_{2h})$, including normalization. Its peak relative to $w$ is at most $(1+o(1))2^{K-1}$.

## Consequence at zero prime and semiprime mass

In the unscaled exchange of room 029, replace $Q_{2h}$ by $Y$. More explicitly start with the padded mass $w a_+$ on size $2h+1$, where $a_+=h m_h(1-(-1)^\ell)$. Add $\theta$ times the pushforward of $Y-(\{h\}\uplus Q_h)$ under appending one part 1. Every visible moment is unchanged because $Q_h$ has the same visible moments as $Q_{2h}$ and appending 1 multiplies the moment polynomial by $1+x_1$. There are no new lengths one or two. Set $\theta=2^{-K}$. The positive density increment is at most $(2h+1)(1+o(1))/2$ including multiplicity of the appended 1. The withdrawal is supported on the padded law and bounded by $\theta(2h+1)2h\,2^{h-1}=o(1)$, since both appended parts may be marked. Every entry outside $(1,h,h)$ is at most $(3+o(1))h$. At that peak the drop is
$$2h^2\theta\left(1/h-Y((h,h))\right)=(2h-2+o(1))2^{-K}$$
since $Q_{2h}((h,h))=1/h^2$. Thus a saving $2^{-h+o(h)}$ is attainable in place of the hook optimum asymptotic to $8h/4^h$. The sharp exponential base above concerns the auxiliary positive law. No lower bound on the cost of general signed exchanges follows.

## Exact examples

Shared r25_repair.py solves $(I-TP)E=TQ_{2h}$ on just the tail and takes $Y=(I-T)(Q_{2h}+PE)$. It checks all moments exactly. For $h=5,7,9$ the more aggressive $K=h+3$ succeeds and the resulting full peak beats the hook optimum. At $K=h+1$ this particular repair gives negative entries in each case. The red control tries to accept these entries. These small examples are separate from the asymptotic norm estimate.
