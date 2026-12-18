"""Cross the two numerator bounds in r23_means with the tuple in r23_overlap."""
from r23_overlap_check import F, check, load, make, json, sha256, isqrt

def table():
    data=load('r23_overlap.json')
    check(make(data)==data)
    z=load('r23_means.json')['rationals']
    def val(key):return F(int(z[key]['num']),int(z[key]['den']))
    lo,hi,k=data['lo'],data['hi'],data['k']
    ps=[p for p in range(2,k+1) if all(p%i for i in range(2,isqrt(p)+1))]
    residues=dict(zip(ps,load('r22_walk.json')['residues']))
    residues.update(data['changes'])
    keep=bytearray([1])*(hi-lo+1)
    for p,r in residues.items():
        first=(r-lo)%p
        keep[first::p]=bytes(len(keep[first::p]))
    t=[i+lo for i,x in enumerate(keep) if x]
    check(not data['omit'] and len(t)==k and sha256(''.join(f'{x}\n' for x in t).encode()).hexdigest()==data['tuple_sha256'])
    rho,price=val('rho'),val('price')
    check(rho==F(9457552011682609,2**55) and price==F('2.12070e-8'))
    zz=dict(rho=rho,price=price)
    diffs=sorted((y-x for x in t[:300] for y in t[-300:]),reverse=True)
    from bisect import bisect_left
    for label in ('base','strong'):
        q=val(label+'_q')
        b=val(label+'_budget')
        check(b.denominator==1 and b<(rho*q-3)/price<b+1)
        d=diffs[int(b)]
        check(max(t[-1]-t[300],t[-301]-t[0])<=d-2)
        for cut in [d,d-2]:
            n=sum(bisect_left(t,x-cut) for x in t)
            check(n==sum(y>cut for y in diffs))
            g=rho*q-3-n*price
            check(g>0 if cut==d else g<0)
            print(label,cut,n,float(g))
            for key,v in dict(q=q,budget=b,span=F(cut),pairs=F(n),margin=g).items():
                zz[label+('_' if d==cut else '_red_')+key]=v
    return dict(tier="Exact finite calculation | gap implications conditional on preprint estimates",
                framework="Paper 02, Y and the two numerator endpoints of r23_means.json",
                rationals={key:dict(num=v.numerator,den=v.denominator) for key,v in zz.items()})
if __name__=='__main__':check(table()==load('r23_y.json'))
