import os
import re
import shutil
import subprocess
from pathlib import Path

BASE = Path("/home/brand/Repos/math/conference/studios/littlewood-6/scratch/stage2-tex-check")
if BASE.exists():
    shutil.rmtree(BASE)
(BASE / "sections").mkdir(parents=True)
(BASE / "pages_proc").mkdir()
(BASE / "pages_pm").mkdir()

PROC_DIR = Path("/home/brand/Repos/math/conference/proceedings")
for fn in ["proc-dictionary.tex", "proc-openai.tex", "proc-bib.tex", "pm-reference-desk.tex"]:
    shutil.copy2(PROC_DIR / "sections" / fn, BASE / "sections" / fn)

# Build isolated test-proc.tex from proceedings.tex preamble
proc_master = (PROC_DIR / "proceedings.tex").read_text()
preamble_end = proc_master.index("\\begin{document}")
proc_test = (
    proc_master[:preamble_end]
    + "\\begin{document}\n\\maketitle\n"
    + "\\input{sections/proc-dictionary}\n"
    + "\\input{sections/proc-openai}\n"
    + "\\clearpage\\phantomsection\n\\addcontentsline{toc}{section}{\\refname}\n"
    + "\\input{sections/proc-bib}\n"
    + "\\end{document}\n"
)
(BASE / "test-proc.tex").write_text(proc_test)

# Build isolated test-pm.tex from post-mortem.tex preamble + bibliography
pm_master = (PROC_DIR / "post-mortem.tex").read_text()
pm_pre_end = pm_master.index("\\begin{document}")
pm_bib_start = pm_master.index("%% ------------------------------------------------------------------ bibliography")
pm_test = (
    pm_master[:pm_pre_end]
    + "\\begin{document}\n\\maketitle\n"
    + "\\input{sections/pm-reference-desk}\n"
    + pm_master[pm_bib_start:]
)
(BASE / "test-pm.tex").write_text(pm_test)

env = os.environ.copy()
env["TEXINPUTS"] = "/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:" + env.get("TEXINPUTS", "")

for stem in ["test-proc", "test-pm"]:
    for p in (1, 2):
        r = subprocess.run(
            ["lualatex", "-interaction=nonstopmode", "-file-line-error", f"{stem}.tex"],
            cwd=BASE,
            env=env,
            capture_output=True,
            text=True,
        )
        print(f"{stem} pass {p} rc={r.returncode}")
    log = (BASE / f"{stem}.log").read_text(errors="replace")
    for line in log.splitlines():
        if (
            line.startswith("!")
            or "Error" in line
            or "Overfull" in line
            or "Underfull" in line
            or "Warning" in line
            or "Citation" in line
        ):
            print(f"[{stem}] {line}")

subprocess.run(["pdftoppm", "-png", "-r", "130", str(BASE / "test-proc.pdf"), str(BASE / "pages_proc" / "p")], check=True)
subprocess.run(["pdftoppm", "-png", "-r", "130", str(BASE / "test-pm.pdf"), str(BASE / "pages_pm" / "p")], check=True)
print("PROC PAGES:", sorted(os.listdir(BASE / "pages_proc")))
print("PM PAGES:", sorted(os.listdir(BASE / "pages_pm")))
