"""Uniform segment certificate for the 1/6 ramp. Python 3, standard library."""
from fractions import Fraction as F
from itertools import combinations
from sys import argv
if not __debug__: raise RuntimeError("Run without Python optimization flags")

# Integer weight, then both endpoints in 168ths, matching by position.
rows = """
716447 30 69 69 28 70 70
1744494 31 68 69 28 69 71
105506 40 61 67 41 63 64
1650682 41 63 64 42 65 61
969964 44 62 62 42 63 63
1187926 46 61 61 44 62 62
2064877 47 60 61 49 61 58
1161755 50 58 60 52 59 57
1676626 50 59 59 47 60 61
152646 52 55 61 54 56 58
65533 52 57 59 54 58 56
1474648 53 56 59 54 58 56
1677579 54 57 57 55 59 54
2194144 55 56 57 56 58 54
330751 28 44 47 49 29 45 43 51
977169 28 45 47 48 29 47 43 49
1341303 28 46 46 48 29 48 48 43
5771 28 46 46 48 29 47 47 45
1204536 29 43 44 52 32 41 42 53
555345 29 44 46 49 30 45 42 51
751028 30 42 45 51 28 45 46 49
379652 30 42 46 50 31 43 42 52
159376 30 43 45 50 31 41 43 53
155298 31 41 45 51 29 44 43 52
312744 31 43 43 51 29 46 44 49
21451 33 42 42 51 29 44 43 52
529154 34 40 41 53 30 42 42 54
8317 34 41 41 52 37 39 39 53
650216 36 39 39 54 37 40 41 50
231844 37 38 38 55 39 40 39 50
863209 37 39 40 52 38 37 38 55
122310 37 39 41 51 40 37 39 52
149183 37 39 42 50 38 40 38 52
366477 37 40 40 51 34 41 41 52
24344 37 40 41 50 40 38 39 51
334241 38 39 40 51 39 36 41 52
518954 38 40 41 49 41 38 39 50
211783 39 39 40 50 41 41 41 45
125489 41 41 41 45 43 43 42 40
253782 29 33 34 35 37 32 36 29 36 35
353171 29 33 35 35 36 32 34 38 30 34
626551 29 34 34 34 37 32 37 29 35 35
218676 30 31 35 36 36 33 32 38 31 34
3557 31 31 35 35 36 33 33 32 32 38
339393 31 32 33 34 38 32 29 37 35 35
100784 31 33 33 34 37 33 34 34 29 38
73302 32 32 32 33 39 34 34 34 30 36
268892 32 32 32 34 38 33 33 33 30 39
571593 32 32 32 36 36 29 34 34 33 38
"""
a = [F(0)]*84
mass = 0
for line in rows.strip().splitlines():
    w,*v = map(int,line.split())
    k = len(v)//2
    x,y = v[:k],v[k:]
    assert k in (3,4,5) and w>0 and sum(x)==sum(y)==168
    assert min(v)>=28 and max(v)<=72
    mass += 2*(k-3)*w
    def add(i,j,m):
        assert i!=j
        for r in range(min(i,j),max(i,j)):
            if r<84: a[r] += F(m*w,10**6*abs(i-j))
    for i,j in zip(x,y): add(i,j,k-2)
    if k>=4:
        for i,j in combinations(range(k),2):
            u,t=x[i]+x[j],y[i]+y[j]
            if k==4: assert 72<=min(u,t) and max(u,t)<=96
            if k==5: assert max(u,t)<=72
            add(u,t,1)
assert mass==31898694
ratio=F(15,4)*F(24,35)**3
z=(ratio-1)/(ratio+1)
L=2*sum(z**i/i for i in range(1,16,2))
assert F(999999,10**6)<168*10**6*L/mass
assert 168*10**6*(L+2*z**17/(17*(1-z*z)))/mass<1
def g(x): return 1/(x*(1-x))
if '--red' in argv: a[48]=a[49]+1
assert all(a[i]<=a[i+1] for i in range(48,71)), 'upper staircase falls'
assert min(g(F(i+1,168))-a[i] for i in [*range(28,48),*range(72,84)])>F(9,10000)
# Upper left sum on each bin, using smaller scale for the subtracted term.
J=1024
D=F(0)
for i in range(28,48):
    h=F(999999,10**6)*a[i]
    for j in range(J):
        t=F(i*J+j,168*J)
        D+=2*(g(t)-h)/(t-F(1,7))/(168*J)
assert g(F(3,7))-a[71]-D>F(1,2000)
print("49 segments, residual density margins > 1/2000. D upper in millionths:", 1+D*10**6//1)
