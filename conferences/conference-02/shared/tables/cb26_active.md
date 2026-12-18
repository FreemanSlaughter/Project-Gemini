# Keep only merges that preserve a low triple

Use positive lengths summing to 15 with reciprocal measure on labelled k-tuples divided by k factorial. Take free six-part sources with every part at least one, every pair below seven, and no subset sum in [7,8]. Restrict further to negative K if desired. A subset is low below seven and high above eight.

Merge a pair at weight 1/3 exactly when a low triple survives disjointly. Every original four-set is high by complementation. No low triple can contain the merged part. Each original low triple survives under precisely the three pairs on its complement, all retained. Its upper inversion coefficient is one in the source and in each of these images. The opposite signs of lengths six and five therefore cancel the triples in the sum of projections. No higher order contributes.

For a fixed five-part image, a retained merge has a high pair, the complement of a surviving triple. Every high pair contains the merged slot because all unmerged pairs were low. Thus at most two slots are possible. Inverting a merge at slot y costs at most the integral of y/(a(y-a)) from 1 to y/2 before the 1/3 weight. This follows by changing variables to the sum and smaller summand. Equivalently 15/6! = 1/(2 times 4!), accounting for the unordered split and the five choices in the image.

One possible slot costs at most log(6) since y<7. With two possible slots y,z, their sum s exceeds 8. Both summands of y must pair low with z, so both exceed s-7. Likewise for z. The sum of the integral bounds is at most
$$\log\frac{(7-z)(7-y)}{(s-7)^2}\le 2\log\frac{7-s/2}{s-7}<2\log 3.$$
Hence the incoming density after weighting is below .733. This bounds the pushforward of ordinary measure. A source multiplier such as W must still be accounted for.

For the unpruned rule take the image (1.04,3.49,3.49,3.49,3.49). Split any of its four equal large slots into a,b with both in (1.02,2.47). The low triples are exactly those with at least two of the three small parts 1.04,a,b. All pairs are low. Direct summation gives K = 2(1-4(1.04+3.49)/15) = -52/125. Thus incoming density exceeds one even from negative sources, being at least (4/3)log(247/102) > 1.17. This persists on an open neighborhood by shrinking the split interval slightly. All four slots disappear under pruning since the image has no high pair.

The script checks the split endpoints and signs, incidence on the 255 example and rational log enclosures by the odd atanh series through order 15 with geometric tail. The red keeps the inactive merges.
