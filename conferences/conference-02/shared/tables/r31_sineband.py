"""Positive charge of (3,-4,1) + 2 S2/pi. See r31_sineband.md."""
from fractions import Fraction as F
from pathlib import Path
import runpy,sys,json
assert __debug__
file=Path(__file__).resolve()
base=file.parent
if not (base/'r30_mid.py').exists():base=file.parents[3]/'shared'/'tables'
a=runpy.run_path(str(base/'r30_primefree_dual_modes.py'))
c=[3,-4,1]
beta=[F(2)]
N=180
def low():
    a['verify_cells5']()
    C3,t3=a['cert_C3'](c,beta,N=96,D=32)
    C5,t5=a['cert_C5'](c,beta,N=24)
    vals=a['cert_signed'](c,beta,K=52,N_ser=84)
    return dict(C3=t3,C5=t5,signed=list(map(a['rat'],vals)))
def band():
    P=a['precompute_pb_tables'](N)
    costs=a['cert_band'](c,beta,P,N)
    return {str(k):a['rat'](v) for k,v in costs.items()}
def mid():
    m=runpy.run_path(str(base/'r30_mid.py'))
    # One extra sine term, exactly at sample i=2. No effect beyond 6000.
    w=m['weight']
    def adjusted(i,c):
        v=w(i,c)+2*int(i==2)
        assert v==a['b_harm'](c,beta,i)
        return v
    m['table'].__globals__['weight']=adjusted
    return m['table']({'sine':(c,[N]*5)})['sine']

def q(z):return F(z['num'],z['den'])
def finalize(b,l,t):
    rat,up,down=a['rat'],a['up_u'],a['down_u']
    assert t['c']==c and t['cuts']==[N]*5 and set(map(int,b))==set(range(7,16,2))
    assert q(t['total'])>=sum(map(q,t['mid'].values()))+q(t['omitted'])
    assert q(t['far'])==F(998937,10**8)
    E=down(F(7,2)*a['PI_LO']/a['S2_HI']-4)
    EU=up(F(7,2)*a['PI_HI']/a['S2_LO']-4)
    g=up(3*a['S2_HI'])
    G=down(3*a['S2_LO'])
    C3=q(l['C3']['upper'])
    C5=q(l['C5']['upper'])
    S=EU-G-q(l['signed'][0])-q(l['signed'][2])
    B=sum(map(q,b.values()))+q(t['total'])+q(t['far'])
    C=C3+C5+(B+S)/2
    assert C>0 and B+S>0
    M=F(3262,1000)
    ratio=E/C
    pmin=(E-M*C)/g
    dmin=(E-M*C)/2
    scalars=dict(E=E,EU=EU,g=g,G=G,C3=C3,C5=C5,S=S,B=B,C=C,M=M,ratio=ratio,pmin=pmin,dmin=dmin)
    print('floor in 1e-8', {k:v*10**8//1 for k,v in scalars.items()})
    return dict(c=c,beta=list(map(rat,beta)),N=N,band=b,low=l,samples=t,totals={k:rat(v) for k,v in scalars.items()})
def check(doc):
    t=doc['totals']
    E,g,C,M,ratio,pmin,dmin=[q(t[k]) for k in ('E','g','C','M','ratio','pmin','dmin')]
    assert 0<C<=F(14127080,10**8) and E>=F(377504514,10**8)
    assert 0<g<=F(424264069,10**8) and ratio==E/C>F(26722,1000)
    assert pmin==(E-M*C)/g>F(78116,100000)
    assert dmin==(E-M*C)/2>F(165710,100000)
    print('threshold',ratio,'prime floor',pmin,'deficit floor',dmin,flush=True)
    if '--red' in sys.argv:assert E>27*C,'the certified allowance does not reach 27'
if __name__=='__main__':
    f=file.with_suffix('.json')
    if '--red' in sys.argv:
        # Fast negative control. Reassemble the saved nonnegative charges.
        d=json.loads(f.read_text())
        doc=finalize(d['band'],d['low'],d['samples'])
    else:
        doc=finalize(band(),low(),mid())
    if '--write' in sys.argv and '--red' not in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(f.read_text())
    check(doc)
    print('PASS')
