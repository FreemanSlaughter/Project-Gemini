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
    u,v=F(12,32),F(13,32)
    x=giant(c,3,v)
    A=add(sub(sub(sub(sub(E,G),S5),x),giant(c,7,v)),giant(c,5,u))
    B=sub(x,giant(c,3,u))
    return [out(z) for z in (A,B,E)]
def det(a,b,c,d):return sub(mul(a,d),mul(b,c))
def main():
    rows=[row(c) for c in ([1,-1,0],[-1,0,1])]
    (a,b,e),(c,d,f)=rows
    den=det(a,b,c,d)
    boxes=[out(div(num,den)) for num in (det(e,b,f,d),det(a,e,c,f))]
    for r in [*rows,[den],boxes]:print([(int(l*10**8),int(h*10**8)) for l,h in r])
    cap=F(2349 if '--red' in sys.argv else 2350,1000)
    assert all(0<l<=h<cap for l,h in boxes),'upper weight exceeds requested cap'
    result=dict(rows=[list(map(encode,r)) for r in rows],weights=list(map(encode,boxes)),
                cap=rat(cap),det=encode(den))
    f=path.with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(result,indent=1)+'\n')
    assert json.loads(f.read_text())==result
    print('PASS')
if __name__=='__main__':main()
