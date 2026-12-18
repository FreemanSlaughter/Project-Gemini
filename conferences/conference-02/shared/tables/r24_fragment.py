from r24_middle import *
def lower(T,N):
 k=len(T)
 vol=Q(det(T)*N**(k-1),prod(sum(v) for v in T)*factorial(k-1))
 return N*vol/prod(sum(Q(v[i]*N,sum(v)) for v in T)/k for i in range(k))
def piece(V,F,g,bound=31):
 if g<0:yield V,F,10;return
 if not g:return
 for i in reversed(range(4)):
    A=[sum(z) for z in zip(*V)]
    if (A[i]+A[i+1])*15>7*sum(A):continue
    f=lambda v:150*v[i]-bound*sum(v)
    for sig in [-1,1]:
        R=clip(V,F,lambda v:sig*f(v))
        if R:yield *R,23 if sig<0 else 12
    return
 yield V,F,23
import subprocess, tempfile, pathlib, json
base=pathlib.Path(__file__).resolve().parent
vals={}
for k in (3,5):
 for V,F,g in shapes(k,15):
    if g:
        cost=sum(lower(P,15)*abs(g)*a/10 for W,G,a in piece(V,F,g) for T in tri(W,G,k) for P in bisect(T,8))
        vals[f'k{k}_g{g}']=cost
mass=sum(vals.values())
assert mass>Q(1005,1000)
vals['mass']=mass
with tempfile.TemporaryDirectory() as d:
    exe=pathlib.Path(d)/'check'
    subprocess.run(['g++','-std=c++17','-O2','-Wall','-Wextra','-fsanitize=undefined','-fno-sanitize-recover=undefined',str(base/'r24_fragment.cpp'),'-o',str(exe)],check=True)
    rows=subprocess.check_output([exe],text=True).splitlines()
    red=subprocess.run([exe,'--red'],text=True,capture_output=True)
    assert red.returncode==1 and red.stdout.splitlines()[-1].startswith('40 2 neg 17610881983 ')
    for r,row in enumerate(rows,1):
        z=row.split()
        vals['neg'+str(r)]=Q(int(z[3]),10**10)
        vals['pos'+str(r)]=Q(int(z[5]),10**10)
        assert vals['neg'+str(r)]<1 and vals['pos'+str(r)]+(2 if r==1 else 0)<3
print(json.dumps(dict(tier='Exact rational mass and integer enclosure',framework='Middle fifteenth, continuum. Frozen maxima are separate signs, quintuple term alone.',rows=rows,red=red.stdout.splitlines()[-1],rationals={k:rat(v) for k,v in vals.items()},floors_1e6=[int(v*10**6) for v in list(vals.values())[:5]]),indent=1))
