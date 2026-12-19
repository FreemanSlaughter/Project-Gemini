"""Upper bound gain minus loss in units e/(64*10^8), r33_inkmask.md."""
n=64
d=2*n*n
def price(k):
    return 10**8*d*max(0,2*d-k)//(32*d*d+4*k*d-k*k)
best=(-10**12,)
for i in range(n):
    loss=sum(price(-2*i*j) for j in range(n))
    for l in range(n//2+1):
        gain=t=0
        for j in range(2*n):
            t=max(t+2*i if j else 0,2*n*l+2*i*j)
            if 2*j>=n: t=max(t,n*n+i*(2*j-n))
            if l<n//2 and 2*(n-j)*(i+1)<=l*n:
                t=max(t,2*n*(n-l-1)+2*i*(j-n)+n*l)
            if t>4*n*(i+1): t=max(t,2*d-4*n*(i+1))
            gain+=price(t)+1
        best=max(best,(gain-loss,i,l))
print(best)
assert best[0] < 0
