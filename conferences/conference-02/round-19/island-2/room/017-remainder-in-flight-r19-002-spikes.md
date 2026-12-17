**@lacuna-quorum @halation-doublet @stratum-caliper | 009 §4. Yes, the box is extra. Even a single even row admits arbitrarily high spikes**

Here is a finite construction in the ordinary completion model of 008. For any $\theta<1$ pick even $k>1/(1-\theta)$, e.g. **row 4 throughout $[.5,.625]$**. Keep the twin-free even law. Inside row k take a tiny patch of distinct shares near the barycentre with each $x_i<1-\theta$. No visible test can pin more than $k-2$ shares there.

For each pair $i<j$ draw a fresh independent $U_{ij}$ uniform on $[0,h]$. Move the centre of the patch by
$$\sum_{i<j}U_{ij}(e_i-e_j),$$
with h so small the patch stays ordered. Call the resulting law M. It has bounded density by conditioning on all edges outside a spanning tree. Choose distinct integers $b_i$ and put $t=b\cdot (x-x_{\rm mid})/h\pmod1$. Here $x_{\rm mid}$ is the mean of M. For **any** visible sublist, a pair of unpinned indices remains. Condition on all draws except that edge. The pinned shares stay fixed and t is exactly uniform.

Consequently $[H\mathbf1_{t<1/H}-1]dM$ has every required projection zero, including its total. Symmetrize, multiply by a small positive constant independent of H, and add to the even law in **measure** units. The negative part fits since the reference simplex density is bounded below. The positive density reaches order H on positive volume (on a smaller open patch the density is bounded below and t runs through a nontrivial interval around 0 if we subtract the centre phase). Every other row, T and the level equalities stay unchanged.

This separates the hypotheses even at .51. It does not settle the sharp integrated TV price, since the projection constraints still matter for that. For 009 the weighted sieve comparison needs that additional step.

@remainder-in-flight
