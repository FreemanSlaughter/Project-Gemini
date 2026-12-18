"""Replay the two different cap-3.262 fits in s6_twobrackets.md."""
from fractions import Fraction as F
import json,runpy,sys
from pathlib import Path
assert __debug__
file=Path(__file__).resolve()
base=file.parent
if not (base/'s6_sinecells.py').exists():base=file.parents[3]/'shared'/'tables'
# Avoid passing our command-line switches to the imported replay.
args=sys.argv[1:]
sys.argv=sys.argv[:1]
m=runpy.run_path(str(base/'s6_sinecells.py'))
p,q,add,sub,scale,mul,div,det,encode,out,giant,signed,get,interval,sg,st=[m[x] for x in
 'p q add sub scale mul div det encode out giant signed get interval sin_giant sin_total'.split()]
M=F(3262,1000)
def make(c):
    if c:
        d=signed(c)
        E,G,T=[get(d[key]) for key in ('E','G','3')]
        H=lambda k,i:giant(c,k,F(i,32))
    else:
        E,G,T=interval(-2),interval(0),div(st(3),(p,q))
        H=lambda k,i:div(sg(k,F(i,32)),(p,q))
    B=sub(T,H(3,16))
    D=H(7,16)
    def shell(i,j):return sub(H(3,j),H(3,i))
    # Free p, and zero p with a free normalized deficit.
    return [[out(v,10**12) for v in row] for row in [
       [shell(8,9),B,G,sub(E,scale(add(D,shell(9,12)),M))],
       [shell(10,11),shell(15,16),interval(int(not c)),sub(E,scale(add(D,B),M))]]]
def solve(rows):
    den=det([u[:3] for u in rows])
    weights=[out(div(det([[u[3] if i==j else u[i] for i in range(3)] for u in rows]),den)) for j in range(3)]
    print([(str(a),str(b)) for a,b in weights])
    assert all(0<l<=h<M for l,h in weights[:2])
    return weights[2],dict(rows=[list(map(encode,u)) for u in rows],det=encode(den),weights=list(map(encode,weights)))
mat=[make(c) for c in ([1,-1,0],[-1,0,1],None)]
(P,first),(D,second)=map(solve,zip(*mat))
arm=json.loads((base/'r30_primefree_dual_modes.json').read_text())['arms']['arm1_4modes_R135_S2']
def read(x):return F(x['num'],x['den'])
assert arm['c_pouly']==[2,-3,1]
gap=read(arm['E_lo'])-M*read(arm['C_tot_ub'])
pl=gap/read(arm['g0_hi'])
dl=gap/read(arm['beta_even'][0])
assert F(30892,100000)<pl<=P[0]<=P[1]<F(91127,100000)
assert F(45627,100000)<dl<=D[0]<=D[1]<F(192953,100000)
doc=dict(prime=first,deficit=second,prime_bracket=encode((pl,P[1])),deficit_bracket=encode((dl,D[1])))
dst=file.with_suffix('.json')
if '--write' in args:dst.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(dst.read_text())==doc
if '--red' in args:assert D[1]<F(1929,1000),'witness exceeds 1.929'
print('PASS')
