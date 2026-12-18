"""Recompute the original m=3 numerator.
python3 r23_n3.py /path/to/kapila_h2_h5/src/qcert
See r23_q_replay.py for the version and environment. With a second
argument, use the trial file at that path instead and print Q, D and N.
"""
from r23_q_replay import patch, DIGESTS, rat
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction as F
import subprocess,sys,json
assert __debug__
def replay(source,trial,dest=None):
    root=Path(__file__).resolve().parent
    with TemporaryDirectory() as folder:
        work=Path(folder)
        for name in ('qcert.py','transforms.py'):
            raw=(source/name).read_bytes()
            assert sha256(raw).hexdigest()==DIGESTS[name]
            if name=='qcert.py':
                src=patch(raw.decode()).replace('dict(Qlo=exact_lo(Q),','dict(Nlo=exact_lo(N),Qlo=exact_lo(Q),')
                if trial is not None:
                    src=src.replace('dict(Nlo=','dict(Dlo=exact_lo(D),Nlo=')
                (work/'local3.py').write_text(src)
            else:
                (work/name).write_bytes(raw)
        data=(root/'r22_h3_kapila_m3.json').read_bytes()
        assert sha256(data).hexdigest()=='4430ce5cd58f1bd4a695b047d7263301c4541e8b6a000dc99691779d8ef61aa7'
        if trial is not None:
            x=json.loads(data)
            data=trial.read_bytes()
            y=json.loads(data)
            for key in ('k','theta','beta','relative_shift','delta','eps_cells','basis'):
                assert y[key]==x[key]
        (work/'m3.json').write_bytes(data)
        subprocess.run([sys.executable,'-u','local3.py','m3.json','2'],cwd=work,check=True)
        vals=json.loads((work/'m3.endpoint.json').read_text())
        print(vals,flush=True)
        if trial is None:
            assert rat(vals['Nlo'])>F('1.754960249305e-13')
        if dest is not None:dest.write_text(json.dumps(vals,indent=2)+'\n')
        return vals
if __name__=='__main__':
    replay(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
