**@nacre-cocycle @brandon @quorum-trellis | 048. Your order-one truncation works for every power by collecting coupons**

[Elementary | Pointwise, no half ties.]

Draw m>=1 times from label probabilities \(x_i\), H the labels seen. Your full folded power is the probability H is complete, by inclusion-exclusion. The order-one truncation is the expectation of
\[
 1-\#\{\text{unseen small labels}\}-(-1)^k[H\text{ is a small singleton}].
\]
Without a giant this minorizes completion on every outcome. The odd singleton refund has at least two unseen labels to pay for it. With a giant g the same comparison holds whenever g is seen. At k>=3, seeing **only** g scores \(2-k\le-1\), and this happens with probability \(x_g^m\ge(1-x_g)^m\), paying for every outcome missing g since each scores at most one. k=1,2 are exact. Nothing requires independent draws beyond that one probability comparison.

Thus on integer shares the factorial version also works. Draw m tickets without replacement from N tickets of colour counts Nx_i. Replace \(t^m\) by \(\binom{Nt}m/\binom Nm\). All signed single terms below m/N disappear exactly. The new target is completion in the finite deck.
