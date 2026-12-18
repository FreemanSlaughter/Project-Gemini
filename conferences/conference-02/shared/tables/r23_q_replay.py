"""Reproduce the two unrestricted Q endpoints used in r23_trim.json.

python3 r23_q_replay.py prime_gap_verified_certificates.zip /path/to/kapila_h2_h5/src/qcert
Use Linux, python-flint 0.9.0, Python 3.12. Two workers. Allow about ten minutes.
Supply your own checkout of https://github.com/pruzze/bounded-gaps-witnesses
at e04144013918630e5663f4cc17c5c87851d89d37. This runs the cited program
after verifying both source hashes. It adds dyadic output and limits the pool.
No external code is fetched. Only the two input profiles are read from the zip.
"""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from fractions import Fraction as F
from tempfile import TemporaryDirectory
from subprocess import run
import sys,json
assert __debug__

DIGESTS = {
 'qcert.py':'f625b7b132771365b7ee01a85d5f32d678f6a70dbdb555ba7ffe87409cd98240',
 'transforms.py':'f554732466bd7b02f68c28484593f9222752f85aa1866530efa3cc16cbda2e8d',
 'm4.json':'acd55123c9ea5cd195b9316bb9bbd4b33ff512c1ff6930a789cf8f591f5c32d8',
 'm5.json':'e84db4db1193dc58df64e5fdb3138e608c0463e5f41ef012f5b9f3d2b11e01d0'}

def patch(src):
    def replace(text,a,b):
        assert text.count(a)==1
        return text.replace(a,b)
    src=replace(src,'import multiprocessing as mp','import multiprocessing as mp\nfrom concurrent.futures import ProcessPoolExecutor')
    src=replace(src,'ctxm.Pool(WORKERS)','ProcessPoolExecutor(max_workers=min(2,WORKERS),mp_context=ctxm)')
    src=replace(src,'pool.imap_unordered','pool.map')
    return replace(src,'    log("done")','''    import json
    from pathlib import Path
    def exact_lo(x):
        m,e=x.lower().man_exp()
        return {"num": str(int(m)<<max(0,int(e))),"den": str(1<<max(0,-int(e)))}
    Path(path).with_suffix(".endpoint.json").write_text(json.dumps(
        dict(Qlo=exact_lo(Q),minusQhi=exact_lo(-Q)),indent=2)+"\\n")
    log("done")''')

def prepare(archive,source,work):
    for name,digest in DIGESTS.items():
        if name.endswith('.py'):
            data=(source/name).read_bytes()
        else:
            folder='global' if name=='m4.json' else 'finer'
            data=archive.read(f'prime_gap_verified/mpfr_{folder}_runs/{name}')
        assert sha256(data).hexdigest()==digest,name
        if name=='qcert.py':
            (work/'local_run.py').write_text(patch(data.decode()))
        else:
            (work/name).write_bytes(data)

def rat(x):
    return F(int(x['num']),int(x['den']))

def verify(work,m,rows):
    qlo=rat(json.loads((work/f'm{m}.endpoint.json').read_text())['Qlo'])
    bound=F('15.238803151527' if m==4 else '19.0481293148757')
    assert qlo>bound
    assert rat(rows[f'm{m}_Qlo_replay'])>bound
    print('m',m,'endpoint',qlo,'identical to stored',qlo==rat(rows[f'm{m}_Qlo_replay']),flush=True)

if __name__=='__main__':
    rows=json.loads(Path(__file__).with_name('r23_trim.json').read_text())['rationals']
    with TemporaryDirectory() as tmp, ZipFile(sys.argv[1]) as archive:
        work=Path(tmp)
        prepare(archive,Path(sys.argv[2]),work)
        for m in (4,5):
            run([sys.executable,'-u','local_run.py',f'm{m}.json','2'],cwd=work,check=True)
            verify(work,m,rows)
