"""A single triple moment in place of S2. See r31_triples.md."""
from fractions import Fraction as F
from pathlib import Path
from math import comb,prod,factorial as fac
from functools import lru_cache
import runpy,sys,json,hashlib
assert __debug__
file=Path(__file__).resolve()
base=file.parent
if not (base/'r30_primefree_dual_modes.py').exists():base=file.parents[3]/'shared'/'tables'
data=(base/'r31_sineband.json').read_bytes()
assert hashlib.sha256(data).hexdigest()=='a4bef868674ec785094888ced6684d53be988a2d7532f02cfdb6ec9de7c7e88a'
d=json.loads(data)
def val(v):return F(v['num'],v['den'])
def rat(x):return {'num':x.numerator,'den':x.denominator}
r=runpy.run_path(str(base/'r30_primefree_dual_modes.py'))
p,q=r['PI_LO_S'],r['PI_HI_S']
assert d['c']==[3,-4,1] and list(map(val,d['beta']))==[2]
def up(x,D=10**10):return F(-(-x*D//1),D)
def triple(N):
    D=32
    L=10**100
    co=[]
    for j in range(2,D+1,2):
        a=F((-1)**(j//2)*sum(c*f**j for c,f in zip(d['c'],(1,3,5))),fac(j)*4**j*comb(N,j))
        u,v=sorted([a*p**j,a*q**j])
        co.append((j,u*L//1,-(-v*L//1)))
    lo=[sum(comb(m,j)*u for j,u,v in co) for m in range(N+1)]
    hi=[sum(comb(m,j)*v for j,u,v in co) for m in range(N+1)]
    def tri(bal):
        # y barycentric. Balanced x=(1-y)/2, giant x=((1+y0), y1, y2)/2.
        # Bernstein coefficient h_a of the numerator on degree N, scaled up by L.
        def h(i,j,k):
            if (bal and max(i,j,k)==N) or (not bal and j*k==0):return 0
            if bal:return hi[N]-lo[i]-lo[j]-lo[k]
            return hi[N]+hi[i]-lo[N-j]-lo[N-k]
        def cover(i,j,k):
            # coefficients of 8 xyz at degree N times (N)_3
            if bal:return (i*j+i*k+j*k)*(N-2)-i*j*k
            return j*k*(N-2+i)
        # The ratio of coefficients majorizes the normalized integrand
        # if every predecessor coefficient is at least this large.
        row={}
        den=L*12
        mul=8*N*(N-1)*(N-2)*10**10
        for i in range(N+1):
            for j in range(N+1-i):
                k=N-i-j
                n=h(i,j,k)
                if n<=0:continue
                b=cover(i,j,k)
                assert b>0
                row[i,j]=-((-n*mul)//(den*b))
        if bal:offsets=[(2,1),(2,0),(1,2),(0,2),(1,0),(0,1),(1,1)]
        else:offsets=[(1,1),(0,2),(0,1)]
        return [max(row.get((i+a,j+b),0) for a,b in offsets)
                for i in range(N-2) for j in range(N-2-i)]
    A=tri(True)
    B=tri(False)
    assert len(A)==len(B)==comb(N-1,2)
    err=sum(abs(c)*(F(11,14)*f)**(D+2) for c,f in zip(d['c'],(1,3,5)))/(3*fac(D-1))
    def cost(t):
        z=t*10**10
        assert z.denominator==1
        def avg(R):return F(sum(max(0,x-z.numerator) for x in R),len(R)*10**10)
        return up((avg(A)+3*avg(B))/4+err)
    return cost
def extra():
    # Only lengths 7,11,15,... can become more expensive on removing the sine.
    # k=7 by the exact signed product series. All lengths >=11 by sin(t)<=t.
    saved=sys.argv
    try:
        sys.argv=sys.argv[:1]
        m=runpy.run_path(str(base/'s6_sinecells.py'))
    finally:sys.argv=saved
    cost=-m['sin_total'](7)[0]/p
    assert cost>0
    ratio=2*q/(11*12)
    rem=(2*q)**11/(p*fac(11)*fac(10)*(1-ratio))
    assert cost+rem<F(22182,10**6)
    return dict(seven=rat(up(cost)),rest=rat(up(rem)),total=rat(F(44364,10**6)))
def main():
    N=640
    U=triple(N)
    X=extra()
    totals=d['totals']
    H=val(totals['C'])-val(totals['C3'])+val(X['total'])
    E=val(totals['E'])+4
    g=val(totals['g'])
    rows=[]
    for M,t in [(F(4),F(635,100)),(F(3262,1000),F(605,100))]:
        R=U(t)
        C=H+R
        cutoff=(E-M*C)/t
        floor=(E-M*C-t)/g
        row=dict(M=M,t=t,R=R,C=C,cutoff=cutoff,floor=floor)
        print('floors in 1e-10',{k:x*10**10//1 for k,x in row.items()})
        rows.append({k:rat(x) for k,x in row.items()})
    return dict(N=N,extra=X,rows=rows,H=rat(H),E=rat(E),g=rat(g))
if __name__=='__main__':
    doc=main()
    A,B=doc['rows']
    assert val(A['cutoff'])>F(10247,10000) and val(A['floor'])>F(371,10000)
    assert val(B['cutoff'])>F(10672,10000) and val(B['floor'])>F(958,10000)
    f=file.with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
    assert json.loads(f.read_text())==doc
    if '--red' in sys.argv:assert val(A['cutoff'])>F(1025,1000),'this charge misses T=1.025'
    print('PASS')
