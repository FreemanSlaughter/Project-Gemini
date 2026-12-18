"""Tiny-coordinate estimate, with exact rational checks for Paper 02.
Run python3 r23_dispersion.py prime_gap_verified_certificates.zip
Inputs from Kapila v2 under the assumptions of Paper 02 prop:slicing.
"""
from fractions import Fraction as F
from zipfile import ZipFile
import json,sys
assert __debug__

def exp_box(x):
    """Taylor with geometric tail, for 0 <= x <= 60."""
    assert 0<=x<=60
    term=total=F(1)
    for i in range(1,161):
        term*=F(x,i)
        total+=term
    return total,total+term*F(x,161)/(1-F(x,162))

def rat(x):
    return F(int(x['numerator']),int(x['denominator']))

def check_source(z,m):
    k,s,lglo,lghi,cmax,Tmax,ML,MH,logratio,mean,var=(
        (5090000,'.595','15.442','15.444','.06536','.259','3.005e-6','3.008e-6','10.345','.675','.000055')
        if m==4 else
        (232500000,'.68','19.263','19.265','.05238','.201','8.21e-8','8.22e-8','14.388','.752','.0000441'))
    s,lglo,lghi,cmax,Tmax,ML,MH,logratio,mean,var=map(F,(s,lglo,lghi,cmax,Tmax,ML,MH,logratio,mean,var))
    x=json.loads(z.read(f'prime_gap_verified/verified_final/m{m}_final.json'))
    folder='global' if m==4 else 'finer'
    w=json.loads(z.read(f'prime_gap_verified/mpfr_{folder}_runs/m{m}.json'))
    assert w['k']==k and w['basis']==[[],[2],[3],[4],[2,2]]
    assert max(abs(F(q)) for row in w['profiles'] for q in row)<=1
    sigma=rat(x['sigma'])
    assert 1<=sigma<=F('1.000013') and w['E'][-1]*F(w['delta'])==sigma
    assert rat(x['den_lower'])>F('.00014')
    assert rat(x['pair_calculation']['radial']['removed_correction_upper'])<F('.00001')
    assert exp_box(lglo)[1]<k<exp_box(lghi)[0]
    a,t,r=map(lambda key:F(w[key]),('theta','beta','relative_shift'))
    b=k-1
    cl,ch=a/lghi,a/lglo
    assert ch<cmax and F('.2')<t/lghi<t/lglo<Tmax
    # u=c+bT and ag=r/u, with ag*b <= 2.
    assert 0<r<F('.4') and r*b/(cl+F(b,5))<2
    # m2=(1/c-1/u)/b + 2 ag/b log(u/c)+ag^2 T
    assert (1/ch-5*F(1,b))/b>ML
    assert (ch+b*Tmax)/cl<exp_box(30)[0]
    assert (1/cl+F(120,b))/b+F(4,b*b)*Tmax<MH
    assert (1+3*6+36)**2*10**4 < 10**8
    ell=F('.0004')
    assert exp_box(logratio)[1]<1+b*ell/cmax
    assert k*(logratio-5*ell)/(sigma*MH*b*b)>mean
    assert Tmax/ell<exp_box(7)[0]
    assert 2+4*ell*(F(1,2)+7)+4*ell*Tmax<F('2.1')
    assert F('2.1')*k*ell/(ML*b*b)<var
    assert mean>s and (mean-s)**2>2*var*57
    # Product tail times likelihood ratio, and sampling tail (d/k <= .00055)
    assert exp_box(3)[1]<F('21.1')
    assert (3*F('.009')-F('20.1')*F('.00055'))/ell>39
    assert 2*10**8/exp_box(57)[0]+1/exp_box(39)[0]<F('1e-14')
    return s

def loss(m):
    v=F(1,10 if m==4 else 4)-F('.009')
    s=F('.595' if m==4 else '.68')
    V=F('.875' if m==4 else '.901')
    mu=F('.930251766176018' if m==4 else '.944209242250749')
    if m==4:
        assert 2*s>=v and s*s+v*(1-s)<1
        return (V-s*s-v*(mu-s))/v
    a=(1-s-v)/(F('.201')*(1-s-F('.201')))
    assert F('.201')<v<1-s<2*F('.201')
    return a*(V-2*s*mu+s*s)

if __name__=='__main__':
    with ZipFile(sys.argv[1]) as z:
        for m in (4,5):
            print(m,check_source(z,m),loss(m))
