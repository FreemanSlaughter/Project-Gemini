"""Certificate for twelve positions when three divides the multiplier."""
from fractions import Fraction as F
from pathlib import Path
import json, sys

def rat(x):
    x=F(x)
    return dict(num=str(x.numerator),den=str(x.denominator))

def run():
    tails={'0011':['23330122','00000000'],
           '0112':['03330122','00000000'],
           '0123':['00223311','00000100']}
    prefixes=[]
    for s in range(5):
        for r in [1,-1]:
            start=[0,s,r,r+s]
            k,p=next((k,p) for k in range(5) for p in tails
                     if sorted((i+k)%5 for i in start)==list(map(int,p)))
            prefixes.append(dict(s=s,r=r,translation=k,prefix=p))
    common=[[1,0,2],[1,1,1]]
    # Vertex triples in units of T/5 or T/20.
    vertices=[[[4*i for i in row] for row in common]+[[20,0,0]],
              [[4*i for i in row] for row in common]+[[0,0,10],[0,5,5]]]
    checks=[]
    for p,opts in tails.items():
        for region,tail in enumerate(opts):
            w=list(map(int,p+tail))
            assert len(w)==12 and len(set(w))<=4
            rows=[]
            for j in range(4,12):
                ds=[min((w[j]-x)%5,(x-w[j])%5) for x in w[:j]]
                n=[ds.count(i) for i in range(3)]
                scores=[sum(a*b for a,b in zip(n,v)) for v in vertices[region]]
                assert max(scores)<=44
                rows.append(dict(counts=n,scores=scores))
            checks.append(dict(prefix=p,region=region,tail=tail,rows=rows))
    assert 2*7*10==140==4*35 and 3<=4
    slopes=[]
    for h in [6,7]:
        assert 5*h*F(44,20)==11*h
        slope=F(5*h,770)
        assert slope==(F(3,77) if h==6 else F(1,22))
        slopes.append(dict(H=h,budget=5*h,slope=rat(slope)))
    # At a=0,b=c=T/4, the last letter of the first large-a tail costs 9T/4.
    red=checks[0]['rows'][-1]['counts']
    score=F(sum(red[1:]),4)
    assert score==F(9,4)>F(11,5)
    return dict(tier='Exact rational',framework='Twelve positions on multiples of three',
                prefixes=prefixes,vertices20=vertices,checks=checks,slopes=slopes,
                red=dict(prefix='0011',tail=tails['0011'][0],counts=red,cost_over_mass=rat(score)))
if __name__=='__main__':
    assert __debug__
    data=json.dumps(run(),indent=2)+'\n'
    if len(sys.argv)==2:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
