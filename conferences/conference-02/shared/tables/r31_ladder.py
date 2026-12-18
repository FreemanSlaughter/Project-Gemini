"""Reuse the weighted seven-share integrals on shorter lists of projections."""
import hashlib,json,runpy,sys
from fractions import Fraction as F
from pathlib import Path
assert __debug__
file=Path(__file__).resolve()
base=file.parent
if not (base/'s6_sinecells.py').exists():base=file.parents[3]/'shared'/'tables'
args=sys.argv[1:]
sys.argv=sys.argv[:1]
m=runpy.run_path(str(base/'s6_sinecells.py'))
p,q,add,sub,scale,mul,div,det,encode,out,giant,signed,get,interval,sg,st=[m[x] for x in
 'p q add sub scale mul div det encode out giant signed get interval sin_giant sin_total'.split()]
def load(name,digest):
    b=(base/(name+'.json')).read_bytes()
    assert hashlib.sha256(b).hexdigest()==digest
    return json.loads(b)
Z=load('r31_tangent','e97142b15272873f8a330e4e3436f1aee01ee331d9cfa9d8ef67ceb3b4db2aeb')['integrals']
old=load('r30_five','81628aa66cad8c7c9cd23eb0e02b0f2aabbca30689ce91fdd56502dbca0723a5')['rows']
P=['5-0']+['7-'+str(i) for i in [0,1,2,108,109,110,113,114,115,*range(72,85),86,87]]+['7-92-1']
D=P+['7-'+str(i) for i in [*range(3,10),*range(16,20),88]]+['7-36-'+str(i) for i in range(5)]+['7-37-4','7-92-0','7-92-2','7-92-3','7-93-0','7-93-1','7-93-2']
L=[k for k in Z if k.startswith('7-')]
M=F(3262,1000)
def row(i):
    sign=-1 if i==0 else 1
    if i==4:
        E,T,G=interval(-2),div(st(3),(p,q)),interval(0)
        H=lambda k,n:div(sg(k,F(n,32)),(p,q))
    else:
        c=[-sign,0,0,0]
        c[i+1]=sign
        r=signed(c)
        E,T,G=[get(r[x]) for x in ('E','3','G')]
        H=lambda k,n:giant(c,k,F(n,32))
    def W(keys):
        assert len(keys)==len(set(keys))
        z=interval(0)
        for key in keys:z=add(z,scale(get(Z[key][i]),sign))
        return z
    B=sub(T,H(3,16))
    def shell(k,l,h):return sub(H(k,h),H(k,l))
    res={}
    if i<2:
        A=add(add(sub(T,H(3,13)),H(5,12)),add(W(L),shell(7,13,16)))
        res['three']=[A,shell(3,12,13),E]
    if i<3:
        # Old A includes T-H(3,15), H(5,16)-H(5,13), H(7,12), U.
        A=add(get(old[i][0]),add(W(L),shell(3,13,15)))
        A=add(A,add(shell(3,1,2),shell(5,7,13)))
        A=sub(A,shell(7,6,12))
        res['four']=[A,shell(3,2,3),shell(3,12,13),E]
    if i in [0,1,4]:
        Y=H(7,16)
        res['prime']=[shell(3,12,13),B,G,sub(E,scale(add(add(Y,W(P)),shell(3,8,12)),M))]
        res['deficit']=[shell(3,10,11),shell(3,15,16),interval(int(i==4)),sub(E,scale(add(add(Y,W(D)),B),M))]
    return res
def solve(rows):
    def determinant(a):
        if len(a)==3:return det(a)
        (w,x),(y,z)=a
        return sub(mul(w,z),mul(x,y))
    rows=[[out(x,10**12) for x in row] for row in rows]
    den=determinant([row[:-1] for row in rows])
    num=[determinant([[r[-1] if i==j else x for i,x in enumerate(r[:-1])] for r in rows]) for j in range(len(rows))]
    heights=[out(div(n,den),10**7) for n in num]
    print([(int(a*10**7),int(b*10**7)) for a,b in heights])
    return dict(rows=[list(map(encode,r)) for r in rows],den=encode(den),num=list(map(encode,num)),heights=list(map(encode,heights)))
mat=[row(i) for i in (0,1,2,4)]
results={k:solve([r[k] for r in mat if k in r]) for k in ('three','four','prime','deficit')}
def rat(x):return dict(num=x.numerator,den=x.denominator)
red_checks=[]
for k,j,lo,hi in [('three',0,230884,230885),('four',0,28529*10,28535*10),
                  ('prime',2,90871,90872),('deficit',2,192193,192194)]:
    doc=results[k]
    H=list(map(get,doc['heights']))
    red,cap=F(lo,10**5),F(hi,10**5)
    assert all(0<a<=b<(M if j else cap) for a,b in H)
    assert red<H[j][0]<=H[j][1]<cap
    doc.update(index=j,smaller=rat(red),upper=rat(cap))
    red_checks.append(H[j][0]<=red)
dst=file.with_suffix('.json')
if '--write' in args:dst.write_text(json.dumps(results,indent=1)+'\n')
assert json.loads(dst.read_text())==results
if '--red' in args:assert any(red_checks),'all four smaller demands refuted'
print('PASS')
