"""Small paired measurements using the filter5 build with and without --model."""
from pathlib import Path
import subprocess
import sys

root = Path(sys.argv[1] if len(sys.argv)>1 else '..').resolve()
first,blocks = 3198000000,16
print('width row first blocks cutoff prefix windows selected screens early_rejects best_merit cpu_s score42 score30 score42_per_s'.replace(' ','\t'))
for row in range(1,5):
    for width,prefix,cut in [(15200,32,635),(13600,34,560),(13600,34,558)]:
        cwd = root/'bigger5' if width==15200 else Path('.')
        def invoke(name):
            args = [str(Path('build',name+'359').resolve()),*map(str,[width,row,first,blocks,cut,prefix])]
            return subprocess.run(args,cwd=cwd,check=True,text=True,capture_output=True)
        prof = invoke('model')
        [(c,k,selected,_,prob42,prob30)] = [s.split() for s in prof.stdout.splitlines()
                                              if s.startswith(f'{cut} {prefix} ')]
        run = invoke('early')
        fields = run.stderr.splitlines()[-1].split()
        assert int(fields[0])==blocks*16384 and fields[2]==selected
        times = fields[8].removesuffix('s')
        best = max(float(s.split()[0]) for s in run.stdout.splitlines())
        if best>24:
            print(run.stdout,file=sys.stderr)
        print(width,row,first,blocks,cut,prefix,fields[0],selected,fields[4],fields[10],best,
              times,prob42,prob30,'%.8g'%(float(prob42)/float(times)),sep='\t',flush=True)
