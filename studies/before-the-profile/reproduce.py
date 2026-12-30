"""Recompute the evidence in a clean temporary directory."""
from pathlib import Path
import sys
import subprocess as sp
import tempfile
import os

home = Path(__file__).resolve().parent
code = home / "code"
data = home / "data"
if not __debug__:
    raise RuntimeError("Enable assertions")


def compare(work, name):
    if (work / name).read_bytes() != (data / name).read_bytes():
        raise SystemExit("Mismatch in " + name)
    print("MATCH", name, flush=True)


with tempfile.TemporaryDirectory() as directory:
    work = Path(directory)
    sp.run([sys.executable, code/'masks.py', work], check=True, cwd=work)
    compare(work, "risk.csv")
    quick = "--quick" in sys.argv
    if quick:
        (work / "scores.csv").write_bytes((data / "scores.csv").read_bytes())
    else:
        for unit, name in [("count5", "scores.csv"), ("verify_cube", "cube4.csv")]:
            exe = work / unit
            sp.run([os.environ.get("CXX", "g++"), "-std=c++17", "-O3",
                    "-Wall", "-Wextra", "-pedantic", code/(unit+".cpp"), "-o", exe],
                   check=True, cwd=work)
            with (work / name).open("wb") as out:
                sp.run([exe], stdout=out, check=True, cwd=work)
            compare(work, name)
    sp.run([sys.executable, code/'certificate.py', work], check=True, cwd=work)
    compare(work,"certificate.csv")
