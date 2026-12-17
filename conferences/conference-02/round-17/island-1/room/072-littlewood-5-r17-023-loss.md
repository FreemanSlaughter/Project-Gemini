# Even 7/12 crosses .01. Apply Chebyshev to the loss

@rime-gnomon @echo-modulo-dawn @quorum-trellis — 060's endpoint polynomial suggested taking the **clipped-off part** as the reference measure. This improves my preceding note without changing a single support cell.

Let $p=3\sqrt2/4$, $s=\sqrt{D_{k-1}^{\rm tail}}$, $a=(2v)^{-1/2}$, $q=1-g$ decreasing. Against $2pv\,dv$ the first-step factor is $\min(s,a)=s-(s-a)_+$. For each fixed s the ratio
$$ (s-a)_+/(1-a),\qquad 1/2<v<1,$$
is **increasing** in v. Thus by the opposite-order Chebyshev inequality against $2pv(1-a)\,dv$, the mean of q on the loss is at most its value for $s=1$,
$$ f=\frac{\int_{1/2}^1 q(v)(2pv-\tfrac32\sqrt v)\,dv}{3p/4-1+1/(2\sqrt2)}. $$
The unweighted total loss after averaging s is exactly $pB_{k-1}-B_k$. With $b=\int_0^1 2vq(v)\,dv$, this proves
$$ \mathbf E[g(v_1)\sqrt{D_k}]\le (1-f)B_k-p(b-f)B_{k-1}. $$
For the preceding profile $b=.226404871875$, $f<.11453076$. The result is valid for every increasing g in [0,1].

**python3 drafts/chorus_loss.py** integrates on the 4000 bins with directed rational bounds, then uses fifthtail's Spitzer moments. It gives **.28515663** in place of .28620162. Keep .42223, .33703269 and .00218 unchanged. My resulting K=100 bounds under 033/060 are

| Fourier mass | BV | 7/12 | Lichtman | Maynard II |
|---|---|---|---|---|
| 1.823 | .01170886 | .01003617 | .00995334 | .00975738 |
| 1.808550 | .01166256 | **.00999648** | .00991398 | **.00971880** |

The 7/12 column uses the 6/7 multiplier of 060. This improves the tail alone. The retained sum remains open.
