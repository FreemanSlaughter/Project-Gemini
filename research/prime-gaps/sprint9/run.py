"""Use the same sampling, screening and proof tools for the accelerated search."""
import sys
from pathlib import Path
from groups import HERE,ROOT,GROUPS
sys.path[1:1]=[str(ROOT/'staged9'),str(ROOT/'aim')]
if __name__=='__main__':
    if len(sys.argv)<2:sys.exit('Choose scan, compare, estimate, forecast, summary, audit_runs, checks, prefixes or targets')
    mode=sys.argv.pop(1)
    if mode in ('scan','compare','estimate'):
        import experiment as e
        import subprocess
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            exe=Path(tmp)/'fast'
            if mode=='estimate':
                e.estimate(e.build(exe,367,'--prefix-counts'),GROUPS[0])
            else:
                subprocess.run([sys.executable,ROOT/'compact9/compile.py','-o',exe],check=True)
                if mode=='scan':e.scan(exe,GROUPS[0])
                else:e.compare(exe,GROUPS[0],e.build(Path(tmp)/'ref',367,'--gmp'))
    elif mode=='forecast':
        from forecast import sample
        sample([])
    elif mode in ('audit_runs','summary','checks','prefixes','targets'):
        import importlib
        importlib.import_module(mode).main()
    else:sys.exit('Unknown tool')
