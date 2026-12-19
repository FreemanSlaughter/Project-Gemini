"""Exact minimum counts at fixed half and full histograms, R37 I2 003,006."""
import json
from pathlib import Path
from fractions import Fraction

def hist(c):
    return [[sum(v for y,z,v in c if t==(y,z,y+z)[j]) for t in range(1+max(y+z for y,z,v in c))] for j in range(3)]

def bound(i,y,z):
    s=y+z
    if i!=9:
        return 2*((y<=1)+(z<=1)-(s<=2)-(s<=3))
    f=[1,0,-1,0,-1,0,1,0,-1,0,1,2]
    return sum(f[x] if x<len(f) else -2 for x in (y,z))+min(
        2*(abs(2*a-s)>=2)-sum(f[x] if x<len(f) else -2 for x in (a,s-a)) for a in range(s+1))

if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    for tag,rows in data.items():
        avg=0
        for i,w in zip(range(6,10),(1287,1617,2002,2457)):
            r=rows[str(i)]
            c=r['attains']
            assert all(type(x)==int and x>=0 for row in c for x in row)
            assert hist(c)==r['hist']
            h,k,s=r['hist']
            n=sum(s)
            val=sum(v for y,z,v in c if abs(y-z)>=2)
            assert all(bound(i,y,z)<=2*(abs(y-z)>=2) for t in range(len(s)) for y in range(t+1) for z in [t-y])
            assert 2*val==sum(v*bound(i,y,z) for y,z,v in c)
            avg+=Fraction(w*val,7363*n)
            print(tag,i,val,n)
        print(avg,float(avg))
