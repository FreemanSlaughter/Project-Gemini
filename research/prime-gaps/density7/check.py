"""Exhaustively check first-positive accounting and the surplus bound in a small model."""
from itertools import product
from math import prod

# Unequal counts on the two sides. Four interior positions each, then a
# sparser exterior. Positions beyond the last are at least 12 away.
dist = ([1,2,5,6,9], [0,3,4,7,8,11])
R=3
p=2/5
price=0.017
cases=[]
for bits in product((0,1),repeat=sum(map(len,dist))):
    splits=bits[:5],bits[5:]
    probability=1.
    for positions in splits:
        for i,occupied in enumerate(positions):
            numerator=2 if i<4 else 1
            probability*=(numerator if occupied else 5-numerator)/5
    nearest=[next((x for x,b in zip(xs,bs) if b),12) for xs,bs in zip(dist,splits)]
    slot=next((2*i+s for i in range(R) for s in (0,1) if splits[s][i]),2*R)
    cases.append((slot,sum(nearest),probability))
assert abs(sum(prob for _,_,prob in cases)-1)<1e-12

policy_count=0
for gap in range(1,13):
    def Q(side,j):
        return prod(1-(2 if i<4 else 1)/5 for i in range(j))
    mass=[0.]*(2*R+1)
    chance=[0.]*(2*R+1)
    for slot,g,prob in cases:
        chance[slot]+=prob
        if g>=gap:
            mass[slot]+=prob
    predicted=0.
    for i,x in enumerate(dist[0]):
        if x>=gap: break
        h=sum(d+x<gap for d in dist[1])
        predicted+=Q(0,i)*(0.4 if i<4 else 0.2)*Q(1,h)
    predicted+=Q(0,sum(x<gap for x in dist[0]))
    assert abs(predicted-sum(mass))<1e-12
    for j in range(2*R):
        i,s=divmod(j,2)
        h=sum(d+dist[s][i]<gap for d in dist[1-s])
        lost=p*Q(s,i)*Q(1-s,max(i+s,h))
        assert abs(lost-mass[j])<1e-12
        assert abs(chance[j]/p-Q(s,i)*Q(1-s,i+s))<1e-12
    floor=1/p
    surplus=mass[-1]-price*floor+sum(max(0,g-price*c/p) for g,c in zip(mass[:-1],chance[:-1]))
    upper=price+surplus/(floor if surplus>=0 else 2*floor)
    # Also allow dropping the whole late group.
    for keep in product((0,1),repeat=2*R+1):
        G=sum(b*m for b,m in zip(keep,mass))
        T=floor+sum(b*c for b,c in zip(keep,chance))/p
        assert G/T<=upper+1e-12
        policy_count+=1
print(len(cases),'occupancy patterns, 12 gap thresholds,',policy_count,'policy comparisons passed')
