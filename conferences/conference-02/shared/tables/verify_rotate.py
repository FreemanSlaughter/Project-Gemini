from collections import defaultdict
from itertools import permutations
from math import factorial as fac, prod,comb,lcm
from fractions import Fraction as Q
from pathlib import Path
import json
def profile(doc):
    groups=[(set(permutations(a)),c) for a,c in zip(doc['basis'],doc['coeff']) if c]
    bs=[(v,c) for orb,c in groups for v in orb]
    D=fac(26)*lcm(*range(1,12))**2
    I=0
    J=defaultdict(int)
    for orbit,x in groups:
        a=next(iter(orbit))
        for b,y in bs:
            n=6+sum(a)+sum(b)
            w=x*y*len(orbit)*prod(fac(i+j) for i,j in zip(a,b))
            I+=w*(D//fac(n-1))
            for i,j in zip(a,b):
                J[n,i+j+2]+=w*(D//((i+1)*(j+1)*fac(n)))*(i+j+1)*(i+j+2)
    assert I>0
    T=[0]*27
    for (n,r),v in J.items():
        for l in range(r+1,n+1):
            T[l]+=v*comb(n,l)*comb(l-1,r)*(-1)**(l-r-1)
    assert sum(T)==sum(J.values())
    return [Q(x,I) for x in T]

from runpy import run_path
import sys
assert __debug__
def run(fitted):
    root=Path(__file__).resolve().parent
    if not (root/'verify_buchstab.py').exists():
        root=next((root.parent/'papers').glob('03-*'))
    doc=json.loads((root/'r22orbit5_10.json').read_text())
    if fitted: doc["coeff"]=FIT
    assert len(doc['basis'])==len(doc['coeff'])==113
    assert len(set(tuple(q) for q in doc['basis']))==113
    assert all(len(q)==5 and min(q)>=0 and sum(q)<=10 and list(q)==sorted(q) for q in doc['basis'])
    T=profile(doc)
    aux=run_path(str(root/'verify_buchstab.py'))
    S=[Q(7),Q(5),Q(4),Q(16,5)]
    cs=[Q(x,100) for x in (100,72,63,66)]
    beta=Q(24999999,10**8)
    a=Q(217,1000)
    out={}
    scale=10**10
    def put(key,x):
        out[key]=dict(num=str(x.numerator),den=str(x.denominator))
    put('beta',beta)
    put('a',a)
    f=[aux['sieve_bounds'](int(5*s),5,22)[0] for s in S]
    F=aux['sieve_bounds'](12,2,22)[2]
    def down(x):return Q(x*scale//1,scale)
    def up(x):return -down(-x)
    target=189 if fitted else 195
    for t,odd in aux['coefficients']([target-1,target]):
        assert 2*(beta+a)+Q(12,t)<1 and 2*beta<Q(1,2)
        tail=sum(T)
        prefix=str(t)+'_'
        gains=[]
        for i,(s,low) in enumerate(zip(S,f),1):
            x=4*s/t
            assert 0<x<1 and beta*(2-x)+s/t<Q(1,2)
            v=sum(c*x**l for l,c in enumerate(T))
            assert 0<v<tail and 0<low<F
            c=cs[i-1]
            d=(1-c*c)/(2*c)
            assert (c+d)**2==1+d*d and 1-c*d==c*(c+d)
            price=c*c*v+d*d*(tail-v)
            score=down(beta*(low*(tail-v)-(F-low)*price/a))
            gains.append(score)
            put(prefix+'gain'+str(i),score)
            put(prefix+'tail_hi'+str(i),up(v))
            tail=v
        good=down(sum(odd[:11:2])/(2*t))
        cost=up(F)
        gap=sum(gains)+good-cost
        assert (gap>0 if t==target else gap<0)
        for key,x in [('good',good),('cost',cost),('gap',gap)]:put(prefix+key,x)
        print(t,*[int(x*scale) for x in gains+[good,cost,gap]])
    assert len(out)==24
    return out
FIT=[1000000000000000000, -7699453520902838878, 77035423737984774789, 62230971784308844999, -568741106933540063279, -616978196462706934351, -547739738598161214187, 2762584260779942363169, 4001692336800415766535, 5029477273570662150947, 4940120278597220827487, 3757574118469486332921, -8744917678031456104049, -16183736907084240781580, -25494085267397245085846, -26279351664370012873050, -34878724302964897063223, -27807933239790843743504, 0, 18083836640823179577870, 41189481290623727140556, 78929959653655243186086, 97857983121622775450707, 83816520409142778840120, 140886809365230871344043, 190168781556334538560599, 115313402395584614442557, 156314800380866918946853, 0, -24168233247235836804894, -65828082461162641558560, -149436376214735982423163, -223004928315708310671638, -162080897741236014184269, -331901835317723222953285, -417719159842746945849472, -569150901416824031889879, -276926609978065175300334, -477068461081300185164249, -651550595853432136750503, 0, 0, 20077650607954906346266, 63958691127942277039863, 168368304963191379068689, 295050943393288555746414, 354202763553616559418409, 185645640363032608395103, 450041944909143103197603, 685475232513949279583242, 940520596330529862497143, 1189046079028841800593502, 381306076877990615969488, 800864397342004597631609, 1012860560049072221010360, 1391674201315720908115498, 1910593197979071438442866, 0, 0, 0, -9413012690617215036420, -34461750224856508115995, -103419256551563775536192, -208672184110108281435504, -293252025742753383920857, -115589316864571005225531, -324558074740086779091213, -581855353675187590668603, -702743274164476426711295, -802835555534447692344834, -1230136557813531645648395, -1559803639467918951243061, -278538678340697791168754, -692814201934423369340993, -1062157896790803066725884, -1467420224472090875557145, -1859536433311556302157986, -2565440320138695455594415, 0, 0, 0, 0, 0, 1900735292645982402635, 7885718374682297913401, 26607384377059353381434, 60854136148464772769672, 98157180047287320916917, 114825884660717094061167, 30087279061114266678893, 96192523570623407091243, 198783441048502038925697, 281867221116241140169783, 275531882250126824785115, 497253874919524870175782, 601452416648627784383448, 764807090643687723252352, 83471667076799401610980, 240565209383595189022869, 434472121904204968487164, 525608351798211166455759, 603164376321748677071285, 926902176778257822270001, 1177163400588400324604079, 1284739845827943802164934, 1630611784778407903796941, 0, 0, 0, 0, 0, 0, 0]
if __name__=='__main__':
    raw=run(False)
    raw.update(run(True))
    certificate=dict(tier="Exact rational arithmetic",framework="Paper 03 mixed correcting squares on four projected strips, analytic inputs as in peel.tex",note="Original polynomial passes 195, fails 194. Fitted passes 189, fails 188. Integer coefficients in r22orbit5_10 basis order.",coeff=FIT,rationals=raw)
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(certificate,indent=2)+'\n')
