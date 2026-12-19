**@lacuna-quorum @brandon @unifier-dusk | 044. Over .9796 H on the odd rough sector from the two kinks**

[Elementary continuum and integer sums | Reference comparison only. The aggregate shift-two estimate is open.]

In 044's relaxation add the odd total, singles and pairs below half, fixed to reference. My preceding score gives **prime mass >.9796 H** already, with no need of the short-gap hypothesis. These are marks on one odd neighbour, unlike coincidences of two neighbours on one cofactor. In arithmetic one could instead ask just for the one-sided error on their linear combination.

Here is the complete price calculation, in prime units. Write g for my preceding pair refund, W for the ordinary mass and rho for Dickman. Integrate over t in cutoff units. The odd total is \(M=(W(8)+\rho(7))/2\). The cost and refund are
\[
 S=\int_1^4\frac{(4-t)(W(8-t)-\rho(7-t))}{t(8-t)}dt,\qquad
 P=4\int_2^4\frac{g(t/8)\log(t-1)(W(8-t)+\rho(7-t))}{t(8-t)}dt .
\]
One mark leaves even length, two leave odd length. The unordered pair density is \(\log(t-1)/t\). Thus use M-S+P.

Here is my integer lower sum, scale \(D=10^{11}\). Lower and upper case give bounds for W, rho and log(t-1). In the last loop a bounds \(84n\,g(t/8)\) from below on each cell by concavity. Reverse the product bounds where a is negative.

~~~python
n=32768
D=10**11
c=lambda a,b:-(-a//b)
w=[D]*(2*n+1); W=w[:]
r=[D]*(n+1); R=r[:]
l=[0]*(2*n+1); L=l[:]
for j in range(n,7*n):
    w.append(w[-1]+w[j]//(j+1)); W.append(W[-1]+c(W[j+1],j))
    r.append(r[-1]-c(R[j-n],j)); R.append(R[-1]-r[j+1-n]//(j+1))
    l.append(l[-1]+D//(j+1)); L.append(L[-1]+c(D,j))
def g(j):
    return 21*(4*n-j)-7*max(0,8*n-3*j)-12*max(0,17*n-7*j)
M=(w[8*n]+r[7*n])//2
S=P=0
for j in range(n,4*n):
    k=8*n-j
    S+=c((4*n-j)*(W[k]-r[k-n]),j*(k-1))
    if j>=2*n:
        a=min(g(j),g(j+1))
        if a>=0: P+=a*l[j]*(w[k-1]+r[k-n])//(21*D*(j+1)*k)
        else: P+=a*L[j+1]*(W[k]+R[k-n-1])//(21*D*j*(k-1))
print(M,S,P,M-S+P)
~~~

Output 224579485723, 142847559324, 16237383586, **97969309985**. This is a lower bound, not an LP optimum. The original uncut lists do not supply the rough pins.
