"""Independent 2,818-gap verification and cover-weight reconstruction.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
"""
import csv
import math
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path

if not __debug__:
    raise RuntimeError('Run the verifier without -O')
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else next(
    parent for parent in Path(__file__).resolve().parents if (parent/'rescue7/targets.97').is_file())
home=root/'rescue7'
getcontext().prec=50
P=875788207098494450686130736906191855537137633
G=2818
Q=P+G
m=379857900
K=13
R=3700
H=1410
primes=[v for v in range(2,7001) if all(v%d for d in range(2,math.isqrt(v)+1))]
wheel=[v for v in primes if v<=97]
tail=[v for v in primes if v>97]
A=math.prod(wheel)
B=0
step=1
c,*residues=map(int,(home/'cover/custom.2820.97').read_text().splitlines()[1].split())
for q,r in zip(wheel,residues,strict=True):
    B+=step*next(j for j in range(q) if (B+step*j+r)%q==0)
    step*=q
assert 0<=B<A==step
origin=m*A+B
middle=origin+H
assert P==origin-678 and Q==origin+2140
with (root/'records/allgaps.sql').open() as f:
    rec=next(r for r in f if r.startswith('INSERT INTO gaps VALUES(2818,'))
    row=next(csv.reader([rec.partition('(')[2].strip()[:-2]],quotechar="'"))
    earlier=int(row[-1])
    assert P<earlier==8083001535361010126621226066046546624982078809
print('Old',earlier,row[5],row[6],'merit',D(G)/D(earlier).ln())
print('New',P,Q,'merit',D(G)/D(P).ln())
print('Percent increase',(D(earlier).ln()/D(P).ln()-1)*100)
print('97#',A,'CRT offset',B)
print('Window origin',origin,'middle',middle,'distances',middle-P,Q-middle)
# Verify all interior positions using direct divisors or Euler/Fermat witnesses.
unstruck=[]
for x in range(P+1,Q):
    if any(x%q==0 for q in primes):
        continue
    assert pow(2,x-1,x)!=1
    unstruck.append(x)
print('Interior witnesses',G-1-len(unstruck),'divisors and',len(unstruck),'Fermat failures')
survivors=[x for x in range(origin,origin+2*H) if all(x%q for q in primes)]
left=[x for x in survivors if x<middle]
right=[x for x in survivors if x>=middle]
print('Sieve survivors',len(survivors),'left',len(left),'right',len(right))
assert len(survivors)<=137 and len(left)>=K and len(right)>K
print('Clear interior survivors by side',len(left),right.index(Q))
assert right.index(Q)>=K
# Full n+1 certificates.
certificate={
    875788207098494450686130736906191855537137633: (10, (2, 617, 11329, 62645857234656347344420140113601820169)),
    62645857234656347344420140113601820169: (3, (2, 3, 3, 5, 617, 67456931033188813, 16723920868591253)),
    67456931033188813: (8, (2, 13, 13, 199576719033103)),
    199576719033103: (11, (2, 2, 2, 2, 7, 1217, 2693, 543707)),
    16723920868591253: (5, (2, 3, 337, 503, 16443299519)),
    16443299519: (23, (2, 2, 2, 2, 2, 2, 3, 3, 5, 5709479)),
    875788207098494450686130736906191855537140451: (2, (2, 2, 3, 97, 731059583, 50731287654589, 20286982406229804689)),
    731059583: (5, (2, 2, 2, 2, 2, 2, 2, 3, 1903801)),
    50731287654589: (2, (2, 5, 29, 18583, 9413737)),
    20286982406229804689: (3, (2, 3, 5, 676232746874326823)),
    676232746874326823: (19, (2, 2, 2, 3, 7, 13, 309630378605461)),
    309630378605461: (6, (2, 167, 426163, 2175311)),
}

def coefficient(n,d,k):
    """Coefficient of X in X^k modulo X^2-X+d and n."""
    a,b=0,1
    for bit in bin(k)[2:]:
        a,b=(a*a+2*a*b)%n,(b*b-d*a*a)%n
        if bit=='1':
            a,b=(a+b)%n,(-d*a)%n
    return a

def verify(n):
    if n<10**8:
        assert n>=2 and all(n%j for j in range(2,math.isqrt(n)+1))
        return
    d,factors=certificate[n]
    assert math.prod(factors)==n+1
    assert math.gcd(2*d*(1-4*d),n)==1
    assert coefficient(n,d,n+1)==0
    for q in set(factors):
        assert 1<q<n
        verify(q)
        assert math.gcd(n,coefficient(n,d,(n+1)//q))==1

verify(P)
verify(Q)
print('Both endpoints pass the full n+1 primality proof')
# Independent reconstruction of placement weights in the 97# model.
targets=dict(tuple(map(int,line.split())) for line in (home/'targets.97').read_text().splitlines())
assert targets[G]==32
assert (513000001*A+5200)<earlier
s=math.prod(1-1/q for q in tail)
prob=[math.prod(q/(q-1) for q in wheel)/math.log(A*(1000000+(2*i+1)*8000000)) for i in range(32)]
slope=-math.log(1-sum(prob)/32/s)
# Offset indices in this section are relative to the midpoint.
xs=[i for i in range(-R,R+1) if math.gcd(i+middle,A)==1]
window=[i for i in xs if -H<=i<H]
assert len(window)==c==284
mid=sum(x<0 for x in xs)
cv=[math.prod(1-(1 if h%q==0 else 2)/q for q in tail)-s*s for h in range(2*R+1)]
rho=[sum(cv[abs(x-y)] for y in window) for x in xs]
summed=[0.]
for v in rho:summed.append(summed[-1]+v)
sd=math.sqrt(sum(v for x,v in zip(xs,rho) if -H<=x<H))
z=(137+.5-s*c)/sd
skip=round(K/s)
masses={}
placements=[]
for i in range(mid-skip):
    for j in range(mid+skip,len(xs)):
        gap=xs[j]-xs[i]
        if gap>R:
            break
        if gap not in targets:
            continue
        shift=(slope*(summed[j]-summed[i+1])-(rho[i]+rho[j])/s)/sd
        keep=.5*math.erfc(-(z+round(shift,2))/math.sqrt(2))
        mass=keep*sum(u*u*(1-u)**(j-i-1) for u in prob[:targets[gap]])/32
        masses[gap]=masses.get(gap,0.)+mass
        if gap==G:
            placements.append((mass,xs[i],xs[j]))
        if (xs[i],xs[j])==(P-middle,Q-middle):
            winning=(mass,xs[i],xs[j])
            print('Actual placement wheel interior counts by side',mid-i-1,j-mid,'modeled minimum',skip)
            print('Estimated selection for actual placement',f'{keep:.9g}')
total=sum(masses.values())
published=next(line for line in (home/'ranking.txt').read_text().splitlines() if line.startswith('Selection 97 2 '))
assert math.isclose(total,float(published.split()[5]),rel_tol=1e-7)
rank=sorted(masses,key=masses.get,reverse=True).index(G)+1
print('Modeled gap length rank',rank,'of',len(masses),'eligible lengths with valid placements')
print('Modeled mass at 2818',f'{masses[G]:.9g}','share',f'{100*masses[G]/total:.6f}%')
print('Placements for 2818',len(placements),'strictly higher by modeled weight',sum(v[0]>winning[0] for v in placements),
      'equal including actual pair',sum(v[0]==winning[0] for v in placements))
print('Modeled mass of actual placement',f'{winning[0]:.9g}','share of 2818',f'{100*winning[0]/masses[G]:.6f}%')
