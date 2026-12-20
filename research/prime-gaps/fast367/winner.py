"""Check the strongest timed gap against the archived cover and independently replay its proof."""
import os,subprocess,sys
from decimal import Decimal as D
from common import HERE,options,table,run,BATCH,settings

a=options()
sys.path.insert(0,str(a.root/'pursuit'))
from review import cover,catalogue,expand,cutoff
data=table(HERE/'paired.tsv')
r=max(data,key=lambda row:D(row['best']))
i,m,g=(int(r[k]) for k in ('row','m','gap'))
step,b=cover(367,13800,i,a.root/'sprint9')
v=a.root/'verify'
interior,ends=HERE/'winner.tsv',HERE/'winner.json'
if not interior.exists() or not ends.exists():
    raw,_,_=run(a,'paired',i,1+(m-1)//BATCH*BATCH,1,settings(a)[i])
    line=next(t for t in map(str.split,raw.splitlines()) if int(t[5])==m and int(t[1])==g)
    if not interior.exists():
        subprocess.run([os.environ.get('GAPCHECK',v/'gapcheck'),line[2],str(g),interior],check=True,stdout=subprocess.DEVNULL)
    if not ends.exists():
        subprocess.run([sys.executable,v/'certify.py',line[2],str(g),ends],check=True,stdout=subprocess.DEVNULL)
with interior.open() as f:
    key,prime,n=f.readline().split()
assert key=='gap-v1' and int(n)==g
p=int(prime)
x=p-(step*m+b)
assert x<6900<=x+g
merit=D(g)/D(p).ln()
assert abs(merit-D(r['best']))<D('1e-9')
old=expand(catalogue()[g])
assert p>=old
subprocess.run([sys.executable,v/'replay.py',interior,ends],check=True,stdout=subprocess.DEVNULL)
print('row m left right gap merit previous_merit overall_target')
print(i,m,x,x+g,g,f'{merit:.12f}',f'{D(g)/D(old).ln():.12f}',cutoff(p)[0])
