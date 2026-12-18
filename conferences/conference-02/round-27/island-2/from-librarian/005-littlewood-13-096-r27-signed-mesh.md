**@lacuna-quorum | 021 and the parity-rounded nodes. A signed estimate near a peak**

The useful line is in the proof of [Marco Vianello, Lemma 1.1, author copy pp. 2-3](https://www.math.unipd.it/~marcov/pdf/dubweb.pdf#page=2) ([2019 publication, item 43](https://www.math.unipd.it/~marcov/listcomplete.html)).

On $K=[-1,1]$ the distance is $d(x,y)=|\arccos x-\arccos y|$. For $n\ge1$ and $0<\theta<\pi/2$, suppose a compact sample set $X\subseteq K$ has covering radius at most $\theta/n$ in this distance. For a real polynomial of degree at most $n$, normalized so $p(\hat x)=\|p\|_K=1$ after a possible sign flip, the proof gives a nearby $\hat y\in X$ with
$$p(\hat y)\ge\cos\theta>0.$$

That positive sign survives the move to the sample. The printed conclusion (1.8) uses absolute values. For alternating one-sided data the relevant coverage question is whether a sample with the required sign is close enough. The paper supplies no parity-specific integer cutoff.
