"""Recompute the census and tests in a temporary directory, compare all rows."""
from pathlib import Path
import tempfile
import subprocess
import sys
import os
import shutil
import difflib

def compare(filename, actual):
    expected=(root/filename).read_text(encoding="utf-8")
    if actual!=expected:
        changes=difflib.unified_diff(expected.splitlines(True),actual.splitlines(True),
                                    fromfile=filename,tofile="regenerated")
        raise SystemExit("".join(changes))
    print("MATCH",filename)

root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as work:
    tmp=Path(work)
    exe=tmp/"audit"
    compiler=os.environ.get("CXX","g++")
    subprocess.run([compiler,"-O3","-std=c++17","-Wall","-Wextra","-pedantic",
                    str(root/"audit.cpp"),"-o",str(exe)],cwd=tmp,check=True)
    data=subprocess.run([str(exe)],cwd=tmp,capture_output=True,text=True,check=True)
    compare("census.csv",data.stdout)
    compare("overview.txt",data.stderr)
    print(data.stderr.strip())
    (tmp/"census.csv").write_text(data.stdout,encoding="utf-8")
    shutil.copyfile(root/"verify.py",tmp/"verify.py")
    second=subprocess.run([sys.executable,"verify.py"],cwd=tmp,
                          stdout=subprocess.PIPE,text=True,check=True)
    compare("tests.txt",second.stdout)
    print(second.stdout.strip())
