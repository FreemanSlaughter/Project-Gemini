"""Check longer early-stop prefixes on the final four rows."""
from pathlib import Path
import subprocess

first,blocks = 3198000000,32
windows = 16384*blocks
source = Path('cover/custom.13600.359').read_text().splitlines()
print('row first blocks cutoff prefix selected screens_model score42 score30 retain42 retain30 rate_model'.replace(' ','\t'))
for row,cut in [(5,560),(6,562),(7,560),(8,558)]:
    offsets = int(source[row-1].split()[0])
    args = ['build/model359','13600',str(row),str(first),str(blocks),str(cut+2),'34']
    result = subprocess.run(args,text=True,capture_output=True,check=True)
    values = {}
    for line in result.stdout.splitlines()[1:]:
        c,k,n,screens,m42,m30 = line.split()
        c,k = int(c),int(k)
        if c < cut-2 or k not in [0,34,40,48,56,60,64]:
            continue
        t = (.555*offsets*windows/1098 + float(screens)*8.1)*1e-6
        values[c,k] = float(m42),float(m30)
        a,b = values[c,0]
        print(row,first,blocks,c,k,n,screens,m42,m30,'%.7g'%(float(m42)/a),
              '%.7g'%(float(m30)/b),'%.8g'%(float(m42)/t),sep='\t')
