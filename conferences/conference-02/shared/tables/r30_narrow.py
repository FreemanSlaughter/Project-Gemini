"""A two-cell converse at the first three consecutive odd frequencies."""
from pathlib import Path
from fractions import Fraction as F
import runpy,sys,json
assert __debug__
path=Path(__file__).resolve()
m=runpy.run_path(str(path.with_name('r30_converse.py')))
add,sub,mul,div,out,get,encode,signed,giant,rat=[m[key] for key in
    ('add','sub','mul','div','out','get','encode','signed','giant','rat')]
def row(c):
    v=signed(c)
    E,G,S5=[get(v[key]) for key in ('E','G','5')]
    u,v,t,w=[F(i,1024) for i in (395,397,370,400)]
    x=giant(c,3,v)
    A=add(sub(sub(sub(sub(E,G),S5),x),giant(c,7,w)),giant(c,5,t))
    B=sub(x,giant(c,3,u))
    return [out(z) for z in (A,B,E)]
def det(a,b,c,d):return sub(mul(a,d),mul(b,c))
def main():
    rows=[row(c) for c in ([1,-1,0],[-1,0,1])]
    (a,b,e),(c,d,f)=rows
    den=det(a,b,c,d)
    boxes=[out(div(num,den)) for num in (det(e,b,f,d),det(a,e,c,f))]
    for r in [*rows,[den],boxes]:print([(int(l*10**8),int(h*10**8)) for l,h in r])
    cap=F(234065 if '--red' in sys.argv else 234067,100000)
    assert all(0<l<=h<cap for l,h in boxes),'upper weight exceeds requested cap'
    source=path.parent
    if not (source/'r30_giant_pb_half_zero_float_cert.json').exists():
        source=path.parents[3]/'shared'/'tables'
    data=json.loads((source/'r30_giant_pb_half_zero_float_cert.json').read_text())['rows']['6']
    assert data['coefficients']==[51,-59,19,-13,4,-2]
    def read(k):
        v=data['assembly'][k]
        return F(v['num'],v['den'])
    E,G,L,B,H,Z,C=[read(k) for k in ('E_lo','G_hi','L_hi','B_band_hi','mid_hi','far_hi','C_odd_hi')]
    assert C==L+(B+H+Z)/2==F(5491264481,200000000)
    assert E==F(6442180260,10**8) and G==F(5939696962,10**8)
    M=F(2341,1000)
    gap=E-M*C
    assert E/C>F(2346337,10**6) and gap/G>F(246,100000)
    print('gap',gap,'floor',gap/G,'miss',gap/19)
    result=dict(comparison=rat(M),gap=rat(gap),prime=rat(gap/G),miss=rat(gap/19),rows=[list(map(encode,r)) for r in rows],weights=list(map(encode,boxes)),
                cap=rat(cap),det=encode(den))
    f=path.with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(result,indent=1)+'\n')
    assert json.loads(f.read_text())==result
    print('PASS')
if __name__=='__main__':main()
