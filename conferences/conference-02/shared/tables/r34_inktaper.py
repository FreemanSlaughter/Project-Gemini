# W_k(v) = reference mass at cut 1/v. Endpoint values in units 1/D.
n,D=10000,10**12
def ceil(a,b): return -(-a//b)
lo=[[0]*(7*n+1),[D]*(7*n+1)]
hi=[[0]*(7*n+1),[D]*(7*n+1)]
for k in range(2,7):
    l,h=[0]*(7*n+1),[0]*(7*n+1)
    for j in range(k*n,7*n):
        l[j+1]=l[j]+lo[k-1][j-n]//(j+1-n)
        h[j+1]=h[j]+ceil(hi[k-1][j+1-n],j-n)
    lo.append(l);hi.append(h)
E=ceil(4*sum(hi[k][-1] for k in (2,4,6)),3)
O=R=P=0
for j in range(n,7*n//2):
    v=7*n-j
    O+=ceil((7*n-2*j)*(hi[2][v]+hi[4][v]),j*(v-1))
    R+=7*n*(D+lo[3][v-1]+lo[5][v-1])//(3*(j+1)*v)
    if 2*n<=j and 25*j<63*n:
        P+=ceil((63*n-25*j)*hi[2][j+1]*sum(h[v] for h in hi[1:]),15*D*j*(v-1))
print(E,O,R,P,E+O-R+P)
assert (E+O-R+P)*1321 < 3790*D
