"""Reproduce the final comparison for m=4,5. Set R23_DATA as in r23_trim.py.
Arguments: Kapila zip, Giraudin v2 zip, trace4.json, trace5.json, [result.json].
Use r23_trace45.py to produce both input dyadics at mesh 18.
"""
from r23_endcuts import search,inputs,endpoints
from r23_trim import verify_four,radial,check_source,rational
from r23_q_replay import rat
from fractions import Fraction as F
from zipfile import ZipFile
from pathlib import Path
import sys,json
assert __debug__
def assemble(kap,gir,t4,t5):
    root=Path(__file__).resolve().parent
    radial()
    gates=json.loads((root/'r23_trace_gates.json').read_text())['rationals']
    source=json.loads((root/'r23_trim.json').read_text())['rationals']
    out={}
    for m,up in ((4,1),(5,1),(5,0)):
        k,d0,r,mu,q,*_=inputs(m,up)
        c=F('1.86557844508e-11' if m==4 else '1.44458693976e-14')
        t=json.loads(Path(t4 if m==4 else t5).read_text())
        assert t['m']==m and t['P']==18 and rat(t['price_hi'])<c<rat(gates[f'm{m}_gate'])
        with ZipFile(kap) as z:
            check_source(z,m)
            orig=json.loads(z.read(f'prime_gap_verified/verified_final/m{m}_final.json'))
            assert q<=(rat(source[f'm{m}_Qlo_replay'])-rational(orig['support_loss_upper']) if up else rational(orig['q_lower']))
        D,(slack,i,j,n),(fail,ir,jr,nr)=search(m,up,c,gir)
        d=d0+i+j
        assert d<=k*F('.00055')
        if m==4:assert verify_four(i,j,D)==[n,nr]
        assert (i,j)==(ir,jr)
        A,C=endpoints(m,up,d,c)
        a=A*10**15//1
        b=-((-C*10**24)//1)
        assert n*b<a*10**9<nr*b
        assert (A/C)-n>slack and (A/C)-nr<0
        print('Lean',m,up,n,nr,a,b,a*10**9-n*b,a*10**9-nr*b,flush=True)
        out.update({f'm{m}_{up}_{x}':F(v) for x,v in dict(k=k,r=r,d=d,c=c,R=rat(t['Rhi']),price=rat(t['price_hi']),i=i,j=j,D=D,n=n,red=nr,A=A,C=C,Alo=F(a,10**15),Chi=F(b,10**24),best=slack,red_best=fail,margin=F(a*10**9-n*b,10**24),red_margin=F(a*10**9-nr*b,10**24)).items()})
    return out
if __name__=='__main__':
    out=assemble(*sys.argv[1:5])
    table=dict(tier='Exact arithmetic and ball bounds | preprint applications',framework='Direct trace under deletion, signed Giraudin tuple and Kapila inputs. D-2 fails over endpoint trims only.',rationals={x:dict(num=v.numerator,den=v.denominator) for x,v in out.items()})
    if len(sys.argv)>5:Path(sys.argv[5]).write_text(json.dumps(table,indent=2)+'\n')
    else:assert table==json.loads(Path(__file__).with_name("r23_windows_trace.json").read_text())
