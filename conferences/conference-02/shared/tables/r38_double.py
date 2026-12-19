"""30 labels. Flat means and one extra mark on two 13-cycles."""
from r37_mark_radius import parts, Q, prod, z, Path, json
from math import comb
V=list(parts(30))[:-1]
p=json.loads(Path(__file__).with_suffix('.json').read_text())
assert len(p)==274
s={v:Q(0) for v in V}
i=0
for j in range(13):
    for a in parts(j):
        for r in parts(30-j):
            if not j and len(r)==1:continue
            s[tuple(sorted(a+r))]+=Q(p[i],z(r))
        i+=1
assert i==272
for v in V:
    if len(v) in (2,3):
        t=2 if len(v)==2 else 6
        s[v]+=Q(p[len(v)-4]*t*prod(v),comb(29,len(v)-1)*z(v))
e=10**9
def slack(v):
    return Q(338*e if v.count(13)==2 else 0,z(v))-s[v]
print(min((float(slack(v)*z(v)/e),v) for v in V))
print([(v,float(s[v]*z(v)/e)) for v in V if v.count(13)==2])
print('mass',sum(p)/e,p[0]/(30*e),p[-2]/e,p[-1]/e,sum(map(abs,p[:-2]))/e)
assert all(slack(v)>=0 for v in V)
# D can be replaced by the following three-list upper expression.
m={(1,3,13,13):Q(1,3),(2,2,13,13):Q(1,8),(4,13,13):Q(98,1000)}
assert all(s[v]<=e*m.get(v,0) for v in V)
assert sum(p)>4068*e//1000 and 0<p[0]<275*30*e
assert -541*e<p[-2]<0 and -375*e<p[-1]<0
assert sum(map(abs,p[:-2]))<43643*e
assert Q(4068,1000)-4-43643*Q(1,10**6)>275*Q(88,10**6)
assert Q(4068,1000)-4*sum(m.values())-43643*Q(1,25000)>275*Q(35,100000)
