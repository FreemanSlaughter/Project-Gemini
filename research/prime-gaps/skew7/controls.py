"""Compare each chosen alignment against zero skew at an optimized cutoff."""
import sys
from pathlib import Path
root=Path(sys.argv[1] if len(sys.argv)>1 else '..')
sys.path.insert(0,str(root/'bigger5'))
from select359 import ps
raw=Path('build/raw.txt').read_text().splitlines()
scores=Path('build/scores').read_text().splitlines()[1:]
ctrl={}
for line,s in zip(raw,scores,strict=True):
    shift,_,count,*r=line.split()
    x=tuple((int(a)-int(shift))%q for a,q in zip(r,ps,strict=True))
    ctrl[x,int(shift)]=s.split()
print('row shift count_0 count_skew cutoff_0 cutoff_skew rate_0 rate_skew gain_percent'.replace(' ','\t'))
selected=Path('rows.txt').read_text().splitlines()[1:]
covers=Path('cover/custom.13400.359').read_text().splitlines()
for i,(desc,line) in enumerate(zip(selected,covers,strict=True),1):
    shift=int(desc.split()[2])
    _,*r=map(int,line.split())
    x=tuple((a-shift)%q for a,q in zip(r,ps,strict=True))
    a,b=ctrl[x,0],ctrl[x,shift]
    gain=100*(float(b[-1])/float(a[-1])-1)
    print(i,shift,a[2],b[2],a[6],b[6],a[-1],b[-1],f'{gain:.6f}',sep='\t')
